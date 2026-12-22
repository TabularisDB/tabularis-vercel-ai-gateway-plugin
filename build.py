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
manifest = json.loads((root / '.tabularium').read_text())
assert manifest['id'] == 'vercel-ai-gateway' and manifest['kind'] == 'ai-assistant'
assert manifest['ai_assistant']['api_version'] == 1
args.output.mkdir(parents=True, exist_ok=True)
output = args.output / f"vercel-ai-gateway-{manifest['version']}-universal.zip"
with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
    for name in ['.tabularium', 'icon.svg', 'README.md', 'LICENSE']:
        archive.write(root / name, name)
print(output)
