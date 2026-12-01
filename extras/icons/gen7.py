exec(open('gen6.py').read().split("# 01 21 + MINDSET")[0])
A={}
def headT(x,y,k,flip=False): return f'translate({x},{y}) scale({-k if flip else k},{k})'
def headp(x,y,k,col=WH,w=12,fill='none',closed=False,f='gs',flip=False):
    d=HEAD+(' Z' if closed else '')
    return f'<g filter="url(#{f})"><path transform="{headT(x,y,k,flip)}" d="{d}" stroke="{col}" stroke-width="{w/k:.1f}" stroke-linejoin="round" stroke-linecap="round" fill="{fill}"/></g>'
HX,HY,HK=C-20,C+30,1.45; IX,IY=C-10,C-55   # head placement + inner center (as in 02)
def stairsD(sx,sy,sw,sh,n): return ''.join(f'M{sx+i*sw} {sy-i*sh} h{sw} '+(f'v{-sh} ' if i<n-1 else '') for i in range(n))
def rings(cx,cy,rs,col=WH,ops=None,w=5,dash=None):
    ops=ops or [.18+.13*i for i in range(len(rs))][::-1]
    return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity="{o}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+f' filter="url(#{"gp" if col==PU else "gs"})"/>' for r,o in zip(rs,ops))
def ticks(cx,cy,r0,r1,col=WH,w=8): return SP(f'M{cx} {cy-r1} V{cy-r0} M{cx} {cy+r0} V{cy+r1} M{cx-r1} {cy} H{cx-r0} M{cx+r0} {cy} H{cx+r1}',col,w)
EXTRA2='''<linearGradient id="hgr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8B5CF6"/><stop offset=".55" stop-color="#C9B8FF"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>
<linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9F7BFF"/><stop offset="1" stop-color="#4B22B8"/></linearGradient>
<radialGradient id="aura" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#8B5CF6" stop-opacity=".85"/><stop offset=".6" stop-color="#8B5CF6" stop-opacity=".25"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/></radialGradient>'''
def svg2(body,bg='#000'): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">{defs(EXTRA2)}<rect width="{W}" height="{W}" fill="{bg}"/>{body}</svg>'
T21=lambda x=IX,y=IY,h=190,c2=WH,c1=PU: mono(x,y,h,gap=.3,c2=c2,c1=c1)
# ---------- 02 family: head + 21
A['19_head_left']=svg2(glow+headp(C+20,HY,HK,flip=True)+T21(C+10,IY))
A['20_head_purple_line']=svg2(glow+headp(HX,HY,HK,PU,12,f='gp')+T21(c1=WH))
A['21_head_aura']=svg2(f'<defs><clipPath id="hc"><path transform="{headT(HX,HY,HK)}" d="{HEAD} Z"/></clipPath></defs><g clip-path="url(#hc)"><circle cx="{IX}" cy="{IY}" r="300" fill="url(#aura)"/></g>'+headp(HX,HY,HK)+T21())
A['22_head_gradient']=svg2(glow+headp(HX,HY,HK,'url(#hgr)',13)+T21())
A['23_head_badge']=svg2(f'<circle cx="{C}" cy="{C}" r="455" fill="#100E17"/><circle cx="{C}" cy="{C}" r="455" fill="none" stroke="{PU}" stroke-width="8" filter="url(#gp)"/>'+headp(C-15,C+60,1.22)+T21(C-7,C-12,165))
A['24_head_target']=svg2(glow+headp(HX,HY,HK)+rings(IX,IY,[205,150],PU,[.45,.75],5)+ticks(IX,IY,215,250,PU,7)+T21(h=150))
A['35_head_scope']=svg2(rings(C,C,[470],WH,[.25],4)+ticks(C,C,420,500,WH,7)+headp(C-15,C+50,1.25)+T21(C-7,C-25,165))
# ---------- 04 family: head + stairs
sx,sy,sw,sh=C-260,C+175,108,80
A['25_stairs_bigger_hero']=svg2(glow+headp(HX,HY,HK)+SP(stairsD(sx,sy,sw,sh,4),WH,10)+SP(f'M{sx+3*sw} {sy-3*sh} h{sw}',PU,12)+hero(sx+3*sw+sw/2-6,sy-3*sh-4,.5))
bx,by,bw,bh=C-200,C+190,72,76
A['26_breaking_out']=svg2(glow+headp(C-30,C+150,1.0)+SP(stairsD(bx,by,bw,bh,6),WH,9)+SP(f'M{bx+5*bw} {by-5*bh} h{bw}',PU,11)+hero(bx+5*bw+bw/2,by-5*bh-4,.42))
A['27_filled_head_stairs']=svg2(headp(HX,HY,HK,PUL,8,'url(#hg)',True,'gp')+SP(stairsD(sx,sy,sw,sh,4),WH,10)+hero(sx+3*sw+sw/2-6,sy-3*sh-4,.5).replace(PU,WH))
h2,h1=125,235; base=C+175; x2=C-230; w2=gw(0,h2); x1=x2+w2+40; w1=gw(1,h1)
A['28_head_21_steps']=svg2(glow+headp(HX,HY,HK)+glyph(0,x2,base-h2,h2,WH,'gw')+glyph(1,x1,base-h1,h1,PU,'gp')+hero(x1+w1*.62,base-h1-2,.44))
A['29_head_stairs_target']=svg2(rings(C,C,[475,420],WH,[.18,.3],4)+ticks(C,C,430,505,WH,6)+headp(C-15,C+40,1.25)+SP(stairsD(C-225,C+165,92,70,4),WH,9)+SP(f'M{C-225+3*92} {C+165-3*70} h92',PU,11)+hero(C-225+3*92+46,C+165-3*70-4,.43))
# ---------- 09 family: target + 21
A['31_target_dart']=svg2(rings(C,C,[420,330,240],WH,[.18,.3,.45])+ticks(C,C,380,470)+T21(C-40,C+20,220)+SP(f'M{C+150} {C-115} L{C+360} {C-325}',PU,14)+SP(f'M{C+360} {C-325} l-10 -80 M{C+360} {C-325} l80 10 M{C+320} {C-285} l-10 -80 M{C+320} {C-285} l80 10',PU,10)+f'<circle cx="{C+150}" cy="{C-115}" r="14" fill="{PU}" filter="url(#gp)"/>')
r=400; circ=2*math.pi*r
A['32_target_progress']=svg2(rings(C,C,[r],WH,[.15],14)+f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{PU}" stroke-width="14" stroke-linecap="round" stroke-dasharray="{circ*.75:.0f} {circ}" transform="rotate(-90 {C} {C})" filter="url(#gp)"/>'+rings(C,C,[300,210],WH,[.25,.4])+T21(C,C,220))
A['33_target_dashed']=svg2(rings(C,C,[430,340,250],WH,[.3,.4,.55],5,'14 16')+SP(f'M{C} {C-500} V{C-280} M{C} {C+280} V{C+500} M{C-500} {C} H{C-280} M{C+280} {C} H{C+500}',WH,6)+T21(C,C,240))
A['34_target_purple']=svg2(rings(C,C,[420,330,240],PU,[.35,.55,.8],6)+ticks(C,C,380,470,PU,8)+T21(C,C,230,c1=WH))
A['36_scope_thin']=svg2(f'<circle cx="{C}" cy="{C}" r="430" fill="none" stroke="{WH}" stroke-width="5" filter="url(#gs)"/>'+SP(f'M{C-430} {C} H{C-170} M{C+170} {C} H{C+430} M{C} {C-430} V{C-150} M{C} {C+150} V{C+430}',WH,3)+''.join(SP(f'M{C+d} {C-12} V{C+12} M{C-d} {C-12} V{C+12} M{C-12} {C+d} H{C+12} M{C-12} {C-d} H{C+12}',WH,3) for d in (230,290,350))+T21(C,C,210))
A['37_target_mindset']=svg2(rings(C,C,[430,340],WH,[.2,.35])+ticks(C,C,385,470)+T21(C,C-30,230)+MIND(C+150,42))
os.makedirs('svg7',exist_ok=True)
for k,v in A.items(): open(f'svg7/{k}.svg','w').write(v)
print(len(A))
