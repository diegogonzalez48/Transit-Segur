#!/usr/bin/env python3
"""Corregeix el lab 2.  Ús: comprova.py GRUP respostes.txt   (línies: clau = valor)"""
import pathlib, sys, tempfile
from genera import genera

if len(sys.argv) != 3: sys.exit(__doc__)
bones = genera(sys.argv[1], pathlib.Path(tempfile.mkdtemp()) / 'x.pcap')
meves = dict((x.strip() for x in l.split('=', 1)) for l in pathlib.Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if '=' in l and not l.startswith('#'))
be = 0
for k, v in bones.items():
    ok = meves.get(k, '').replace(' ', '') == v
    be += ok
    print(f'BÉ   {k}' if ok else f"NO   {k}: has posat «{meves.get(k, '')}»")
print(f'{be} de {len(bones)}')
sys.exit(be != len(bones))
