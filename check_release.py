"""Check file integrity against the recorded SHA-256 manifest."""
import ast
import hashlib
import json
from pathlib import Path


def check(root=None):
    root = Path(root) if root else Path(__file__).resolve().parent
    manifest = json.loads((root/'MANIFEST_SHA256.json').read_text(encoding='utf-8'))
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    expected = set(manifest) | {'MANIFEST_SHA256.json'}
    if actual != expected:
        raise ValueError(f'Unexpected/missing files: {sorted(actual ^ expected)}')
    for name, expected_hash in manifest.items():
        p = root/name
        if p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
            raise ValueError('Manifest entries must be files within this folder')
        if p.suffix not in ('.py', '.json', '.md', '.txt') and name not in ('.gitignore', 'LICENSE'):
            raise ValueError(f'Unsupported file type: {name}')
        if hashlib.sha256(p.read_bytes()).hexdigest() != expected_hash:
            raise ValueError(f'File hash differs from the manifest: {name}')
        if p.suffix == '.py':
            ast.parse(p.read_text(encoding='utf-8'), filename=name)
        if p.suffix == '.json':
            json.loads(p.read_text(encoding='utf-8'))
    print(f'PASS: {len(actual)} files match the recorded hashes')
    return len(actual)


if __name__ == '__main__':
    check()
