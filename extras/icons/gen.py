import json, math
G=json.load(open('glyphs.json')); gl=G['glyphs']; sp=G['spans']
TOP,BOT=129,308; CAP=BOT-TOP
W=1080; C=540
WH='#F5F2FF'; PU='#8B5CF6'; PUL='#B49BFF'
def defs(extra=''):
    return f'''<defs>
<filter id="gw" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="1480"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="gs" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="1480"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="gp" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="1480"><feGaussianBlur stdDeviation="22" result="b"/><feGaussianBlur in="SourceGraphic" stdDeviation="6" result="c"/><feMerge><feMergeNode in="b"/><feMergeNode in="c"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="vig" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="#1A1030"/><stop offset="1" stop-color="#000"/></radialGradient>
<radialGradient id="pglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#8B5CF6" stop-opacity=".55"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/></radialGradient>
<linearGradient id="deep" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C4DFF"/><stop offset=".55" stop-color="#3B1D8F"/><stop offset="1" stop-color="#0B0618"/></linearGradient>
{extra}</defs>'''
def glyph(i,x,y,h,fill,filt='gw'):
    # place glyph i with its left edge at x, top at y, cap height h
    k=h/CAP
    return f'<g filter="url(#{filt})"><path fill-rule="evenodd" fill="{fill}" transform="translate({x:.1f},{y:.1f}) scale({k:.4f}) translate({-sp[i][0]},{-TOP})" d="{gl[i]}"/></g>'
def gw(i,h): return (sp[i][1]-sp[i][0])*h/CAP
def mono(cx,cy,h,gap=.28,c2=WH,c1=WH,bar=None,barGap=.42,filt='gw',barFilt='gp'):
    w2,w1=gw(0,h),gw(1,h); parts=[(0,c2,w2),(1,c1,w1)]
    widths=w2+gap*h+w1; wb=gw(7,h)
    if bar: widths+=barGap*h+wb
    x=cx-widths/2; y=cy-h/2; out=''
    out+=glyph(0,x,y,h,c2,filt); x+=w2+gap*h
    out+=glyph(1,x,y,h,c1,filt if c1==WH or c1=='#0A0A0F' else barFilt); x+=w1
    if bar: x+=barGap*h; out+=glyph(7,x,y,h,bar,barFilt)
    return out
def wordmark(cx,cy,h,col=WH,last=PU):
    total=(sp[7][1]-sp[0][0])*h/CAP; x0=cx-total/2; y=cy-h/2; out=''
    for i in range(8):
        x=x0+(sp[i][0]-sp[0][0])*h/CAP
        out+=glyph(i,x,y,h,last if i==7 else col,'gp' if i==7 else 'gs')
    return out
def svg(body,bg='#000',extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">{defs(extra)}<rect width="{W}" height="{W}" fill="{bg}"/>{body}</svg>'
A={}
# 01 classic 21| — logo DNA
A['01_monogram_bar']=svg(mono(C,C,330,bar=PU))
# 02 with vignette + ring
A['02_monogram_ring']=svg(f'<circle cx="{C}" cy="{C}" r="420" fill="url(#pglow)" opacity=".5"/><circle cx="{C}" cy="{C}" r="430" fill="none" stroke="{WH}" stroke-opacity=".22" stroke-width="3"/>'+mono(C,C,300,bar=PU),bg='url(#vig)')
# 03 purple 1
A['03_purple_one']=svg(f'<ellipse cx="{C}" cy="{C}" rx="360" ry="330" fill="url(#pglow)" opacity=".35"/>'+mono(C,C,400,gap=.3,c1=PU))
# 04 underline
A['04_underline']=svg(mono(C,C-30,360)+f'<rect x="{C-250}" y="{C+190}" width="500" height="14" rx="7" fill="{PU}" filter="url(#gp)"/>')
# 05 scales bars
bars=''; hs=[150,250,370,520]; bw=34; gapb=78; x0=C-((len(hs)-1)*gapb)/2
for i,h in enumerate(hs):
    col=PU if i==len(hs)-1 else WH; f='gp' if i==len(hs)-1 else 'gs'
    bars+=f'<rect x="{x0+110+i*gapb-bw/2:.0f}" y="{C+260-h}" width="{bw}" height="{h}" rx="5" fill="{col}" filter="url(#{f})"/>'
A['05_scale_bars']=svg(bars+mono(C-175,C+180,130))
# 06 stickman steps
st=''; sx=C-330; sy=C+300; SW=165; SH=125
for i in range(4):
    st+=f'<path d="M{sx+i*SW} {sy-i*SH} h{SW}" stroke="{PU if i==3 else WH}" stroke-width="12" stroke-linecap="round" fill="none" filter="url(#{"gp" if i==3 else "gs"})"/>'
    if i<3: st+=f'<path d="M{sx+(i+1)*SW} {sy-i*SH} v{-SH}" stroke="{WH}" stroke-width="12" stroke-linecap="round" fill="none" filter="url(#gs)"/>'
px,py=sx+3*SW+82, sy-3*SH-6; k=1.0
man=f'''<g stroke="{WH}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#gs)"><g transform="translate({px},{py}) scale({k})">
<circle cx="0" cy="-232" r="32" fill="{WH}"/><path d="M0 -190 L0 -85"/><path d="M0 -85 L-34 0"/><path d="M0 -85 L36 0"/><path d="M0 -168 L-62 -222"/><path d="M0 -168 L64 -226"/></g></g>'''
A['06_stickman_steps']=svg(st+man+mono(C-190,C-150,150))
# 07 wordmark + SCALES
A['07_wordmark_scales']=svg(f'<circle cx="{C}" cy="{C}" r="380" fill="url(#pglow)" opacity=".35"/>'+wordmark(C,C-30,118)+f'<text x="{C}" y="{C+120}" text-anchor="middle" font-family="Poppins" font-weight="500" font-size="44" letter-spacing="26" fill="{PUL}" filter="url(#gs)">SCALES</text>')
# 08 inverted
A['08_inverted_white']=svg(mono(C,C,330,bar=PU,filt='none'),bg='#F5F3FA').replace('fill="#F5F2FF"','fill="#0A0A0F"')
# 09 purple gradient
A['09_purple_gradient']=svg(mono(C,C,360,bar=WH),bg='url(#deep)')
# 10 progress ring
r=400; circ=2*math.pi*r
A['10_progress_ring']=svg(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{WH}" stroke-opacity=".15" stroke-width="14"/><circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{PU}" stroke-width="14" stroke-linecap="round" stroke-dasharray="{circ*.78:.0f} {circ}" transform="rotate(-90 {C} {C})" filter="url(#gp)"/>'+mono(C,C,320))
# 11 hourglass
hx,hy=C+190,C
hg=f'''<g stroke="{WH}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#gs)"><path d="M{hx-95} {hy-230} h190 M{hx-95} {hy+230} h190"/><path d="M{hx-75} {hy-230} C{hx-75} {hy-90} {hx-12} {hy-40} {hx-12} {hy} C{hx-12} {hy+40} {hx-75} {hy+90} {hx-75} {hy+230}"/><path d="M{hx+75} {hy-230} C{hx+75} {hy-90} {hx+12} {hy-40} {hx+12} {hy} C{hx+12} {hy+40} {hx+75} {hy+90} {hx+75} {hy+230}"/></g>
<path d="M{hx-52} {hy-150} Q{hx} {hy-120} {hx+52} {hy-150} C{hx+40} {hy-90} {hx+8} {hy-50} {hx} {hy-20} C{hx-8} {hy-50} {hx-40} {hy-90} {hx-52} {hy-150}Z" fill="{PU}" opacity=".85" filter="url(#gp)"/>
<path d="M{hx} {hy-10} V{hy+150}" stroke="{PU}" stroke-width="4" filter="url(#gp)"/><path d="M{hx-62} {hy+222} Q{hx} {hy+120} {hx+62} {hy+222}Z" fill="{PU}" filter="url(#gp)"/>'''
A['11_hourglass']=svg(hg+mono(C-150,C,250))
# 12 arrow
ar=f'<path d="M{C+130} {C+150} L{C+330} {C-150}" stroke="{PU}" stroke-width="20" stroke-linecap="round" filter="url(#gp)"/><path d="M{C+215} {C-150} L{C+335} {C-158} L{C+345} {C-35}" stroke="{PU}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#gp)"/>'
A['12_arrow_up']=svg(mono(C-120,C+20,320)+ar)
# 13 21 + SCALES
A['13_21_scales']=svg(f'<circle cx="{C}" cy="{C}" r="380" fill="url(#pglow)" opacity=".3"/>'+mono(C,C-50,330,bar=PU)+f'<text x="{C+12}" y="{C+215}" text-anchor="middle" font-family="Poppins" font-weight="500" font-size="54" letter-spacing="30" fill="{PUL}" filter="url(#gs)">SCALES</text>')
# 14 full neon purple
A['14_neon_purple']=svg(mono(C,C,380,c2=PUL,c1=PUL,filt='gp',barFilt='gp'))
# 15 badge
A['15_badge']=svg(f'<circle cx="{C}" cy="{C}" r="440" fill="#121019"/><circle cx="{C}" cy="{C}" r="440" fill="none" stroke="{PU}" stroke-width="10" filter="url(#gp)"/><circle cx="{C}" cy="{C}" r="405" fill="none" stroke="{WH}" stroke-opacity=".12" stroke-width="2"/>'+mono(C,C,300,bar=PU))
import os; os.makedirs('svg',exist_ok=True)
for k,v in A.items(): open(f'svg/{k}.svg','w').write(v)
print(len(A))
