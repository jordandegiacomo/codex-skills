#!/usr/bin/env python3
"""Offline catalog, skill structure, local link and checksum validation."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def inspect():
    errors = []
    catalog = json.loads((ROOT / 'catalog.json').read_text())
    if catalog.get('schema_version') != 1:
        errors.append('Unsupported catalog schema version')
    entries = catalog.get('skills', [])
    names = set()
    paths = set()
    for entry in entries:
        name = entry.get('name', '')
        relative = entry.get('path', '')
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
            errors.append(f'Invalid skill name: {name!r}')
        if name in names:
            errors.append(f'Duplicate catalog name: {name}')
        names.add(name)
        if relative != f'skills/{name}':
            errors.append(f'Unexpected skill path: {relative}')
        paths.add(relative)
        path = ROOT / relative / 'SKILL.md'
        if not path.is_file():
            errors.append(f'Missing entry point: {relative}/SKILL.md')
            continue
        text = path.read_text()
        if not text.startswith('---\n') or '\n---\n' not in text[4:]:
            errors.append(f'Missing YAML frontmatter: {relative}')
            continue
        frontmatter = text.split('---', 2)[1]
        field = re.search(r'^name:\s*[\'\"]?([^\n\'\"]+)', frontmatter, re.M)
        if not field or field.group(1).strip() != name:
            errors.append(f'Frontmatter name disagrees with catalog: {relative}')
        if not re.search(r'^description:\s*\S', frontmatter, re.M):
            errors.append(f'Missing activation description: {relative}')
        for child in path.parent.rglob('*'):
            if child.is_symlink():
                errors.append(f'In-package symlink needs review: {child.relative_to(ROOT)}')
            if child.is_file() and (child.suffix in ('.p8', '.pem') or child.name.startswith('.env')):
                errors.append(f'Unexpected cache/secret file type: {child.relative_to(ROOT)}')
    actual = {str(p.parent.relative_to(ROOT)) for p in (ROOT / 'skills').glob('*/SKILL.md')}
    if actual != paths:
        errors.append('Catalog and skills directory disagree')
    for path in ROOT.rglob('*.md'):
        if '.git' in path.relative_to(ROOT).parts:
            continue
        for destination in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if ':' in destination or destination.startswith(('#', '<')) or '<' in destination:
                continue
            target = destination.split('#')[0]
            if target and not (path.parent / target).exists():
                errors.append(f'Broken local link in {path.relative_to(ROOT)}: {destination}')
    files = {
        str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted((ROOT / 'skills').rglob('*'))
        if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'
    }
    return errors, files, len(entries)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-manifest', action='store_true')
    args = parser.parse_args()
    errors, files, count = inspect()
    manifest = ROOT / 'skill-manifest.json'
    if not errors and args.write_manifest:
        manifest.write_text(json.dumps({'algorithm': 'sha256', 'files': files}, indent=2) + '\n')
    if not manifest.is_file() or json.loads(manifest.read_text()) != {'algorithm': 'sha256', 'files': files}:
        errors.append('Skill manifest differs; inspect changes and regenerate it intentionally')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'Validated {count} skill(s), {len(files)} skill files, catalog, local links and checksums.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
