"""Check the distribution as downloaded, before editing or rebuilding."""
from pathlib import Path
import hashlib
root = Path(__file__).resolve().parents[1]
records = (root/'SHA256SUMS').read_text().splitlines()
problems = []
for entry in records:
    expected, name = entry.split('  ', 1)
    f = root/name
    if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != expected:
        problems.append(name)
if problems:
    raise SystemExit('Missing or changed: '+', '.join(problems))
print(f'All {len(records)} release files match the supplied checksums.')
