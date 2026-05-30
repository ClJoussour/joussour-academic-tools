# -*- coding: utf-8 -*-
import os

gold_root = r"D:\GoldenShamela_v2\golden shamela"
files = [
    'Books\\7\\3067.mdb',
    'Books\\7\\6147.mdb',
    'Books\\7\\5267.mdb',
    'Books\\0\\6340.mdb',
    'Books\\9\\3119.mdb',
    'Books\\4\\5394.mdb',
    'Books\\5\\1065.mdb',
    'Books\\8\\918.mdb',
    'Books\\4\\2614.mdb',
    'Books\\5\\625.mdb',
    'Books\\8\\102958.mdb'
]

for f in files:
    p = os.path.join(gold_root, f)
    print(f"{f}: {os.path.exists(p)}")
