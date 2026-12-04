#!/usr/bin/env python3
"""Prepare reviewable portable Skill mirrors; never modify git refs or secrets."""
import argparse,shutil
from pathlib import Path
from check_sync import manifest,differences

def sync(source,target):
    source,target=Path(source).resolve(),Path(target).resolve()
    if source==target or source in target.parents or target in source.parents:raise ValueError('overlapping roots')
    before=manifest(target);desired=manifest(source)
    for name in sorted(before.keys()-desired.keys()):
        p=target/name
        if p.is_symlink() or not p.resolve().is_relative_to(target):raise ValueError('unsafe target '+name)
    for name in desired:
        src=source/name;dst=target/name
        if src.is_symlink() or dst.is_symlink() or not src.resolve().is_relative_to(source) or not dst.resolve().is_relative_to(target):
            raise ValueError('unsafe path '+name)
    for name in sorted(before.keys()-desired.keys()):(target/name).unlink()
    for name in differences(before,desired):
        if name not in desired:continue
        dst=target/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source/name,dst)
    if differences(desired,manifest(target)):raise ValueError('mirror parity failed')
    return len(differences(before,desired))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('targets',nargs='+',type=Path);a=p.parse_args()
    for t in a.targets:print(f'{t}: synchronized {sync(a.source,t)} files')
if __name__=='__main__':main()
