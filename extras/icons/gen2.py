exec(open('gen.py').read().split("A={}")[0])
A={}
def G(inner,f='gs'): return f'<g filter="url(#{f})">{inner}</g>'
def T(x,y,k,inner): return f'<g transform="translate({x:.1f},{y:.1f}) scale({k:.4f})">{inner}</g>'
def strokeg(inner,col=WH,w=11): return f'<g stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none">{inner}</g>'
TEE='<path d="M-50 -150 Q0 -108 50 -150 L150 -118 L222 -40 L168 6 L118 -36 L118 150 L-118 150 L-118 -36 L-168 6 L-222 -40 L-150 -118 Z"/>'
def tee(x,y,k,col=WH,w=11,fill='none',f='gs',inner=''):
    return G(T(x,y,k,f'<g stroke="{col}" stroke-width="{w/k:.1f}" stroke-linecap="round" stroke-linejoin="round" fill="{fill}">{TEE}</g>{inner}'),f)
def hanger(x,y,k,col=WH,w=10,f='gs'):
    p='<path d="M-20 -128 A24 24 0 1 1 6 -104 Q0 -96 0 -84"/><path d="M0 -84 L-176 8 Q-190 20 -170 22 L170 22 Q190 20 176 8 Z"/>'
    return G(T(x,y,k,f'<g stroke="{col}" stroke-width="{w/k:.1f}" stroke-linecap="round" stroke-linejoin="round" fill="none">{p}</g>'),f)
def tag(x,y,k,col=PU,w=11,f='gp',rot=0,inner=''):
    p='<path d="M-130 -88 L70 -88 L158 0 L70 88 L-130 88 Q-150 88 -150 68 L-150 -68 Q-150 -88 -130 -88 Z"/><circle cx="92" cy="0" r="16"/>'
    tr=f'translate({x},{y}) rotate({rot}) scale({k})'
    return G(f'<g transform="{tr}"><g stroke="{col}" stroke-width="{w/k:.1f}" stroke-linejoin="round" fill="none">{p}</g></g>',f)+f'<g transform="{tr}">{inner}</g>'
def box(x,y,w,h,col=WH,sw=10,f='gs'):
    p=f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="8"/><path d="M{x-w/2} {y-h+h*.28} H{x+w/2}"/><path d="M{x-w*.12} {y-h} V{y-h+h*.28} M{x+w*.12} {y-h} V{y-h+h*.28}"/>'
    return G(strokeg(p,col,sw),f)
def folded(x,y,w,h,col=WH,sw=8,f='gs'):
    p=f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="{h*.35}"/><path d="M{x-w*.18} {y-h} Q{x} {y-h+h*.55} {x+w*.18} {y-h}"/>'
    return G(strokeg(p,col,sw),f)
def man(px,py,k=1,arms='up',col=WH):
    a={'up':'<path d="M0 -168 L-62 -222"/><path d="M0 -168 L64 -226"/>','hold':'<path d="M0 -168 L-52 -292"/><path d="M0 -168 L52 -292"/>'}[arms]
    inner=f'<circle cx="0" cy="-232" r="32" fill="{col}"/><path d="M0 -190 L0 -85"/><path d="M0 -85 L-34 0"/><path d="M0 -85 L36 0"/>{a}'
    return G(f'<g stroke="{col}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"><g transform="translate({px},{py}) scale({k})">{inner}</g></g>')
def logo_on(x,y,h,bar=PU,col=WH): return mono(x,y,h,c2=col,c1=col,bar=bar,filt='gs',barFilt='gp')
TXT=lambda x,y,s,t,col=WH,wt=700,ls=0,f='gs': f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="{wt}" font-size="{s}" letter-spacing="{ls}" fill="{col}" filter="url(#{f})">{t}</text>'

# 16 stairs of boxes, man on top
b=''; base=C+300; bw=150
for i in range(3):
    for j in range(i+1): b+=box(C-300+i*bw+bw/2, base-j*110, bw-16, 100, PU if (i==2 and j==2) else WH, 9, 'gp' if (i==2 and j==2) else 'gs')
A['16_stairs_boxes']=svg(b+man(C-300+2*bw+bw/2, base-330, .95)+mono(C-200,C-170,130))
# 17 stairs of folded clothes stacks
s=''; base=C+300; sw_=170
for i in range(4):
    for j in range(i+1):
        last=(i==3 and j==i); s+=folded(C-340+i*sw_+sw_/2, base-j*56, sw_-26, 48, PU if last else WH, 8, 'gp' if last else 'gs')
A['17_stairs_clothes']=svg(s+man(C-340+3*sw_+sw_/2, base-4*56+2, .8)+mono(C-200,C-200,140))
# 18 man on top of stairs holding a purple tee like a trophy
st=''; sx=C-330; sy=C+320; SW=165; SH=110
for i in range(4):
    st+=f'<path d="M{sx+i*SW} {sy-i*SH} h{SW}" stroke="{WH}" stroke-width="12" stroke-linecap="round" fill="none" filter="url(#gs)"/>'
    if i<3: st+=f'<path d="M{sx+(i+1)*SW} {sy-i*SH} v{-SH}" stroke="{WH}" stroke-width="12" stroke-linecap="round" fill="none" filter="url(#gs)"/>'
px,py=sx+3*SW+82, sy-3*SH-6
A['18_stairs_tee_trophy']=svg(st+man(px,py,.9,'hold')+tee(px,py-335,.36,PU,11,'none','gp')+mono(C-170,C-170,150))
# 19 growth bars made of tee icons getting bigger
t=''; ks=[.26,.36,.47,.6]; ws=[444*k for k in ks]; tot=sum(ws)+3*22; xs=[]; xx=C-tot/2
for w_ in ws: xs.append(xx+w_/2); xx+=w_+22
for i,(k,x) in enumerate(zip(ks,xs)): t+=tee(x,C+230-150*k,k,PU if i==3 else WH,10,'none','gp' if i==3 else 'gs')
t+=f'<path d="M{C-330} {C+300} H{C+360}" stroke="{WH}" stroke-opacity=".35" stroke-width="6" stroke-linecap="round"/>'
A['19_tee_growth']=svg(t+mono(C-180,C-200,140))
# 20 price tag x10
A['20_tag_x10']=svg(tag(C,C,1.9,PU,13,'gp',-12,TXT(-48,44,118,'×10',WH,700,0,'none'))+mono(C,C-330,100))
# 21 price tag with 21 inside
A['21_tag_21']=svg(tag(C+20,C,2.1,PU,13,'gp',0)+mono(C-20,C,170,filt='gs'))
# 22 hanger + tee with 21| on chest
A['22_hanger_tee']=svg(hanger(C,C-200,1.15)+tee(C,C+110,1.25,WH,11,'none','gs')+logo_on(C,C+140,95))
# 23 tee with logo + growth arrow
ar=f'<path d="M{C+200} {C-170} L{C+340} {C-310}" stroke="{PU}" stroke-width="18" stroke-linecap="round" filter="url(#gp)"/><path d="M{C+240} {C-315} L{C+345} {C-315} L{C+345} {C-210}" stroke="{PU}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#gp)"/>'
A['23_tee_arrow']=svg(tee(C-40,C+40,1.45)+logo_on(C-40,C+70,110)+ar)
# 24 shopping bag with logo
bag=G(strokeg(f'<path d="M{C-230} {C-130} L{C+230} {C-130} L{C+260} {C+300} L{C-260} {C+300} Z"/><path d="M{C-110} {C-130} V{C-200} A110 110 0 0 1 {C+110} {C-200} V{C-130}"/>',WH,12))
A['24_shopping_bag']=svg(bag+logo_on(C,C+90,150))
# 25 wordmark + hanger + SCALES
A['25_wordmark_hanger']=svg(f'<circle cx="{C}" cy="{C}" r="380" fill="url(#pglow)" opacity=".3"/>'+hanger(C,C-120,.8,PU,10,'gp')+wordmark(C,C+20,108)+TXT(C+14,C+150,42,'SCALES',PUL,500,26))
# 26 wordmark + tee + SCALES
A['26_wordmark_tee']=svg(f'<circle cx="{C}" cy="{C}" r="380" fill="url(#pglow)" opacity=".3"/>'+tee(C,C-170,.62,PU,10,'none','gp')+wordmark(C,C+40,108)+TXT(C+14,C+170,42,'SCALES',PUL,500,26))
# 27 man on top of boxes + wordmark-ish 21| + tag
b=''; base=C+310
for i in range(3):
    for j in range(i+1): b+=box(C-280+i*150+75, base-j*105, 134, 96, WH, 9)
b+=tag(C+300,C-60,.95,PU,12,'gp',-15,TXT(-30,30,86,'zł',WH,700,0,'none'))
A['27_boxes_tag']=svg(b+man(C-280+2*150+75, base-315, .9)+mono(C-230,C-190,130))
import os; os.makedirs('svg2',exist_ok=True)
for k,v in A.items(): open(f'svg2/{k}.svg','w').write(v)
print(len(A))
