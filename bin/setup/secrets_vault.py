#!/usr/bin/env python3
"""
Universal AI Toolkit v2 — Signing & Credentials Vault
Encrypts and decrypts preset signing assets (e.g., Moltaqa keystore, key.properties,
Apple AuthKey .p8, and credentials JSON) using OpenSSL AES-256-CBC + PBKDF2.
Uses Python Standard Library + system `openssl` ONLY (zero pip dependencies).
"""

import argparse
import getpass
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

TOOLKIT_ROOT = Path(__file__).resolve().parent.parent.parent
SIGNING_ROOT = TOOLKIT_ROOT / "templates" / "signing"
ENV_PASSWORD_VAR = "MOLTAQA_SECRETS_PASSWORD"
PBKDF2_ITERATIONS = "100000"
SENSITIVE_SUFFIXES = (".p8", ".jks", ".keystore", ".properties", ".json")


def _display_path(path: Path) -> str:
    """Return path relative to TOOLKIT_ROOT when possible, else absolute."""
    try:
        return str(path.relative_to(TOOLKIT_ROOT))
    except ValueError:
        return str(path)


def get_vault_paths(preset: str) -> tuple[Path, Path]:
    """Return (plaintext_dir, encrypted_file) for a signing preset."""
    plain_dir = SIGNING_ROOT / preset
    enc_file = SIGNING_ROOT / f"{preset}.enc"
    return plain_dir, enc_file


def ensure_openssl() -> str:
    """Verify openssl is available in PATH and return its executable path."""
    openssl_bin = shutil.which("openssl")
    if not openssl_bin:
        print("❌ Error: 'openssl' is required but was not found in PATH.", file=sys.stderr)
        sys.exit(1)
    return openssl_bin


def resolve_password(confirm: bool = False) -> str:
    """Resolve vault password from environment variable or interactive prompt."""
    env_pw = os.environ.get(ENV_PASSWORD_VAR)
    if env_pw:
        return env_pw

    if not sys.stdin.isatty():
        print(
            f"❌ Error: No TTY available and {ENV_PASSWORD_VAR} is not set.",
            file=sys.stderr,
        )
        sys.exit(1)

    pw = getpass.getpass("🔑 Enter vault password: ")
    if not pw:
        print("❌ Error: Password cannot be empty.", file=sys.stderr)
        sys.exit(1)

    if confirm:
        pw2 = getpass.getpass("🔑 Confirm vault password: ")
        if pw != pw2:
            print("❌ Error: Passwords do not match.", file=sys.stderr)
            sys.exit(1)

    return pw


def _run_openssl(args: list[str], password: str) -> None:
    """Run openssl with password passed via environment variable (never CLI args)."""
    openssl_bin = ensure_openssl()
    child_env = os.environ.copy()
    child_env["TOOLKIT_VAULT_PASS"] = password
    result = subprocess.run(
        [openssl_bin] + args + ["-pass", "env:TOOLKIT_VAULT_PASS"],
        env=child_env,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        err = result.stderr.strip() or "OpenSSL command failed (wrong password or corrupted vault)."
        raise RuntimeError(err)


def _safe_extract_tar(tar: tarfile.TarFile, dest_dir: Path) -> None:
    """Extract tar archive safely, preventing path traversal."""
    dest_resolved = dest_dir.resolve()
    for member in tar.getmembers():
        member_path = (dest_resolved / member.name).resolve()
        if not str(member_path).startswith(str(dest_resolved) + os.sep) and member_path != dest_resolved:
            raise RuntimeError(f"Unsafe path in archive: {member.name}")
    tar.extractall(path=dest_resolved)


def _restrict_permissions(directory: Path) -> None:
    """Set 0600 permissions on extracted sensitive credential files (POSIX)."""
    if os.name == "nt":
        return
    for item in directory.rglob("*"):
        if item.is_file() and item.name.endswith(SENSITIVE_SUFFIXES):
            os.chmod(item, 0o600)


def encrypt_vault(preset: str = "moltaqa", clean: bool = False) -> None:
    """Pack and encrypt templates/signing/<preset> into templates/signing/<preset>.enc."""
    plain_dir, enc_file = get_vault_paths(preset)
    if not plain_dir.exists():
        print(f"❌ Error: Signing directory not found: {plain_dir}", file=sys.stderr)
        sys.exit(1)

    files = [p for p in plain_dir.rglob("*") if p.is_file() and p.name != ".DS_Store"]
    if not files:
        print(f"❌ Error: No files found to encrypt in {plain_dir}", file=sys.stderr)
        sys.exit(1)

    password = resolve_password(confirm=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_tar = Path(tmpdir) / f"{preset}.tar.gz"
        tmp_enc = Path(tmpdir) / f"{preset}.enc"

        with tarfile.open(tmp_tar, "w:gz") as tar:
            for file_path in sorted(files):
                rel_path = file_path.relative_to(plain_dir)
                tar.add(file_path, arcname=str(rel_path))

        try:
            _run_openssl(
                [
                    "enc",
                    "-aes-256-cbc",
                    "-pbkdf2",
                    "-iter",
                    PBKDF2_ITERATIONS,
                    "-salt",
                    "-in",
                    str(tmp_tar),
                    "-out",
                    str(tmp_enc),
                ],
                password,
            )
        except RuntimeError as exc:
            print(f"❌ Encryption failed: {exc}", file=sys.stderr)
            sys.exit(1)

        shutil.move(str(tmp_enc), str(enc_file))

    print(f"🔒 Encrypted {len(files)} file(s) into: {_display_path(enc_file)}")

    if clean:
        for file_path in files:
            file_path.unlink()
        print(f"🧹 Removed plaintext secret files from {_display_path(plain_dir)}")


def decrypt_vault(preset: str = "moltaqa", force: bool = False) -> bool:
    """Decrypt templates/signing/<preset>.enc into templates/signing/<preset>/."""
    plain_dir, enc_file = get_vault_paths(preset)
    if not enc_file.exists():
        print(f"❌ Error: Encrypted vault not found: {enc_file}", file=sys.stderr)
        return False

    existing = [p for p in plain_dir.rglob("*") if p.is_file() and p.name != ".DS_Store"] if plain_dir.exists() else []
    if existing and not force:
        print(f"ℹ️  Decrypted files already exist in {_display_path(plain_dir)} (use --force to overwrite).")
        return True

    password = resolve_password(confirm=False)
    plain_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_tar = Path(tmpdir) / f"{preset}.tar.gz"
        try:
            _run_openssl(
                [
                    "enc",
                    "-d",
                    "-aes-256-cbc",
                    "-pbkdf2",
                    "-iter",
                    PBKDF2_ITERATIONS,
                    "-in",
                    str(enc_file),
                    "-out",
                    str(tmp_tar),
                ],
                password,
            )
            with tarfile.open(tmp_tar, "r:gz") as tar:
                _safe_extract_tar(tar, plain_dir)
        except (RuntimeError, tarfile.TarError) as exc:
            print(f"❌ Decryption failed: {exc}", file=sys.stderr)
            return False

    _restrict_permissions(plain_dir)
    print(f"🔓 Decrypted vault into: {_display_path(plain_dir)}")
    return True


def status_vault(preset: str = "moltaqa") -> None:
    """Print encryption and gitignore status for a signing preset."""
    plain_dir, enc_file = get_vault_paths(preset)
    print(f"🔐 Secrets Vault Status ({preset}):")
    print(f"   • Encrypted vault: {'✅ ' + str(enc_file.relative_to(TOOLKIT_ROOT)) if enc_file.exists() else '❌ Not created yet'}")
    if plain_dir.exists():
        files = [p for p in sorted(plain_dir.rglob("*")) if p.is_file() and p.name != ".DS_Store"]
        print(f"   • Plaintext files: {len(files)} present locally")
        for f in files:
            print(f"     - {f.relative_to(TOOLKIT_ROOT)}")
    else:
        print("   • Plaintext files: 0 present locally (locked)")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Universal AI Toolkit v2 — Signing & Credentials Vault"
    )
    parser.add_argument(
        "action",
        choices=["encrypt", "decrypt", "status"],
        help="Vault action to perform",
    )
    parser.add_argument(
        "--preset",
        default="moltaqa",
        help="Signing preset name (default: moltaqa)",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="(encrypt) Remove plaintext files after encrypting",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="(decrypt) Overwrite existing plaintext files",
    )

    args = parser.parse_args()
    if args.action == "encrypt":
        encrypt_vault(preset=args.preset, clean=args.clean)
    elif args.action == "decrypt":
        ok = decrypt_vault(preset=args.preset, force=args.force)
        sys.exit(0 if ok else 1)
    elif args.action == "status":
        status_vault(preset=args.preset)


if __name__ == "__main__":
    main()
