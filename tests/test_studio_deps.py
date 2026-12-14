"""The Sanity Studio pins adm-zip (a transitive dep of @sanity/runtime-cli) above the
GHSA-7q85-xj36-vmfc / GHSA-8238-w5pm-2374 / GHSA-c6fg-446q-cg94 fixes (>= 0.6.1)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.join(os.path.dirname(HERE), "sanity", "studio")


def _read(name):
    with open(os.path.join(STUDIO, name), encoding="utf-8") as fh:
        return json.load(fh)


def test_adm_zip_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["adm-zip"] == "0.6.1"
    resolved = lock["packages"]["node_modules/adm-zip"]
    assert resolved["version"] == "0.6.1"
    assert resolved["resolved"].endswith("/adm-zip-0.6.1.tgz")


def test_js_yaml_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["js-yaml"] == "3.15.2"
    resolved = lock["packages"]["node_modules/js-yaml"]
    assert resolved["version"] == "3.15.2"
    assert resolved["resolved"].endswith("/js-yaml-3.15.2.tgz")


def test_source_map_js_is_resolved_to_a_fixed_version():
    lock = _read("package-lock.json")

    resolved = lock["packages"]["node_modules/source-map-js"]
    assert resolved["version"] == "1.2.2"
    assert resolved["resolved"].endswith("/source-map-js-1.2.2.tgz")


def test_sprintf_js_is_resolved_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["sprintf-js"] == "1.1.3"
    resolved = lock["packages"]["node_modules/sprintf-js"]
    assert resolved["version"] == "1.1.3"
    assert resolved["resolved"].endswith("/sprintf-js-1.1.3.tgz")


def test_dompurify_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["dompurify"] == "3.4.17"
    resolved = lock["packages"]["node_modules/dompurify"]
    assert resolved["version"] == "3.4.17"
    assert resolved["resolved"].endswith("/dompurify-3.4.17.tgz")


def test_undici_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["undici"] == "7.30.1"
    resolved = lock["packages"]["node_modules/undici"]
    assert resolved["version"] == "7.30.1"
    assert resolved["resolved"].endswith("/undici-7.30.1.tgz")


def test_markdown_it_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["markdown-it"] == "14.3.3"
    resolved = lock["packages"]["node_modules/markdown-it"]
    assert resolved["version"] == "14.3.3"
    assert resolved["resolved"].endswith("/markdown-it-14.3.3.tgz")


def test_zod_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["zod"] == "4.6.6"
    resolved = lock["packages"]["node_modules/zod"]
    assert resolved["version"] == "4.6.6"
    assert resolved["resolved"].endswith("/zod-4.6.6.tgz")


def test_vite_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["vite"] == "7.3.7"
    resolved = lock["packages"]["node_modules/vite"]
    assert resolved["version"] == "7.3.7"
    assert resolved["resolved"].endswith("/vite-7.3.7.tgz")


def test_tar_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["tar"] == "8.0.2"
    resolved = lock["packages"]["node_modules/tar"]
    assert resolved["version"] == "8.0.2"
    assert resolved["resolved"].endswith("/tar-8.0.2.tgz")


def test_architect_hydrate_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["@architect/hydrate"] == "6.0.2"
    resolved = lock["packages"]["node_modules/@architect/hydrate"]
    assert resolved["version"] == "6.0.2"
    assert resolved["resolved"].endswith("/hydrate-6.0.2.tgz")


def test_architect_inventory_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["@architect/inventory"] == "6.0.0"
    resolved = lock["packages"]["node_modules/@architect/inventory"]
    assert resolved["version"] == "6.0.0"
    assert resolved["resolved"].endswith("/inventory-6.0.0.tgz")


def test_cross_spawn_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["cross-spawn"] == "7.1.1"
    resolved = lock["packages"]["node_modules/cross-spawn"]
    assert resolved["version"] == "7.1.1"
    assert resolved["resolved"].endswith("/cross-spawn-7.1.1.tgz")


def test_asamuzakjp_css_color_is_pinned_to_a_fixed_version():
    pkg = _read("package.json")
    lock = _read("package-lock.json")

    assert pkg["overrides"]["@asamuzakjp/css-color"] == "8.0.0"
    resolved = lock["packages"]["node_modules/@asamuzakjp/css-color"]
    assert resolved["version"] == "8.0.0"
    assert resolved["resolved"].endswith("/css-color-8.0.0.tgz")
