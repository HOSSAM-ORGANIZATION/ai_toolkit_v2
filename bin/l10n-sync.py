#!/usr/bin/env python3
"""
Universal AI Toolkit v2 — Universal Localization Synchronizer
Adds keys and messages across ARB, JSON, and Slang translation files.
Standard library ONLY.
"""

import sys
import os
import re
import json
import argparse
import subprocess
from pathlib import Path

def add_arb_key(arb_dir, key, en_text, ar_text, run_gen=True):
    en_file = Path(arb_dir) / "app_en.arb"
    ar_file = Path(arb_dir) / "app_ar.arb"

    if not en_file.exists() or not ar_file.exists():
        print(f"⚠️ ARB files not found in {arb_dir}. Checking for *.arb...")
        arbs = list(Path(arb_dir).glob("*.arb"))
        if not arbs:
            print(f"❌ No ARB files located in {arb_dir}.")
            return False

    # Read and update English ARB
    with open(en_file, "r", encoding="utf-8") as f:
        en_data = json.load(f)
    en_data[key] = en_text
    with open(en_file, "w", encoding="utf-8") as f:
        json.dump(en_data, f, ensure_ascii=False, indent=2)
    print(f"✅ Added '{key}': '{en_text}' -> {en_file.name}")

    # Read and update Arabic ARB
    with open(ar_file, "r", encoding="utf-8") as f:
        ar_data = json.load(f)
    ar_data[key] = ar_text
    with open(ar_file, "w", encoding="utf-8") as f:
        json.dump(ar_data, f, ensure_ascii=False, indent=2)
    print(f"✅ Added '{key}': '{ar_text}' -> {ar_file.name}")

    if run_gen:
        _check_and_fix_l10n_prerequisites(Path("."))
        print("⚙️ Running flutter gen-l10n...")
        try:
            subprocess.run(["flutter", "gen-l10n"], check=True)
            print("🎉 flutter gen-l10n completed successfully!")
            print("💡 Reminder: Ensure MaterialApp configures GlobalMaterialLocalizations.delegate, GlobalWidgetsLocalizations.delegate, and GlobalCupertinoLocalizations.delegate in localizationsDelegates to avoid runtime crashes.")
        except Exception as e:
            print(f"⚠️ flutter gen-l10n failed or not installed in PATH: {e}")

    return True

def _check_and_fix_l10n_prerequisites(project_root):
    pubspec_path = project_root / "pubspec.yaml"
    if not pubspec_path.exists():
        return

    with open(pubspec_path, "r", encoding="utf-8") as f:
        content = f.read()

    changed = False
    # Ensure flutter_localizations is present
    if "flutter_localizations:" not in content:
        print("⚠️ Missing 'flutter_localizations' SDK package in pubspec.yaml. Adding...")
        try:
            subprocess.run(["flutter", "pub", "add", "flutter_localizations", "--sdk=flutter"], check=True)
            print("✅ Added flutter_localizations to pubspec.yaml")
        except Exception:
            # Fallback inject into dependencies
            content = re.sub(r"(dependencies:\s*\n)", r"\1  flutter_localizations:\n    sdk: flutter\n", content, count=1)
            changed = True

    # Ensure generate: true is present under flutter:
    if "generate: true" not in content and "flutter:" in content:
        content = re.sub(r"(flutter:\s*\n)", r"\1  generate: true\n", content, count=1)
        changed = True

    if changed:
        with open(pubspec_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("✅ Updated pubspec.yaml with localization configuration")

    # Ensure l10n.yaml exists
    l10n_yaml = project_root / "l10n.yaml"
    if not l10n_yaml.exists():
        l10n_content = (
            "arb-dir: lib/core/localization/l10n\n"
            "template-arb-file: app_en.arb\n"
            "output-localization-file: app_localizations.dart\n"
        )
        with open(l10n_yaml, "w", encoding="utf-8") as f:
            f.write(l10n_content)
        print("✅ Created standard l10n.yaml configuration")

def add_json_key(json_dir, key, en_text, ar_text):
    en_file = Path(json_dir) / "en.json"
    ar_file = Path(json_dir) / "ar.json"

    for file_path, text in [(en_file, en_text), (ar_file, ar_text)]:
        if not file_path.exists():
            data = {}
        else:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        data[key] = text
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"✅ Added '{key}': '{text}' -> {file_path.name}")
    return True

def main():
    parser = argparse.ArgumentParser(description="Universal AI Toolkit Localization Synchronizer")
    parser.add_argument("--key", required=True, help="Message key (camelCase)")
    parser.add_argument("--en", required=True, help="English translation string")
    parser.add_argument("--ar", required=True, help="Arabic translation string")
    parser.add_argument("--type", choices=["arb", "json"], default="arb", help="Localization engine format")
    parser.add_argument("--dir", default="lib/core/localization/l10n", help="Directory holding translation files")
    parser.add_argument("--no-gen", action="store_true", help="Skip flutter gen-l10n")
    args = parser.parse_args()

    if args.type == "arb":
        add_arb_key(args.dir, args.key, args.en, args.ar, run_gen=not args.no_gen)
    else:
        add_json_key(args.dir, args.key, args.en, args.ar)

if __name__ == "__main__":
    main()
