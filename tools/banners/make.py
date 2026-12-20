import math, random
W,H=1920,420
GOLD='#fdb90a'; SUN='#fd4f01'; IVORY='#f6efdd'; PANEL='#1a1409'
def doc(body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="xMaxYMid slice" role="img" aria-hidden="true">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0a0a0a"/><stop offset=".5" stop-color="#120e07"/><stop offset="1" stop-color="#26180a"/></linearGradient>
<radialGradient id="glow" cx=".78" cy=".5" r=".45"><stop offset="0" stop-color="{GOLD}" stop-opacity=".30"/><stop offset=".6" stop-color="{SUN}" stop-opacity=".08"/><stop offset="1" stop-color="{SUN}" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd54a"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff7a3a"/><stop offset="1" stop-color="{SUN}"/></linearGradient>
<radialGradient id="orb" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff2b8"/><stop offset=".45" stop-color="{GOLD}"/><stop offset="1" stop-color="#b86a00"/></radialGradient>
<pattern id="dots" width="36" height="36" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="#ffffff" fill-opacity=".08"/></pattern>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
{body}
</svg>'''
def line(x1,y1,x2,y2,c=GOLD,w=3,o=1,cap='round'):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w:.2f}" stroke-opacity="{o:.2f}" stroke-linecap="{cap}"/>'
def circ(x,y,r,fill='none',stroke=None,w=2,o=1,fo=1):
    s=f' stroke="{stroke}" stroke-width="{w}" stroke-opacity="{o}"' if stroke else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{fo}"{s}/>'
def poly(pts,fill='none',stroke=GOLD,w=3,o=1,fo=1):
    p=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    return f'<polygon points="{p}" fill="{fill}" fill-opacity="{fo}" stroke="{stroke}" stroke-width="{w}" stroke-opacity="{o}" stroke-linejoin="round"/>'
def grp(inner,x=0,y=0,s=1,rot=0,op=1):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" opacity="{op}">{inner}</g>'

def helix(x0,x1,cy,A,lam,phase=0,op=1,sw=6,rungs=True,fade=260):
    out=[];step=5;n=int((x1-x0)/step);pts=[]
    for i in range(n+1):
        x=x0+i*step;t=2*math.pi*(x-x0)/lam+phase
        pts.append((x,cy+A*math.sin(t),cy-A*math.sin(t),math.cos(t)))
    if rungs:
        for i in range(0,n,6):
            x,y1,y2,c=pts[i]
            d=abs(c); rp=min(1,(x-x0)/fade)
            out.append(line(x,y1,x,y2,IVORY,2,(.18*op+.12*op*(1-d))*rp))
            out.append(circ(x,y1,3.2+2*(1-d),GOLD,fo=(.5*op+.4*op*(1-d))*rp))
            out.append(circ(x,y2,3.2+2*(1-d),SUN,fo=(.5*op+.4*op*(1-d))*rp))
    for a,b in zip(pts,pts[1:]):
        d=(a[3]+b[3])/2;k=(d+1)/2;rp=min(1,(a[0]-x0)/fade)
        out.append(line(a[0],a[1],b[0],b[1],GOLD,sw*(.55+.7*k),(.3+.7*k)*op*rp))
        k2=1-k
        out.append(line(a[0],a[2],b[0],b[2],SUN,sw*(.55+.7*k2),(.3+.7*k2)*op*rp))
    return ''.join(out)

def phage(x,y,s=1,rot=0,op=1):
    g=poly([(0,-120),(52,-90),(52,-30),(0,0),(-52,-30),(-52,-90)],PANEL,GOLD,4,1,.92)
    g+=''.join([f'<polyline points="-52,-90 0,-60 52,-90" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="2"/>',
                f'<polyline points="-52,-30 0,-60 52,-30" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="2"/>',
                line(0,-60,0,0,GOLD,2,.55),line(0,-120,0,-60,GOLD,2,.55)])
    g+=f'<rect x="-15" y="2" width="30" height="11" rx="3" fill="url(#sun)"/>'
    g+=f'<rect x="-9" y="13" width="18" height="112" fill="{PANEL}" stroke="{GOLD}" stroke-width="3"/>'
    for k in range(1,8): g+=line(-9,13+k*14,9,13+k*14+4,GOLD,1.6,.55)
    g+=poly([(-30,125),(30,125),(22,141),(-22,141)],'url(#sun)',SUN,2)
    for sx in (-1,1):
        g+=f'<polyline points="{sx*22},138 {sx*82},176 {sx*104},232" fill="none" stroke="{IVORY}" stroke-opacity=".75" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        g+=f'<polyline points="{sx*10},141 {sx*40},198 {sx*46},238" fill="none" stroke="{IVORY}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    return grp(g,x,y,s,rot,op)

def antibody(x,y,s=1,rot=0,op=1,col=GOLD):
    g=''
    for sx in (-1,1):
        g+=line(0,0,sx*62,-86,col,17,1)+circ(sx*62,-86,11,'url(#sun)')
        g+=line(0,0,sx*62,-86,PANEL,5,.6)
    g+=line(0,0,0,96,col,17,1)+line(0,0,0,96,PANEL,5,.6)
    return grp(g,x,y,s,rot,op)

def hexagon(cx,cy,r,rot=0):
    return [(cx+r*math.cos(math.radians(60*i+rot)),cy+r*math.sin(math.radians(60*i+rot))) for i in range(6)]

def avatar(x,y,r=30,op=1):
    g=circ(0,0,r,'url(#orb)')+circ(0,-r*.2,r*.3,IVORY,fo=.95)+f'<path d="M{-r*.55},{r*.62} Q0,{-r*.1} {r*.55},{r*.62} Z" fill="{IVORY}" fill-opacity=".95"/>'
    return grp(g,x,y,1,0,op)

banners={}
# ---- home: helix + phages
b=helix(700,1960,250,88,360,phase=.9,op=.8,sw=5.5)
b+=phage(1690,150,.88,8,1)+phage(1250,110,.46,-16,.7)+phage(1880,310,.36,22,.5)
banners['home']=b
# ---- research: hexagon lattice + antibodies
b=''
random.seed(4)
cx0,cy0=1260,70;R=46
for row in range(5):
    for col in range(9):
        x=cx0+col*R*1.5; y=cy0+row*R*1.732+(R*.866 if col%2 else 0)
        o=.12+.5*random.random()
        fill=random.random()<.22
        b+=poly(hexagon(x,y,R-4,0),'url(#gold)' if fill else 'none',GOLD,2.2,o if not fill else .7,.22 if fill else 0)
        if random.random()<.25: b+=circ(x,y,6,'url(#sun)')
b+=antibody(1010,200,1.15,-10,.95)+antibody(1130,330,.7,18,.6)
b+=helix(700,1000,330,26,190,phase=1,op=.5,sw=4)
banners['research']=b
# ---- publications: papers + citation bars
b=''
def paper(x,y,rot,op=1,accent=GOLD):
    g=f'<rect x="-70" y="-92" width="140" height="184" rx="12" fill="{PANEL}" fill-opacity=".92" stroke="{IVORY}" stroke-opacity=".5" stroke-width="2"/>'
    g+=line(-48,-62,26,-62,accent,5)
    for i,wd in enumerate([92,70,98,60,84,46]): g+=line(-48,-36+i*20,-48+wd,-36+i*20,IVORY,3.5,.55)
    return grp(g,x,y,1,rot,op)
b+=paper(1180,190,-9,.7)+paper(1320,235,6,.85,SUN)+paper(1470,175,-4,1)
bars=[40,64,48,92,70,128,110,170,150,210]
for i,h in enumerate(bars):
    b+=f'<rect x="{1640+i*26}" y="{360-h}" width="16" height="{h}" rx="4" fill="url(#gold)" fill-opacity="{.35+.06*i:.2f}"/>'
b+=f'<polyline points="{" ".join(f"{1648+i*26},{360-h-26}" for i,h in enumerate(bars))}" fill="none" stroke="{SUN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
b+=''.join(circ(1648+i*26,360-h-26,6,SUN) for i,h in enumerate(bars))
banners['publications']=b
# ---- people: network of avatars
nodes=[(1180,130),(1330,250),(1230,320),(1500,150),(1560,290),(1720,210),(1820,330),(1690,90),(1420,350)]
edges=[(0,1),(1,2),(0,2),(1,3),(1,4),(3,4),(3,7),(4,5),(5,7),(5,6),(4,8),(1,8),(2,8)]
b=''.join(line(*nodes[a],*nodes[c],IVORY,2.5,.35) for a,c in edges)
b+=''.join(avatar(x,y,34 if i in (1,4,5) else 26,.95) for i,(x,y) in enumerate(nodes))
banners['people']=b
# ---- news: broadcast rings + pulse
b=''
for i,r in enumerate([40,86,134,184,236]): b+=circ(1240,215,r,'none',GOLD,3 if i<4 else 2,.9-.17*i)
b+=circ(1240,215,15,'url(#orb)')
pulse=[(1520,250),(1600,250),(1640,170),(1685,350),(1735,95),(1785,300),(1815,250),(1900,250)]
b+=f'<polyline points="{" ".join(f"{x},{y}" for x,y in pulse)}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
for i in range(14): b+=f'<rect x="{1530+i*26}" y="{385-(20+((i*37)%58))}" width="14" height="{20+((i*37)%58)}" rx="3" fill="url(#sun)" fill-opacity=".6"/>'
banners['news']=b
# ---- blog: ribbons + pen nib
b=''
for i,(c,o) in enumerate([(GOLD,.9),(SUN,.7),(IVORY,.45),(GOLD,.5),(SUN,.4)]):
    y0=290-i*38
    b+=f'<path d="M900,{y0+20} C1150,{y0-110} 1350,{y0+120} 1600,{y0-20} S1800,{y0-60} 1960,{y0-10}" fill="none" stroke="{c}" stroke-opacity="{o}" stroke-width="{4-i*.4:.1f}" stroke-linecap="round"/>'
nib=poly([(0,0),(34,-18),(52,-120),(-8,-130),(-30,-24)],'url(#gold)',GOLD,3)+poly([(-8,-130),(52,-120),(62,-190),(2,-204)],'url(#sun)',SUN,3)+line(10,-34,6,-86,PANEL,5)+circ(10,-90,8,PANEL)
b+=grp(nib,1650,330,1.05,32,1)
b+=''.join(circ(1490-i*34,345+i*8,6-i,IVORY,fo=.8-i*.15) for i in range(3))
banners['blog']=b
# ---- galleries: tilted frames
def frame(x,y,rot,s=1,op=1):
    g=f'<rect x="-100" y="-72" width="200" height="144" rx="10" fill="{PANEL}" stroke="{IVORY}" stroke-opacity=".7" stroke-width="4"/>'
    g+=f'<rect x="-84" y="-56" width="168" height="112" rx="4" fill="url(#glow)" fill-opacity=".9"/>'
    g+=f'<polygon points="-84,56 -34,-8 0,30 30,-2 84,56" fill="url(#gold)" fill-opacity=".85"/>'+circ(46,-26,14,'url(#sun)')
    return grp(g,x,y,s,rot,op)
b=frame(1230,160,-8,1.0,.7)+frame(1400,270,5,1.15,.95)+frame(1600,150,9,.95,.85)+frame(1760,290,-6,.8,.6)
banners['galleries']=b
# ---- protocols: flask, tubes, numbered steps
flask=f'<path d="M-18,-110 L-18,-30 L-92,70 Q-104,96 -78,96 L78,96 Q104,96 92,70 L18,-30 L18,-110" fill="{PANEL}" stroke="{IVORY}" stroke-opacity=".8" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><path d="M-62,30 L62,30 L92,70 Q104,96 78,96 L-78,96 Q-104,96 -92,70 Z" fill="url(#sun)" fill-opacity=".85"/>'+line(-26,-110,26,-110,IVORY,6,.9)+''.join(circ(-20+i*22,56+(i%2)*14,5,IVORY,fo=.8) for i in range(4))
b=grp(flask,1240,225,1.1,0,1)
for i,(c,fh) in enumerate([(GOLD,.45),(SUN,.65),(GOLD,.8)]):
    x=1420+i*52
    b+=f'<rect x="{x}" y="120" width="30" height="190" rx="15" fill="{PANEL}" stroke="{IVORY}" stroke-opacity=".75" stroke-width="3.5"/><rect x="{x+4}" y="{310-190*fh+10:.0f}" width="22" height="{190*fh-14:.0f}" rx="11" fill="{c}" fill-opacity=".85"/>'
for i,(x,c) in enumerate([(1680,'url(#gold)'),(1770,'url(#sun)'),(1860,'url(#gold)')]):
    b+=circ(x,215,34,c)+f'<text x="{x}" y="230" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="42" text-anchor="middle" fill="#121212">{i+1}</text>'
    if i<2: b+=line(x+42,215,x+48,215,IVORY,3,.6)+line(x+54,215,x+60,215,IVORY,3,.6)
banners['protocols']=b
# ---- inspirations: bulb + constellation
b=''
for k in range(9):
    a=math.radians(-180+k*22.5)
    if -179<math.degrees(a)<1 or True: pass
for k in range(9):
    a=math.radians(180+k*22.5)
    b+=line(1260+math.cos(a)*118,205+math.sin(a)*118,1260+math.cos(a)*152,205+math.sin(a)*152,GOLD,6,.9)
b+=circ(1260,205,92,'url(#orb)')+f'<rect x="1226" y="304" width="68" height="26" rx="8" fill="{IVORY}" fill-opacity=".7"/><rect x="1236" y="334" width="48" height="16" rx="8" fill="{IVORY}" fill-opacity=".5"/>'
b+=f'<path d="M1235,255 Q1260,195 1285,255" fill="none" stroke="{PANEL}" stroke-opacity=".5" stroke-width="5" stroke-linecap="round"/>'
stars=[(1520,90),(1590,170),(1680,110),(1740,215),(1660,300),(1820,150),(1850,300),(1560,320),(1470,230)]
ed=[(0,1),(1,2),(2,3),(1,3),(3,4),(2,5),(5,3),(3,6),(4,7),(7,8),(8,1),(8,4)]
b+=''.join(line(*stars[a],*stars[c],IVORY,2,.4) for a,c in ed)+''.join(circ(x,y,6+(i%3)*2,IVORY,fo=.9)+circ(x,y,14+(i%3)*3,'none',GOLD,1.5,.4) for i,(x,y) in enumerate(stars))
banners['inspirations']=b
# ---- contact: map pin + ripples + grid
b=''
for i in range(7): b+=line(1180,60+i*52,1900,60+i*52,IVORY,1,.10)
for i in range(13): b+=line(1180+i*60,40,1180+i*60,400,IVORY,1,.10)
for r,o in [(210,.18),(150,.3),(95,.5)]: b+=f'<ellipse cx="1530" cy="340" rx="{r*1.5}" ry="{r*.34}" fill="none" stroke="{GOLD}" stroke-opacity="{o}" stroke-width="3"/>'
pin=f'<path d="M0,0 C-70,-92 -78,-130 -78,-160 A78,78 0 1 1 78,-160 C78,-130 70,-92 0,0 Z" fill="url(#gold)" stroke="#fff3c4" stroke-width="3"/>'+circ(0,-160,30,PANEL)+circ(0,-160,14,'url(#sun)')
b+=grp(pin,1530,345,1.0)
b+=circ(1230,120,9,'url(#sun)')+circ(1840,110,9,'url(#sun)')+circ(1760,330,9,'url(#sun)')
b+=line(1230,120,1530,185,GOLD,2,.4)+line(1840,110,1530,185,GOLD,2,.4)+line(1760,330,1530,185,GOLD,2,.4)
banners['contact']=b
import os
os.makedirs('out',exist_ok=True)  # writes ./out/*.svg ; copy them to public/banners/
for k,v in banners.items(): open(f'out/{k}.svg','w').write(doc(v))
print(list(banners))
