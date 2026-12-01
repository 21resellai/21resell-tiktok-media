exec(open('gen2.py').read().split("# 16 stairs")[0])
A={}
def stairs(sx,sy,SW,SH,n=4,col=WH,w=12):
    d=''
    for i in range(n):
        d+=f'M{sx+i*SW} {sy-i*SH} h{SW} '
        if i<n-1: d+=f'M{sx+(i+1)*SW} {sy-i*SH} v{-SH} '
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#gs)"/>'
def hero(px,py,k,kt=None,tc=PU):
    kt=kt or .46*k
    inner=f'<circle cx="0" cy="-232" r="32" fill="{WH}"/><path d="M0 -190 L0 -85"/><path d="M0 -85 L-34 0"/><path d="M0 -85 L36 0"/><path d="M0 -168 L-96 -300"/><path d="M0 -168 L96 -300"/>'
    m=G(f'<g stroke="{WH}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"><g transform="translate({px},{py}) scale({k})">{inner}</g></g>')
    return m+tee(px,py-300*k-150*kt+12,kt,tc,11,'none','gp' if tc==PU else 'gs')
def scene(sx,sy,SW,SH,k):
    px=sx+3*SW+SW/2; py=sy-3*SH-6
    return stairs(sx,sy,SW,SH)+hero(px,py,k)
glow=f'<ellipse cx="{C}" cy="{C}" rx="380" ry="340" fill="url(#pglow)" opacity=".22"/>'
# A big 21 (white 2, purple 1) top-left, stairs bottom-right
A['18a_big21_left']=svg(glow+scene(C-300,C+330,150,95,.85)+mono(C-175,C-150,280,c1=PU))
# B same, all white 21
A['18b_big21_white']=svg(glow+scene(C-300,C+330,150,95,.85)+mono(C-175,C-150,280))
# C huge 21 across the top, stairs underneath
A['18c_21_top']=svg(glow+mono(C-140,C-215,290,c1=PU)+scene(C-320,C+360,150,78,.7))
# D mirrored: stairs climb to the left, 21 top-right
A['18d_mirrored']=svg(glow+f'<g transform="translate({W},0) scale(-1,1)">{scene(C-300,C+330,150,95,.85)}</g>'+mono(C+175,C-150,280,c1=PU))
# E giant 21 backdrop
A['18e_giant_backdrop']=svg(f'<g opacity=".36">{mono(C,C-10,620,c1=PU)}</g>'+scene(C-300,C+300,150,95,.85))
# F the 21 IS the stairs: small 2, tall 1, man on top of the 1
h2,h1=240,370; base=C+300
x2=C-290; w2=gw(0,h2); x1=x2+w2+70; w1=gw(1,h1)
F=glyph(0,x2,base-h2,h2,WH,'gw')+glyph(1,x1,base-h1,h1,PU,'gp')
px=x1+w1*0.62; A['18f_21_as_steps']=svg(glow+F+hero(px,base-h1-2,.72))
# G badge ring version of A
A['18g_badge']=svg(f'<circle cx="{C}" cy="{C}" r="440" fill="#121019"/><circle cx="{C}" cy="{C}" r="440" fill="none" stroke="{PU}" stroke-width="10" filter="url(#gp)"/>'+f'<g transform="translate({C},{C}) scale(.86) translate({-C},{-C})">'+scene(C-300,C+330,150,95,.85)+mono(C-175,C-150,280,c1=PU)+'</g>')
# H scene on top, big 21 at the bottom
A['18h_21_bottom']=svg(glow+scene(C-290,C+110,140,78,.66)+mono(C,C+270,240,c1=PU))
import os; os.makedirs('svg4',exist_ok=True)
for k_,v in A.items(): open(f'svg4/{k_}.svg','w').write(v)
print(len(A))
