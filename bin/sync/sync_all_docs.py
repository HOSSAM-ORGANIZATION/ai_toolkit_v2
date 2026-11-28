#!/usr/bin/env python3
"""
Universal AI Toolkit v2 — Full Living Documentation Recovery & Sync Engine
Synchronizes all living project documentation in one pass:
1. Rotates completed phases from ai_specs/features/*/plan.md -> history.md
2. Generates missing lib/features/<feature>/README.md from template
3. Runs Project Pulse to update ai_docs/memory.md and root README.md
4. Audits ai_specs/INDEX.md and ai_docs/conventions.md for drift
Uses Python Standard Library ONLY (zero pip dependencies).
"""

import argparse
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
TOOLKIT_DIR = SCRIPT_DIR.parent.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from project_pulse import load_simple_profile, resolve_project_root, run_pulse  # noqa: E402


def _to_pascal_case(slug: str) -> str:
    return "".join(part.capitalize() for part in re.split(r"[_\-\s]+", slug) if part)


def _to_title(slug: str) -> str:
    return " ".join(part.capitalize() for part in re.split(r"[_\-\s]+", slug) if part)


def _detect_feature_purpose(specs_dir: Path, slug: str) -> str:
    for candidate in (specs_dir / slug / "spec.md", specs_dir / slug / "plan.md"):
        if candidate.exists():
            for line in candidate.read_text(encoding="utf-8").splitlines():
                stripped = line.strip()
                if stripped.startswith(">") and len(stripped) > 2:
                    return stripped.lstrip("> ").strip()
    return f"Implements the {_to_title(slug)} feature module."


def _build_tree_preview(lib_dir: Path, slug: str) -> str:
    lines = [f"lib/features/{slug}/"]
    layers = sorted([d for d in lib_dir.iterdir() if d.is_dir() and not d.name.startswith(".")])
    for idx, layer in enumerate(layers):
        branch = "└──" if idx == len(layers) - 1 else "├──"
        dart_count = len(list(layer.rglob("*.dart")))
        lines.append(f"{branch} {layer.name}/ ({dart_count} dart file(s))")
    return "\n".join(lines)


def ensure_feature_readmes(project_root: Path, toolkit_dir: Path, profile: dict) -> list[str]:
    """Creates missing lib/features/<feature>/README.md files without overwriting existing ones."""
    if str(profile.get("feature_readmes", "true")).lower() == "false":
        return []

    lib_features = project_root / "lib" / "features"
    specs_features = project_root / "ai_specs" / "features"
    template_path = toolkit_dir / "templates" / "specs" / "feature-readme.template.md"

    if not lib_features.exists() or not template_path.exists():
        return []

    template = template_path.read_text(encoding="utf-8")
    created = []

    for feat_dir in sorted(lib_features.iterdir()):
        if not feat_dir.is_dir() or feat_dir.name.startswith("."):
            continue
        readme_path = feat_dir / "README.md"
        if readme_path.exists():
            continue

        slug = feat_dir.name
        title = _to_title(slug)
        pascal = _to_pascal_case(slug)
        purpose = _detect_feature_purpose(specs_features, slug)
        flavors = profile.get("flavors", "default") or "default"

        rendered = (
            template.replace("{{FEATURE_NAME}}", title)
            .replace("{{FEATURE_PURPOSE}}", purpose)
            .replace("{{TARGET_FLAVORS}}", str(flavors))
            .replace("{{DOMAIN_SCOPE}}", title)
            .replace("{{FEATURE_ROOT_PATH}}", f"lib/features/{slug}")
            .replace("{{PACKAGES_LIST}}", "- See `pubspec.yaml`")
            .replace("{{MAIN_SCREEN_NAME}}", f"{pascal}Page")
            .replace("{{FEATURE_SLUG}}", slug)
            .replace("{{FEATURE_MAIN_PAGE}}", f"{pascal}Page")
        )

        tree_preview = _build_tree_preview(feat_dir, slug)
        rendered += f"\n\n<!-- Auto-detected structure on sync -->\n```text\n{tree_preview}\n```\n"

        readme_path.write_text(rendered, encoding="utf-8")
        created.append(str(readme_path.relative_to(project_root)))
        print(f"  📄 Created missing Feature README: lib/features/{slug}/README.md")

    return created


def audit_specs_index(project_root: Path) -> list[str]:
    """Checks ai_specs/INDEX.md for unindexed feature directories."""
    index_path = project_root / "ai_specs" / "INDEX.md"
    specs_features = project_root / "ai_specs" / "features"
    if not index_path.exists() or not specs_features.exists():
        return []

    index_text = index_path.read_text(encoding="utf-8")
    missing = []
    for d in sorted(specs_features.iterdir()):
        if d.is_dir() and not d.name.startswith(".") and d.name not in index_text:
            missing.append(d.name)
    return missing


def sync_all_docs(target_dir: Path) -> None:
    project_root = resolve_project_root(target_dir)
    profile = load_simple_profile(project_root / "project_profile.yaml")

    print("\n" + "📚" * 30)
    print("  UNIVERSAL AI TOOLKIT v2 — FULL LIVING DOCS SYNC")
    print(f"  Target Project Root: {project_root}")
    print("📚" * 30 + "\n")

    print("1️⃣  Checking Feature READMEs (lib/features/*/README.md)...")
    created_readmes = ensure_feature_readmes(project_root, TOOLKIT_DIR, profile)
    if not created_readmes:
        print("  ✅ All existing features already have a README.md (or feature_readmes is disabled).")

    print("\n2️⃣  Running Project Pulse (plan.md -> history.md, memory.md, README.md)...")
    run_pulse(project_root)

    print("3️⃣  Auditing remaining living documentation...")
    unindexed = audit_specs_index(project_root)
    if unindexed:
        print(f"  ⚠️  Unindexed features in ai_specs/INDEX.md: {', '.join(unindexed)}")
    elif (project_root / "ai_specs" / "INDEX.md").exists():
        print("  ✅ ai_specs/INDEX.md covers all feature directories.")

    for doc_rel in ("ai_docs/memory.md", "ai_docs/conventions.md", "README.md"):
        status = "✅ Present" if (project_root / doc_rel).exists() else "⚠️ Missing"
        print(f"  {status}: {doc_rel}")

    if created_readmes:
        print("\n💡 Tip: Review newly generated Feature READMEs to enrich screen states & export notes.")
    print("✨ Full living documentation sync complete!\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Universal AI Toolkit v2 — Sync all living documentation across the project"
    )
    parser.add_argument("--target", default=".", help="Target Flutter project root (default: current)")
    args = parser.parse_args()
    sync_all_docs(Path(args.target))


if __name__ == "__main__":
    main()
