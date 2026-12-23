"""The package sends no usage counts or other telemetry.

Earlier versions reported a work total and a random install id by default. That client, its
setting and its section were removed on purpose (Dispatcharr/Plugins issue 722), so this file
fails if any of it comes back in the shipped package or in the settings the plugin serves.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACKAGE_DIR = ROOT / "Channel-Maparr"

FORBIDDEN = ("plugin-stats", "usage_client", "UsageReporter", "share_usage_counts")


def _package_files():
    return sorted(
        p for p in PACKAGE_DIR.rglob("*")
        if p.is_file() and p.suffix in (".py", ".json") and "__pycache__" not in p.parts
    )


def test_no_shipped_file_names_the_telemetry_client():
    files = _package_files()
    assert len(files) > 3, "the scan must reach the package, not an empty folder"
    hits = []
    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        for word in FORBIDDEN:
            if word in text:
                hits.append(f"{path.relative_to(ROOT).as_posix()}: {word}")
    assert hits == [], f"telemetry remains in the package: {hits}"


def test_the_served_settings_have_no_usage_setting(plugin_module):
    inst = plugin_module.Plugin.__new__(plugin_module.Plugin)
    inst.version = "test"
    ids = [f.get("id") for f in inst.fields]
    assert "share_usage_counts" not in ids
    assert not any(str(i).startswith("_section_usage") for i in ids)


def test_the_manifest_has_no_usage_setting():
    manifest = json.loads((PACKAGE_DIR / "plugin.json").read_text(encoding="utf-8"))
    assert "share_usage_counts" not in [f.get("id") for f in manifest["fields"]]
