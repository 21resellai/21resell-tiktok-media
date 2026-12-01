exec(open('gen7.py').read().split("# ---------- 02 family")[0])
import os
A={}
BK='#000'; DEEP='url(#deep)'; LAV='#F3EEFF'; INK='#0A0A0F'
def PP(d,col=WH,w=26,f='gs',fill='none',cap='round'):
    fa=f' filter="url(#{f})"' if f else ''
    return f'<g{fa}><path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round" fill="{fill}"/></g>'
def TX(x,y,s,t,col=WH,wt=700,ls=0,f='gs',anchor='middle'):
    fa=f' filter="url(#{f})"' if f else ''
    return f'<text x="{x}" y="{y}" font-family="Poppins" font-weight="{wt}" font-size="{s}" letter-spacing="{ls}" fill="{col}" text-anchor="{anchor}"{fa}>{t}</text>'
def play(cx,cy,r,col,fill=True,w=26,f='gs'):
    # rounded triangle pointing right, visually centred
    x0=cx-r*.42; d=f'M{x0} {cy-r*.62} Q{x0} {cy-r*.78} {x0+r*.14} {cy-r*.70} L{cx+r*.62} {cy-r*.10} Q{cx+r*.76} {cy} {cx+r*.62} {cy+r*.10} L{x0+r*.14} {cy+r*.70} Q{x0} {cy+r*.78} {x0} {cy+r*.62} Z'
    return PP(d,col,w,f,col if fill else 'none')
ring=lambda r,col=WH,w=14,f='gs',op=1: f'<g filter="url(#{f})" opacity="{op}"><circle cx="{C}" cy="{C}" r="{r}" stroke="{col}" stroke-width="{w}" fill="none"/></g>'
GL=glow
# 01-02 play
A['01_play_fiolet_tlo']=svg2(play(C+18,C,330,WH),bg=DEEP)
A['02_play_neon']=svg2(GL+play(C+18,C,320,PU,False,30,'gp'))
A['03_play_w_kole']=svg2(GL+ring(400,PU,16,'gp')+play(C+22,C,250,WH))
# START typography
A['04_START_fiolet']=svg2(TX(C,C+70,205,'START',WH,700,4),bg=DEEP)
A['05_START_neon']=svg2(GL+TX(C,C+70,205,'START',PUL,700,4,'gp'))
A['06_START_21']=svg2(GL+mono(C,C-150,150,gap=.3,c2=WH,c1=PU)+TX(C,C+190,150,'START',WH,700,6))
A['07_START_strzalka']=svg2(GL+TX(C-40,C+60,170,'START',WH,700,2)+PP(f'M{C+250} {C-80} l90 80 l-90 80',PU,30,'gp')+PP(f'M{C-330} {C+130} H{C+250}',PU,14,'gp'))
# arrow / start line
A['08_strzalka_kolo']=svg2(GL+ring(400,WH,12)+PP(f'M{C-200} {C} H{C+190} M{C+60} {C-130} L{C+200} {C} L{C+60} {C+130}',PU,40,'gp'))
A['09_linia_startu']=svg2(GL+PP(f'M{C-160} {C-330} V{C+330}',WH,16,'gs')+''.join(PP(f'M{C-160+i*60} {C-330+j*60} h30',PU if (i+j)%2 else WH,30,None,cap='butt') for i in range(0) for j in range(0))+PP(f'M{C-80} {C} H{C+240} M{C+130} {C-110} L{C+250} {C} L{C+130} {C+110}',PU,36,'gp')+TX(C-200,C+20,0,'' ))
# flag
flag=lambda col,poleCol: PP(f'M{C-190} {C+330} V{C-330}',poleCol,30)+PP(f'M{C-190} {C-320} C{C-60} {C-390} {C+30} {C-250} {C+230} {C-310} V{C-20} C{C+30} {C+40} {C-60} {C-100} {C-190} {C-30} Z',col,26,'gs',col)
A['10_flaga_fiolet_tlo']=svg2(flag(WH,WH),bg=DEEP)
A['11_flaga_neon']=svg2(GL+flag(PU,WH))
# rocket
rk=lambda col: PP(f'M{C} {C-340} C{C+150} {C-200} {C+150} {C+60} {C+110} {C+190} H{C-110} C{C-150} {C+60} {C-150} {C-200} {C} {C-340} Z',col,26)+f'<g filter="url(#gp)"><circle cx="{C}" cy="{C-90}" r="62" stroke="{PU}" stroke-width="24" fill="none"/></g>'+PP(f'M{C-118} {C+60} L{C-230} {C+180} L{C-110} {C+190} M{C+118} {C+60} L{C+230} {C+180} L{C+110} {C+190}',col,26)+PP(f'M{C-50} {C+250} V{C+320} M{C} {C+250} V{C+360} M{C+50} {C+250} V{C+320}',PU,26,'gp')
A['12_rakieta']=svg2(GL+rk(WH))
A['13_rakieta_fiolet_tlo']=svg2(rk(WH).replace(PU,WH),bg=DEEP)
# power
pw=lambda col,c2: PP(f'M{C-170} {C-190} A250 250 0 1 0 {C+170} {C-190}',col,40,'gp')+PP(f'M{C} {C-330} V{C-40}',c2,40,'gp')
A['14_power']=svg2(GL+pw(PU,WH))
# stairs + stickman at the bottom (first step)
sx,sy,sw,sh=C-300,C+300,150,130
stairs=PP(''.join(f'M{sx+i*sw} {sy-i*sh} h{sw} v{-sh}' for i in range(4)),PU,24,'gp')
man=hero(sx+75,sy-4,.62)
A['15_schodki_krok_1']=svg2(GL+stairs+man+TX(C+190,C+130,0,''))
# big 1
A['16_krok_1']=svg2(GL+TX(C,C+190,560,'1',PU,700,0,'gp')+TX(C,C+330,64,'START',WH,700,18))
A['17_STEP_1']=svg2(TX(C,C-10,130,'STEP',WH,700,10)+TX(C,C+190,230,'01',WH,700,8),bg=DEEP)
# light versions
A['18_play_jasna']=svg2(play(C+18,C,320,PU,True,26,None),bg=LAV)
A['19_START_jasna']=svg2(TX(C,C+70,205,'START',PU,700,4,None),bg=LAV)
# GO
A['20_GO']=svg2(GL+TX(C,C+150,420,'GO',WH,700,10)+PP(f'M{C-260} {C+230} H{C+260}',PU,26,'gp'))
os.makedirs('svg9',exist_ok=True)
for k,v in A.items(): open(f'svg9/{k}.svg','w').write(v)
print(len(A))
