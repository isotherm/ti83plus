"""Match opening branches by physical ROM address on the two models."""
from collections import defaultdict
import re

def branch_destination(site,block):
    pc=int.from_bytes(bytes.fromhex(block[1][-4:]),'little')
    if pc>=0x8000 or pc>=0x4000 and site.startswith('00:'):
        return None
    return ('00' if pc<0x4000 else site[:2])+f':{pc:04X}'

def classify(base,blocks,targets):
    locations=defaultdict(set)
    for k in blocks.keys() & base.keys():
        locations[base[k]['target']].add(k)
    changed={}
    for k in blocks.keys() & base.keys():
        after,before=blocks[k]
        if k not in base or not after or after[1]==before[1]:continue
        changed[k]=[]
        if before[1][:-4]!=after[1][:-4] or not re.search(r'(?:jp|call) (?:\w+,)?0[\da-f]{4}h$',after[0]):continue
        old=branch_destination(base[k]['target'],before)
        new=branch_destination(targets[k],after)
        changed[k]=sorted(t for t in locations.get(old,()) if targets[t]==new)
    assert len(changed)==820 and sum(map(bool,changed.values()))==369
    return changed
