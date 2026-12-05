"""Check archived-file preservation and Python syntax, not scientific correctness."""
from pathlib import Path
import ast
import hashlib
import json

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
python_count = 0
for item in manifest['files']:
    path = root / item['repository_path']
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != item['sha256']:
        raise SystemExit('Checksum mismatch: ' + item['repository_path'])
    if path.suffix == '.py':
        ast.parse(raw.decode('utf-8-sig'), filename=item['repository_path'])
        python_count += 1
print(f"Verified {len(manifest['files'])} file checksums; parsed {python_count} Python scripts.")
print('No production processing, R execution or scientific result reproduction performed.')
