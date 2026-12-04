#!/usr/bin/env python3
"""Compare portable Skill files byte-for-byte; ignore repository CI and generated caches."""
import argparse
import hashlib
from pathlib import Path

SKIP={'.git','.github','__pycache__','.pytest_cache','.venv','output'}

def manifest(root):
    root=Path(root)
    if not (root/'SKILL.md').is_file():
        raise ValueError(f'not a skill directory: {root}')
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and not SKIP.intersection(p.relative_to(root).parts)
            and p.suffix not in ('.pyc','.pyo')}

def differences(a,b):
    return [p for p in sorted(a.keys()|b.keys()) if a.get(p)!=b.get(p)]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directories',nargs='+',type=Path);a=p.parse_args()
    if len(a.directories)<2:p.error('provide at least two skill directories')
    baseline=manifest(a.directories[0]);failed=False
    for root in a.directories[1:]:
        changed=differences(baseline,manifest(root))
        print(f'{root}: '+('DIFFER '+', '.join(changed) if changed else f'MATCH ({len(baseline)} files)'))
        failed|=bool(changed)
    return int(failed)

if __name__=='__main__':
    raise SystemExit(main())
