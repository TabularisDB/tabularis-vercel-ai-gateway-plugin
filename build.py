#!/usr/bin/env python3
"""Build the universal declarative Vercel AI Gateway assistant archive."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, default=Path('dist'))
args = parser.parse_args()
root = Path(__file__).resolve().parent
# The registry reads these from the repository; the application rejects them in a package.
REGISTRY_ONLY = ('screenshots', 'tags')
manifest = json.loads((root / '.tabularium').read_text(encoding='utf-8'))
packaged = {key: value for key, value in manifest.items() if key not in REGISTRY_ONLY}
assert manifest['id'] == 'vercel-ai-gateway' and manifest['kind'] == 'ai-assistant'
assert manifest['ai_assistant']['api_version'] == 1
args.output.mkdir(parents=True, exist_ok=True)
output = args.output / f"vercel-ai-gateway-{manifest['version']}-universal.zip"
with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
    archive.writestr('.tabularium', json.dumps(packaged, indent=2, ensure_ascii=False) + '\n')
    for name in ['icon.svg', 'README.md', 'LICENSE']:
        archive.write(root / name, name)
print(output)
