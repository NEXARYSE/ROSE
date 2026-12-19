"""Package a ROSE Windows release from built executables and a runtime assets folder."""
import argparse
import hashlib
import zipfile
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--assets', type=Path, required=True, help='Directory containing D3D12, licenses, shader-replace, SDL3.dll and its license')
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parent.parent
args.output.mkdir(parents=True, exist_ok=True)
items = []
for folder in ('D3D12', 'licenses', 'shader-replace'):
    directory = args.assets / folder
    if not directory.is_dir():
        raise SystemExit(f'Missing required assets: {directory}')
    items.extend((file, file.relative_to(args.assets).as_posix()) for file in directory.rglob('*') if file.is_file())
for name in ('SDL3.dll', 'sdl3-license.txt', 'LICENSE'):
    items.append((args.assets / name, name))
for name in ('README.md', 'UPSTREAM-README.md'):
    items.append((root / name, name))
items += [(root / 'launcher/src-tauri/target/release/larp-launcher.exe', 'ROSE.exe'),
          (root / 'target/release/vodka.exe', 'ROSE-runtime.exe')]
archive = args.output / 'ROSE-win64.zip'
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as output:
    for file, name in items:
        if file.is_symlink() or not file.is_file():
            raise SystemExit(f'Missing or linked release member: {file}')
        output.write(file, name)
with zipfile.ZipFile(archive) as output:
    if output.testzip() is not None:
        raise SystemExit('Corrupt release archive')
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(args.output / 'SHA256SUMS.txt').write_text(f'{digest}  {archive.name}\n', encoding='ascii')
print(f'Created {archive} with {len(items)} files and SHA256SUMS.txt')
