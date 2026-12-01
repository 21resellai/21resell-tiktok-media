exec(open('gen.py').read().split("A={}")[0])
import math, os
A={}
BG='#0B0A11'
def rrpath(x,y,w,h,r):
    if not isinstance(r,(list,tuple)): r=[r]*4
    tl,tr,br,bl=r
    return (f'M{x+tl} {y} H{x+w-tr} Q{x+w} {y} {x+w} {y+tr} V{y+h-br} Q{x+w} {y+h} {x+w-br} {y+h} H{x+bl} Q{x} {y+h} {x} {y+h-bl} V{y+tl} Q{x} {y} {x+tl} {y} Z')
def arcrr(x,y,w,h,r):
    return f'M{x+r} {y} H{x+w-r} A{r} {r} 0 0 1 {x+w} {y+r} V{y+h-r} A{r} {r} 0 0 1 {x+w-r} {y+h} H{x+r} A{r} {r} 0 0 1 {x} {y+h-r} V{y+r} A{r} {r} 0 0 1 {x+r} {y} Z'
def squircle(cx,cy,R,n=5,N=240):
    pts=[]
    for i in range(N):
        a=2*math.pi*i/N; c,s=math.cos(a),math.sin(a)
        pts.append((cx+R*math.copysign(abs(c)**(2/n),c), cy+R*math.copysign(abs(s)**(2/n),s)))
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+' Z'
def tagpath(x,y,w,h,r=90,tip=170):
    x1=x+w; cy=y+h/2
    return f'M{x+r} {y} H{x1-tip-30} Q{x1-tip+10} {y} {x1-tip+40} {y+30} L{x1-20} {cy-28} Q{x1} {cy} {x1-20} {cy+28} L{x1-tip+40} {y+h-30} Q{x1-tip+10} {y+h} {x1-tip-30} {y+h} H{x+r} A{r} {r} 0 0 1 {x} {y+h-r} V{y+r} A{r} {r} 0 0 1 {x+r} {y} Z'
def ticket(x,y,w,h,r=110,nr=62):
    cy=y+h/2
    return (f'M{x+r} {y} H{x+w-r} A{r} {r} 0 0 1 {x+w} {y+r} V{cy-nr} A{nr} {nr} 0 0 0 {x+w} {cy+nr} V{y+h-r} A{r} {r} 0 0 1 {x+w-r} {y+h} '
            f'H{x+r} A{r} {r} 0 0 1 {x} {y+h-r} V{cy+nr} A{nr} {nr} 0 0 0 {x} {cy-nr} V{y+r} A{r} {r} 0 0 1 {x+r} {y} Z')
def bubble_p(x,y,w,h,r=150):
    return (f'M{x+r} {y} H{x+w-r} A{r} {r} 0 0 1 {x+w} {y+r} V{y+h-r} A{r} {r} 0 0 1 {x+w-r} {y+h} H{x+330} L{x+150} {y+h+130} L{x+190} {y+h} H{x+r} A{r} {r} 0 0 1 {x} {y+h-r} V{y+r} A{r} {r} 0 0 1 {x+r} {y} Z')
def scallop(cx,cy,R,n=5,bumps=36,amp=16,N=720):
    pts=[]
    for i in range(N):
        a=2*math.pi*i/N; c,s=math.cos(a),math.sin(a); rr=R+amp*math.cos(bumps*a)
        pts.append((cx+rr*math.copysign(abs(c)**(2/n),c), cy+rr*math.copysign(abs(s)**(2/n),s)))
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+' Z'
def scallop2(x,y,w,h,r,period=46,amp=12,N=2400):
    import math
    segs=[]; L1=w-2*r; L2=h-2*r; arc=math.pi*r/2; P=2*(L1+L2)+4*arc
    def pt(sd):
        sd%=P
        for (L,kind,data) in [(L1,'l',((x+r,y),(1,0),(0,-1))),(arc,'a',(x+w-r,y+r,-math.pi/2)),(L2,'l',((x+w,y+r),(0,1),(1,0))),(arc,'a',(x+w-r,y+h-r,0)),(L1,'l',((x+w-r,y+h),(-1,0),(0,1))),(arc,'a',(x+r,y+h-r,math.pi/2)),(L2,'l',((x,y+h-r),(0,-1),(-1,0))),(arc,'a',(x+r,y+r,math.pi))]:
            if sd<=L:
                if kind=='l': (px,py),(dx,dy),(nx,ny)=data; return px+dx*sd,py+dy*sd,nx,ny
                cx,cy,a0=data; a=a0+sd/r; return cx+r*math.cos(a),cy+r*math.sin(a),math.cos(a),math.sin(a)
            sd-=L
    n=round(P/period); per=P/n; pts=[]
    for i in range(N):
        sd=P*i/N; px,py,nx,ny=pt(sd); o=amp*math.cos(2*math.pi*sd/per); pts.append((px+nx*o,py+ny*o))
    return 'M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)+' Z'
def chamfer(x,y,w,h,r=110,cut=170):
    return f'M{x+r} {y} H{x+w-cut} L{x+w} {y+cut} V{y+h-r} A{r} {r} 0 0 1 {x+w-r} {y+h} H{x+r} A{r} {r} 0 0 1 {x} {y+h-r} V{y+r} A{r} {r} 0 0 1 {x+r} {y} Z'
EXTRA='''<radialGradient id="inglow" cx="50%" cy="50%" r="55%"><stop offset="0" stop-color="#2A1A55"/><stop offset=".7" stop-color="#0E0C16"/><stop offset="1" stop-color="#0B0A11"/></radialGradient>
<linearGradient id="bordg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#B49BFF"/><stop offset="1" stop-color="#8B5CF6"/></linearGradient>
<filter id="drop" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="1480"><feGaussianBlur in="SourceAlpha" stdDeviation="18"/><feOffset dy="10"/><feComponentTransfer><feFuncA type="linear" slope=".55"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="pdrop" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="1480"><feGaussianBlur in="SourceAlpha" stdDeviation="26" result="b"/><feFlood flood-color="#8B5CF6" flood-opacity=".75"/><feComposite in2="b" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''
def tsvg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">{defs(EXTRA)}{body}</svg>'
def shape(d,stroke=None,sw=6,filt=None,fill='url(#inglow)',extra=''):
    f=f' filter="url(#{filt})"' if filt else ''
    s=f'<path d="{d}" fill="{fill}" fill-rule="evenodd"{f}/>'
    if stroke: s+=f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' + (' filter="url(#gp)"' if stroke==PU else '') + '/>'
    return s+extra
T21=lambda cx=C,cy=C,h=470: mono(cx,cy,h,gap=.3,c1=PU)
M=80; SZ=W-2*M
A['A_squircle']=tsvg(shape(squircle(C,C,SZ/2),filt='drop')+T21())
A['B_squircle_purple_rim']=tsvg(shape(squircle(C,C,SZ/2-20),PU,8)+T21(h=450))
A['C_squircle_gradient_rim']=tsvg(shape(squircle(C,C,SZ/2-14),'url(#bordg)',10,'drop')+T21(h=450))
A['D_leaf_corners']=tsvg(shape(rrpath(M,M,SZ,SZ,[300,60,300,60]),'rgba(255,255,255,.25)',4,'drop')+T21())
A['E_one_sharp_corner']=tsvg(shape(rrpath(M,M,SZ,SZ,[220,220,24,220]),PU,7)+T21())
A['F_cut_corner']=tsvg(shape(chamfer(M,M,SZ,SZ,140,230),'rgba(255,255,255,.3)',4,'drop')+T21())
A['G_price_tag']=tsvg(shape(tagpath(M-10,M+110,SZ+20,SZ-220,110,200)+f' M{W-M-150} {C} m-26 0 a26 26 0 1 0 52 0 a26 26 0 1 0 -52 0 Z',PU,7)+T21(C-70,C,400))
A['H_ticket']=tsvg(shape(ticket(M,M+60,SZ,SZ-120,120,64),'rgba(255,255,255,.3)',4,'drop')+f'<path d="M{M+70} {C} H{W-M-70}" stroke="rgba(255,255,255,0)" />'+T21(h=440))
A['I_speech_bubble']=tsvg(shape(bubble_p(M,M,SZ,SZ-140,170),PU,7)+T21(C,C-70,430))
A['J_double_frame']=tsvg(shape(arcrr(M,M,SZ,SZ,200),filt='drop')+f'<path d="{arcrr(M+40,M+40,SZ-80,SZ-80,165)}" fill="none" stroke="{PU}" stroke-width="4" filter="url(#gp)"/>'+T21(h=440))
A['K_sticker_tilt']=tsvg(f'<g transform="rotate(-7 {C} {C})">'+shape(arcrr(M+40,M+40,SZ-80,SZ-80,190),WH,26,'drop')+T21(h=420)+'</g>')
A['L_hanger_hook']=tsvg(f'<path d="M{C-58} {M+40} A58 58 0 1 1 {C+16} {M+96} Q{C} {M+112} {C} {M+170}" stroke="{WH}" stroke-width="22" fill="none" stroke-linecap="round" filter="url(#gs)"/>'+shape(arcrr(M+20,M+170,SZ-40,SZ-190,180),PU,7)+T21(C,M+170+(SZ-190)/2,410))
A['M_scalloped_stamp']=tsvg(shape(scallop2(M+20,M+20,SZ-40,SZ-40,170,48,11),PU,6)+T21(h=440))
A['N_3d_button']=tsvg(f'<path d="{arcrr(M,M+60,SZ,SZ-80,200)}" fill="#5B2FD0"/>'+shape(arcrr(M,M,SZ,SZ-80,200),'rgba(255,255,255,.18)',3)+T21(C,M+(SZ-80)/2,450))
A['O_glow_outside']=tsvg(shape(squircle(C,C,SZ/2-40),filt='pdrop')+T21(h=440))
A['P_squircle_white']=tsvg(shape(squircle(C,C,SZ/2),fill='#F5F3FA',filt='drop')+mono(C,C,470,gap=.3,c2='#0A0A0F',c1=PU,filt='none').replace('fill="#F5F2FF"','fill="#0A0A0F"'))
os.makedirs('svg5',exist_ok=True)
for k,v in A.items(): open(f'svg5/{k}.svg','w').write(v)
print(len(A))
