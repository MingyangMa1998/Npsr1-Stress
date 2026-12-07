"""Verify the exact source-only allowlist and hashes before packaging/upload."""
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
            raise ValueError('Release entries must be ordinary files within this package')
        if p.suffix not in ('.py', '.json', '.md', '.txt') and name not in ('.gitignore', 'LICENSE'):
            raise ValueError(f'Unsupported release file type: {name}')
        if hashlib.sha256(p.read_bytes()).hexdigest() != expected_hash:
            raise ValueError(f'Changed file requires a refreshed review manifest: {name}')
        if p.suffix == '.py':
            ast.parse(p.read_text(encoding='utf-8'), filename=name)
        if p.suffix == '.json':
            json.loads(p.read_text(encoding='utf-8'))
    links = json.loads((root/'external_repositories.json').read_text(encoding='utf-8'))
    if any(x['url'] is not None or x['revision'] is not None for x in links.values()):
        raise ValueError('EEG/behavior references must remain empty for this release')
    print(f'PASS: {len(actual)} reviewed source/configuration/documentation files; no added data files')
    return len(actual)


if __name__ == '__main__':
    check()
