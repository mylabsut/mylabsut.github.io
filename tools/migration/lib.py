import re, json, hashlib, urllib.parse as up
from parse import pages, IMG, ICON_ALTS, key, h
IMGTOK=re.compile(r'\[?!\[([^\]]*)\]\((https?://[^)\s]+)\)(?:\]\(([^)\s]+)\))?')
def split_blocks(body):
    return [p.strip('\n') for p in re.split(r'\n\s*\n',body.strip()) if p.strip()]
def classify(p):
    s=p.strip()
    m=re.match(r'^(#{1,6})\s+(.*)$',s,re.S)
    if m:
        txt=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',m.group(2)).strip()
        return ('h',len(m.group(1)),txt,s)
    toks=IMGTOK.findall(s)
    if toks:
        rest=IMGTOK.sub('',s).strip()
        if not rest:
            real=[(u,l) for a,u,l in toks if a not in ICON_ALTS]
            if real: return ('img',real)
            return ('social',[(a,l) for a,u,l in toks if l])
    return ('t',s)
def stream(page):
    return [classify(b) for b in split_blocks(pages[page])]
