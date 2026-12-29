#!/usr/bin/env python3
"""New Year look for port2port.nxy.io.

  python3 yeni-il/qur.py qoy 2028     put it on, celebrating the start of 2028 (off by itself on 8 January 2028)
  python3 yeni-il/qur.py yigisdir     take it off; every other part of the pages stays as it is

Everything it writes stands between the two marks below, so it can always be found and removed.
"""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent; SITE = H.parent
A, Z = '/*YENI-IL*/', '/*YENI-IL-SON*/'
WHAT = {'index.html': '{snow:5,gar:1,hat:1,caps:1,pill:1,sled:1,tap:1,gift:1,vill:1}',   # what the main page shows
        'privacy.html': '{snow:13,gar:1,caps:1,tap:1,vill:1}'}                            # calmer: it is for reading

def strip(s): return re.sub(re.escape(A) + r'.*?' + re.escape(Z), '', s, flags=re.S)

def put(s, name, year):
    def before(mark, text):
        nonlocal s
        if s.count(mark) != 1: sys.exit(f'{name}: "{mark}" is there {s.count(mark)} times, expected once. The page has changed: place the look by hand.')
        s = s.replace(mark, A + text + Z + mark)
    css = (H / 'bezek.css').read_text('utf-8'); js = (H / 'bezek.js').read_text('utf-8').replace('__IL__', str(year))
    before('</style>', '\n' + css)
    before('window.frame=()=>{', '\n' + js)
    s = s.replace('window.frame=()=>{', 'window.frame=()=>{' + A + 'nyRun(clock());' + Z)
    before('(function loop(){', f'if(nyD()<NYX)nyOn({WHAT[name]},clock());\n')
    return s

if len(sys.argv) < 2 or sys.argv[1] not in ('qoy', 'yigisdir') or (sys.argv[1] == 'qoy' and len(sys.argv) < 3): sys.exit(__doc__)
out = {}
for name in WHAT:
    s = strip((SITE / name).read_text('utf-8'))
    out[name] = put(s, name, int(sys.argv[2])) if sys.argv[1] == 'qoy' else s
for name, s in out.items(): (SITE / name).write_text(s, 'utf-8')
print('done:', ' '.join(sys.argv[1:]))
