"""Run against the installed wheel in a clean environment."""

import json
from importlib.metadata import distribution

from lfx.extension.loader import load_installed_extensions

dist = distribution("farlook-langflow")
manifest = dist.locate_file("farlook_langflow/extension.json")
assert json.loads(manifest.read_text())["version"] == dist.version
(bundle,) = load_installed_extensions([dist])
assert bundle.bundle == "farlook" and not bundle.errors, bundle.errors
ids = {component.namespaced_id for component in bundle.components}
expected_data = {
    f"ext:farlook:FarlookData{name}@official"
    for name in ("Categories", "Platforms", "Platform", "Methods", "Method", "Call")
}
assert expected_data <= ids, expected_data - ids
assert len(ids - expected_data) == 23, ids
print(f"Loaded {len(ids)} Farlook components from {dist.version}")
