import re, json, hashlib, collections
RAW=open('/mnt/user-data/uploads/combined_output.md',encoding='utf-8').read().replace('\r\n','\n')
chunks=re.split(r'\n---\n\n(?=# MYLab@SUT)',RAW)
IMG=re.compile(r'!\[([^\]]*)\]\((https?://[^)\s]+)\)')
ICON_ALTS={'Email','Facebook','Link','LinkedIn','Phone number'}
BOILER=re.compile(r'^(Search this site|Embedded Files|Skip to main content|Skip to navigation|Page updated|Google Sites|Report abuse)$')
def key(url):
    return url.split('=')[0]
def h(url): return hashlib.sha1(key(url).encode()).hexdigest()[:12]
pages={}
for c in chunks:
    first=c.split('\n',1)[0]
    title=first.replace('# MYLab@SUT','').strip(' -')
    title=title or 'HOME'
    body=c.split('\n',1)[1]
    body='\n'.join(l for l in body.split('\n') if not BOILER.match(l.strip()))
    body=re.sub(r'^\s*'+re.escape(first.replace('# ',''))+r'\s*$','',body,count=1,flags=re.M)
    pages[title]=body
if __name__=='__main__':
    sets={}
    for t,b in pages.items():
        urls=[u for a,u in IMG.findall(b) if a not in ICON_ALTS]
        sets[t]=[key(u) for u in urls]
        print(f'{t!r:60} imgs={len(urls)} uniq={len(set(urls))}')
    a=set(sets['Best Oral and Best Poster']); b=set(sets['Congratulations MY Winners'])
    print('overlap best/winners',len(a&b),len(a),len(b))
    allu=collections.Counter(k for v in sets.values() for k in set(v))
    print('urls on >1 page:',sum(1 for k,n in allu.items() if n>1), 'total unique', len(allu))
    for t,v in sets.items():
        for u in set(v):
            pass
    # which pages share with which
    names=list(sets)
    for i in range(len(names)):
        for j in range(i+1,len(names)):
            s=len(set(sets[names[i]])&set(sets[names[j]]))
            if s>3: print('share',names[i],'|',names[j],s)
