import sys, os, re, json, shutil, urllib.parse as up
sys.path.insert(0,'/home/claude/gen')
from lib import *
OUT='/home/claude/site'
for d in ['src/content/news','src/content/projects','src/content/protocols','src/content/blog','src/data','scripts']:
    shutil.rmtree(f'{OUT}/{d}',ignore_errors=True) if d.startswith('src/content') else None
    os.makedirs(f'{OUT}/{d}',exist_ok=True)
manifest={}
def reg(url):
    hh=h(url); manifest.setdefault(hh,url); return hh
PROFILE='https://mylabsut.github.io/mylab-profile/'
INTERNAL={'':'/','home':'/','publications':'/publications/','projects':'/projects/','projects/phage-display':'/projects/phage-display/',
 'projects/enzyme-tech':'/projects/enzyme-tech/','projects/anti-inflamation':'/projects/anti-inflammation/','people':'/people/',
 'people/current-members':'/people/','people/collaboration':'/people/collaboration/','people/alumni-members':'/people/alumni/',
 'people/invited-speakers':'/people/collaboration/#invited-speakers','people/visiting-students':'/people/collaboration/#visiting-students',
 'blog':'/blog/','blog/creating-a-scientific-poster':'/blog/creating-a-scientific-poster/','my-news':'/news/',
 'my-news/awards':'/news/category/awards/','my-news/awards/5th-sut-nac':'/news/5th-sut-nac/','my-news/awards/gold-medal-in-china':'/news/gold-medal-in-china/',
 'my-news/awards/best-oral-and-best-poster':'/news/best-oral-and-best-poster/','my-news/celebrations/congratulations-my-winners':'/news/congratulations-my-winners/',
 'my-news/celebrations/congratulations-dr-sabita-prajapati':'/news/congratulations-dr-sabita-prajapati/',
 'my-news/celebrations/farewell-to-dr-waheni-rizki-aprilia':'/news/farewell-to-dr-waheni-rizki-aprilia/',
 'my-news/participations/synbio-challenges-trip-shenzhen':'/news/synbio-challenges-shenzhen/',
 'my-news/publications/istomina-2025-in-new-biotechnology':'/news/istomina-2025-new-biotechnology/',
 'my-news/publications/min-2024-in-microbiological-research':'/news/min-2024-microbiological-research/',
 'inspirations':'/inspirations/','inspirations/mary-brunkow-won-the-2025-nobel-prize':'/inspirations/','protocols':'/protocols/',
 'protocols/fbs-heat-inactivation':'/protocols/fbs-heat-inactivation/','galleries':'/galleries/','galleries/my-awards':'/news/my-awards/',
 'contact':'/contact/','contact/montarop':PROFILE,'contact/montarop/cv-of-pi':PROFILE}
def unredirect(u):
    m=re.match(r'https://www\.google\.com/url\?q=([^&]+)',u)
    return up.unquote(m.group(1)) if m else u
def mapurl(u):
    u=re.sub(r'[?&]authuser=0','',unredirect(u))
    m=re.match(r'https://sites\.google\.com/view/mylabatsut/?([^#?]*)(#.*)?$',u)
    if m: return INTERNAL.get(m.group(1).strip('/'),'/')
    return u
def fixlinks(t): return re.sub(r'(\]\()([^)\s]+)(\))',lambda m:m.group(1)+mapurl(m.group(2))+m.group(3),t)
ANCHOR_ONLY=re.compile(r'^(\[[^\]]+\]\(https://sites\.google\.com/[^)]*#h\.[^)]*\)\s*)+$')
def fm(d):
    L=['---']
    for k,v in d.items():
        if v in (None,[],''): continue
        L.append(f'{k}: {json.dumps(v,ensure_ascii=False)}')
    return '\n'.join(L+['---',''])
def write(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w',encoding='utf-8').write(txt)
def clean_text(t):
    t=fixlinks(t)
    t=re.sub(r'[ \t]+\n','\n',t)
    t=t.replace('\u00a0',' ')
    for a,b in {'hapiness':'happiness','labotaroy':'laboratory','Mynmar':'Myanmar','Birtday':'Birthday','Buidling':'Building'}.items(): t=t.replace(a,b)
    return t.strip()
def bigpic(t):
    return re.sub(r'^(The Big Picture:.*)$',r'### \1',t,flags=re.M)

# ---------- gallery-style posts ----------
def gallery_post(page,slug,title,category,year=None,summary=None,skip_h=2,cover=None,first_img_cover=False,
                 links=None,default_section='Photos',extra_sections=None,tail_note=None,head_note=None):
    bl=stream(page); i=0; seen=0
    while i<len(bl) and seen<skip_h:
        if bl[i][0]=='h': seen+=1
        i+=1
    body=[]; sections=[]; pending=None; cov=None; cur=None
    RENAME={'Galleries':'Gallery','GallEries':'Gallery','2000-2020':'2000–2020'}
    if head_note: body.append(head_note)
    for b in bl[i:]:
        if b[0]=='h': pending=RENAME.get(b[2],b[2]); cur=None; continue
        if b[0]=='social': continue
        if b[0]=='img':
            imgs=[reg(u) for u,l in b[1]]
            if first_img_cover and cov is None and not sections and pending is None:
                cov=imgs[0]; imgs=imgs[1:]
                if not imgs: continue
            if pending:
                cur={'title':pending,'images':[]}; sections.append(cur); pending=None
            elif cur is None:
                cur={'title':default_section,'images':[]}; sections.append(cur)
            cur['images']+=imgs
            continue
        txt=b[1]
        if ANCHOR_ONLY.match(txt) or 'Write a caption' in txt: continue
        if pending: body.append('## '+pending); pending=None
        body.append(clean_text(txt))
    for s in (extra_sections or []): sections.append(s)
    if tail_note: body.append(tail_note)
    c=cover or cov or (sections[0]['images'][0] if sections else None)
    d={'title':title,'category':category,'year':year,'summary':summary,'cover':c,'links':links or [],'sections':sections}
    write(f'{OUT}/src/content/news/{slug}.md',fm(d)+'\n'+'\n\n'.join(body)+'\n')
    return slug

AW=stream('Awards')
awards_gallery=[reg(u) for t in AW[AW.index(next(x for x in AW if x[0]=='h' and x[2]=='Gallery'))+1:] if t[0]=='img' for u,l in t[1]]
COV=dict(gold='51e7b34aeda3',nac='9dfcdd6a61ae',winners='2a9e624e9d32',oral='47cd668e1a62')
def cover_for(hh):  # find the full hash->url in pages (reg by hash lookup)
    for t,b in pages.items():
        for a,u in IMG.findall(b):
            if h(u)==hh: return reg(u)
for k,v in COV.items(): cover_for(v)

gallery_post('5th SUT-NAC','5th-sut-nac','5th SUT National Academic Conference (SUT-NAC)','awards',2026,'Congratulations on Poster Honorary Mention.',skip_h=2,cover=cover_for(COV['nac']),default_section='Gallery')
gallery_post('Gold Medal in China','gold-medal-in-china','Gold Medal in Shenzhen, China','awards',2026,'Heartfelt congratulations, Team GFP-nius Vajra!',skip_h=2,cover=cover_for(COV['gold']),default_section='Photos',
    links=[{'label':'Read about the SynBio Challenges trip','url':'/news/synbio-challenges-shenzhen/'}])
gallery_post('Congratulations MY Winners','congratulations-my-winners','Heartfelt Congratulations, MY Winners','awards',2026,'Congratulations to the MYLab winners.',skip_h=2,cover=cover_for(COV['winners']),default_section='Photos')
gallery_post('Best Oral and Best Poster','best-oral-and-best-poster','Best Oral and Best Poster at SUTIC 2025','awards',2025,'Best oral and best poster presentations at SUTIC 2025.',skip_h=2,cover=cover_for(COV['oral']),default_section='Photos')
# MY Awards: sections by year + extra gallery from Awards page
gallery_post('MY Awards','my-awards','MY Awards','awards',None,'Awards received by Dr. Montarop Yamabhai and the lab, 2000 to 2026.',skip_h=1,
        extra_sections=[{'title':'More award photos','images':awards_gallery}])
gallery_post('Congratulations Dr. Sabita Prajapati','congratulations-dr-sabita-prajapati','Congratulations, Dr. Sabita Prajapati','celebrations',None,'Celebrating Dr. Sabita’s PhD graduation.',skip_h=2,cover=cover_for('f6a965ccb9d9'),default_section='Photos')
gallery_post('Farewell Dr. Sabita','farewell-dr-sabita','Farewell, Dr. Sabita','celebrations',None,'A farewell gathering for Dr. Sabita Prajapati.',skip_h=2,default_section='Gallery')
gallery_post('Farewell to Dr. Waheni Rizki Aprilia','farewell-to-dr-waheni-rizki-aprilia','Farewell to Dr. Waheni Rizki Aprilia','celebrations',2025,'A farewell gathering for Dr. Waheni Rizki Aprilia.',skip_h=2,cover=cover_for('dc729ce16aa3'),default_section='Gallery')
gallery_post('Happy 59th Birthday Ajarn!','happy-59th-birthday-ajarn','Happy 59th Birthday, Ajarn!','celebrations',None,'The lab celebrates Prof. Yamabhai’s birthday.',skip_h=0,default_section='Gallery')
gallery_post('Synbio Challenges-Trip Shenzhen','synbio-challenges-shenzhen','SynBio Challenges, Shenzhen: Victorious Return!','participations',None,'MYLab at the SynBio Challenges in Shenzhen, China.',skip_h=2,cover=cover_for('fc2f954aa0a0'),first_img_cover=True,
    links=[{'label':'SynBio Challenges','url':'http://www.synbiochallenges.com/'}])
# papers (index cards on MY NEWS)
def paper_post(page,slug,title,year,summary,cover,links):
    d={'title':title,'category':'papers','year':year,'summary':summary,'cover':cover_for(cover) if cover else None,'links':links}
    write(f'{OUT}/src/content/news/{slug}.md',fm(d)+'\n')
drive='https://drive.google.com/file/d/1HScms1nc3HnruMbYmnvN6uN6ZaKe9iTV/view?usp=drive_link'
sd=unredirect('https://www.google.com/url?q=https%3A%2F%2Fwww.sciencedirect.com%2Fscience%2Farticle%2Fpii%2FS1871678424005405&sa=D')
paper_post('Istomina','istomina-2025-new-biotechnology','Istomina et al., 2025, New Biotechnology',2025,'New paper from MYLab in New Biotechnology.','af09fce265d7',
    [{'label':'Read the paper on ScienceDirect','url':sd},{'label':'Open the file (Google Drive)','url':drive}])
paper_post('Min','min-2024-microbiological-research','Min et al., 2024, Microbiological Research',2024,'New paper from MYLab in Microbiological Research.','0baac9bf22c2',[])
# remaining empty paper pages (Aprilia 2026, Cuoung 2026) are listed in notes, not published.

# ---------- article-style (projects, protocols, blog) ----------
def article(page,skip_h,drop_h=(),start_h2=None):
    bl=stream(page); i=0; seen=0
    while i<len(bl) and seen<skip_h:
        if bl[i][0]=='h': seen+=1
        i+=1
    out=[]; pending=None; started=start_h2 is None; run=[]; resources=[]; cover=None; want_res=False
    def flush():
        nonlocal run
        if len(run)==1: out.append(f'![](/img/{run[0]}.webp)')
        elif run: out.append('<div class="figure-row">\n'+'\n'.join(f'<img src="/img/{x}.webp" alt="" loading="lazy" decoding="async">' for x in run)+'\n</div>')
        run=[]
    for b in bl[i:]:
        if b[0]=='h':
            if not started:
                if b[2]==start_h2 or (b[1]==2 and b[2]!='from nature'): started=True
                else: continue
            flush()
            if b[2] in drop_h: pending=None; continue
            pending=b[2]; continue
        if not started:
            if b[0]=='t' and b[1].startswith('Resources'): want_res=True
            elif b[0]=='t' and want_res:
                for lab,url in re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)',b[1]):
                    if lab not in ('Link','Name'): resources.append({'label':lab.strip(),'url':mapurl(url)})
                want_res=False
            continue
        if b[0]=='img':
            if pending: flush(); out.append('## '+pending); pending=None
            for u,l in b[1]:
                hh=reg(u); cover=cover or hh; run.append(hh)
            continue
        if b[0]=='social': continue
        txt=b[1]
        if ANCHOR_ONLY.match(txt) or 'Write a caption' in txt or re.match(r'^1\. # \[',txt): continue
        flush()
        if pending: out.append('## '+pending); pending=None
        m=re.match(r'^\[Feedback on (.+?)\]\((https://forms\.gle/\w+)\)',txt,re.S)
        if m:
            body=re.sub(r'\s+',' ',m.group(1)).strip()
            out.append('**Feedback on '+body.replace('MYLAB','MYLab')+'**\n\n[Open the feedback form]('+m.group(2)+')'); continue
        out.append(bigpic(clean_text(txt)))
    flush()
    # resources may appear after started detection; collect from early blocks if none
    return '\n\n'.join(out)+'\n',resources,cover

def first_resources(page):
    res=[]; want=False
    for b in stream(page):
        if b[0]=='t' and b[1].strip()=='Resources': want=True; continue
        if want and b[0]=='t':
            for lab,url in re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)',b[1]):
                if lab not in ('Link','Name'): res.append({'label':lab.strip(),'url':mapurl(url)})
            break
    return res
proj=[('Phage Display','phage-display','Phage display','Discovering human antibodies with the “Ya-Mo 1” library, for medicines and diagnostics.',1,'f6205a5a85a6'),
      ('Enzyme Tech','enzyme-tech','Enzyme technology','Directed evolution of enzymes that turn agricultural waste into valuable bioactive compounds.',2,'aef9a17b39ff'),
      ('Anti-inflamation','anti-inflammation','Anti-inflammation','Natural oligosaccharides with strong anti-inflammatory activity, made from agricultural waste.',3,'91aa94148433')]
for page,slug,title,summ,order,cov in proj:
    body,_,_=article(page,1,start_h2='-')
    res=first_resources(page)
    # the article() 'started' logic: first H2 not 'from nature'
    write(f'{OUT}/src/content/projects/{slug}.md',fm({'title':title,'summary':summ,'order':order,'cover':cover_for(cov),'resources':res})+'\n'+body)
body,_,_=article('FBS Heat Inactivation',2,drop_h=('FBS Heat Inactivation',),start_h2='Introduction')
# the TOC and duplicated H1 are dropped; the hero image sits before 'Introduction'
fbs_hero=[reg(u) for t in stream('FBS Heat Inactivation') if t[0]=='img' for u,l in t[1]][0]
write(f'{OUT}/src/content/protocols/fbs-heat-inactivation.md',fm({'title':'FBS Heat Inactivation','summary':'What fetal bovine serum is, why cell culture needs it, how it is made, and how to heat-inactivate it.','cover':cover_for('4944bcfefa2b'),'hero':fbs_hero})+'\n'+body)
body,_,pcov=article('Creating a Scientific Poster',2)
write(f'{OUT}/src/content/blog/creating-a-scientific-poster.md',fm({'title':'Creating a Scientific Poster','summary':'Notes on making a clear scientific poster.','cover':cover_for('7754075a6504')})+'\n'+body)

# ---------- people ----------
FLAG={'🇹🇭':'Thailand','🇳🇵':'Nepal','🇲🇲':'Myanmar','🇻🇳':'Vietnam','🇷🇺':'Russia','🇮🇳':'India','🇮🇩':'Indonesia','🇵🇰':'Pakistan'}
LABELS={'Principal Investigator':'Principal investigator','Lab Management':'Lab management','Post Doctoral Researchers':'Postdoctoral researchers','PhD Scholars':'PhD scholars','MSc Graduates':'MSc students'}
def people_from(page,status):
    out=[]; label=None; cur=None; photo=None; pend_quote=False
    for b in stream(page):
        k=b[0]
        if k=='t' and b[1].strip() in LABELS: label=LABELS[b[1].strip()]; photo=None; cur=None; continue
        if k=='img': photo=reg(b[1][0][0]); continue
        if k=='h' and b[1] in (1,2) and b[2] not in ('Current','Members','Meet the MY team','LAB Alumni','Meet the MY ALUMNI team'):
            m=re.match(r'\[([^\]]+)\]\(([^)]+)\)',b[3].lstrip('# ').strip())
            cur={'name':b[2],'group':label,'status':status,'photo':photo}
            if m: cur['web']=mapurl(m.group(2))
            photo=None; out.append(cur); pend_quote=False; continue
        if cur is None: continue
        if k=='social':
            if cur['group']=='Principal investigator':
                for a,l in b[1]:
                    l=mapurl(l)
                    cur.setdefault('links',{})[{'Email':'email','Facebook':'facebook','Link':'scholar','LinkedIn':'linkedin'}[a]]=l.replace('mailto:','') if a=='Email' else l
            continue
        if k=='t':
            s=b[1].strip()
            if pend_quote:
                pend_quote=False
                if s not in LABELS and not s.startswith(('Nickname','Country','Hobbies','CV')) and not re.match(r'^\d{4}',s): cur['quote']=s; continue
            m=re.match(r'^(Nickname|Hobbies|Country|Favorite Quote|Quote|CV):\s*(.*)$',s,re.S)
            if m:
                f,v=m.group(1),m.group(2).strip()
                if f=='Nickname': cur['nickname']=v
                elif f=='Hobbies': cur['hobbies']=v
                elif f=='Country':
                    v=v.strip(); cur['flag']=v; cur['country']=FLAG.get(v,'')
                elif f in ('Favorite Quote','Quote'):
                    if v: cur['quote']=v
                    else: pend_quote=True
                continue
            if re.match(r'^\d{4}\s*-\s*(\d{4}|present)$',s): cur['years']=s.replace('-','–').replace(' ',''); continue
            if 'role' not in cur: cur['role']=s
    for p in out:
        p.setdefault('role',{'Postdoctoral researchers':'Postdoctoral researcher','PhD scholars':'PhD scholar','MSc students':'MSc student'}.get(p['group'],p['group']))
    return out
current=people_from('Current Members','current')
alumni=people_from('Alumni Members','alumni')
alumni=[p for p in alumni if p['name']!='Nguyen Cao Cuong']  # duplicate of a current member (see notes)
for p in current:
    if p['name']=='Dr. Montarop Yamabhai':
        p['links']={'email':'montarop@sut.ac.th','scholar':'https://scholar.google.co.th/citations?user=zC9iqw0AAAAJ&hl=en',
                    'linkedin':'https://www.linkedin.com/in/montarop-yamabhai-62b06140','facebook':'https://www.facebook.com/montarop.yamabhai'}
        p['profile']=PROFILE
collab=[
 {'name':'Dietmar Haltrich','group':'Visiting professors','status':'collab','role':'Visiting professor','affiliation':'BOKU University, Vienna','photo':reg_url if (reg_url:=None) else None},
]
def img_after(page,name):
    last=None
    for b in stream(page):
        if b[0]=='img': last=reg(b[1][0][0])
        if b[0]=='h' and name in b[2]: return last
dh=img_after('Collaboration','Dietmar Haltrich')
collab=[
 {'name':'Dietmar Haltrich','group':'Visiting professors','status':'collab','role':'Professor, BOKU University, Vienna','photo':dh,
  'email':'dietmar.haltrich@boku.ac.at','orcid':'https://orcid.org/0000-0002-8722-8176','address':'Muthgasse 18, 1190 Wien, Austria'},
 {'name':'Junjira S. Oliveira','group':'Invited speakers','status':'collab','role':'Invited speaker','photo':img_after('Invited Speakers','Junjira')},
 {'name':'Marilies Welt','group':'Visiting students','status':'collab','role':'Studying Biotechnology at BOKU University','photo':img_after('Visiting Students','Merilies'),'linkedin':'https://www.linkedin.com/in/marilies-welt-65b942229/'},
 {'name':'Kotchamol Sakunsansern','group':'Visiting students','status':'collab','role':'Studying Biotechnology at VISTEC','photo':img_after('Visiting Students','Kotchamol')},
]
write(f'{OUT}/src/data/people.json',json.dumps(current+alumni+collab,ensure_ascii=False,indent=1))

# ---------- site images ----------
home=[reg(u) for t in stream('HOME') if t[0]=='img' for u,l in t[1]]
cm=re.findall(r'\[!\[\]\((https://lh5[^)]+)\)([^\]]+)\]\((https://maps[^)]+)\)',pages['Contact'])
contact_places=[{'img':reg(u),'label':re.sub(r'\s+',' ',lab).strip(),'url':m} for u,lab,m in cm]
images={'home':{'hero':home[0],'who':home[1],'strength':home[2],'party':home[3]},
        'contact':{'join':reg(next(u for t in stream('Contact') if t[0]=='img' for u,l in t[1])),'places':contact_places},
        'inspirations':{'brunkow':cover_for('e7da2d33832a')}}
write(f'{OUT}/src/data/images.json',json.dumps(images,indent=1,ensure_ascii=False))

# ---------- home text ----------
sec={}; cur=None; pre=[]
for b in stream('HOME'):
    if b[0]=='h' and b[1]==2: cur=b[2]; sec[cur]=[]
    elif b[0]=='t' and cur and b[1].strip()!='---': sec[cur].append(clean_text(b[1]))
    elif b[0]=='t' and cur is None: pre.append(clean_text(b[1]))
plat=[]
for ln in sec['Our expertise'][1].split('\n'):
    ln=re.sub(r'^\d+\.\s*','',ln.strip())
    if ':' in ln: t,x=ln.split(':',1); plat.append({'title':t.strip(),'text':x.strip()})
home_json={'tagline':pre[0],'intro':sec['Molecular Biotechnology Laboratory at SUT'][0],'founder':sec['Molecular Biotechnology Laboratory at SUT'][2],
  'who':sec['Who are we?'][0],'core':sec['Our core business'][0],'strength':sec['Our strength'][0],'expertise_intro':sec['Our expertise'][0],'platforms':plat,
  'environment':sec['Protection of the environment'][0],'commitments':sec['Our commitments'][0],'research':sec['Our Research'][0],
  'where':sec['Where we are'][0],'motto':sec['Where we are'][1],'party':sec['Where we are'][3],'party_caption':sec['Where we are'][4]}
write(f'{OUT}/src/data/home.json',json.dumps(home_json,indent=1,ensure_ascii=False))
# publications + metrics
pj=json.load(open('/tmp/data.json'))
write(f'{OUT}/src/data/publications.json',json.dumps(pj['publications'],ensure_ascii=False,indent=0))
write(f'{OUT}/src/data/metrics.json',json.dumps({**pj['metrics'],'updated':pj['updated']},indent=1))

# ---------- manifest: only images actually referenced ----------
ref=set()
for root,_,fs in os.walk(f'{OUT}/src'):
    for f in fs:
        s=open(os.path.join(root,f),encoding='utf-8').read()
        ref|=set(re.findall(r'\b([0-9a-f]{12})\b',s))
used={k:v for k,v in manifest.items() if k in ref}
write(f'{OUT}/scripts/image-manifest.json',json.dumps(used,indent=1))
print('manifest',len(manifest),'used',len(used))
print(json.dumps(images,indent=1)[:900])
