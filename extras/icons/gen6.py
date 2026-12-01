exec(open('gen4.py').read().split("glow=f'<ellipse")[0])
import os, math
A={}
glow=f'<ellipse cx="{C}" cy="{C}" rx="380" ry="350" fill="url(#pglow)" opacity=".28"/>'
MIND=lambda y,s=46,col=PUL,ls=28: TXT(C+ls/2,y,s,'MINDSET',col,500,ls)
HEAD=('M-170 300 C-200 150 -262 -60 -200 -180 C-140 -292 60 -322 150 -222 C200 -162 215 -92 205 -40 L250 30 Q258 46 230 56 L222 80 Q233 92 220 104 Q226 140 195 160 C170 176 130 170 110 176 L110 300')
def head(x,y,k,col=WH,w=12,fill='none',closed=False,f='gs'):
    d=HEAD+(' Z' if closed else '')
    return f'<g filter="url(#{f})"><path transform="translate({x},{y}) scale({k})" d="{d}" stroke="{col}" stroke-width="{w/k:.1f}" stroke-linejoin="round" stroke-linecap="round" fill="{fill}"/></g>'
def SP(d,col=WH,w=12,f=None,fill='none'):
    f=f or ('gp' if col==PU else 'gs')
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="{fill}" filter="url(#{f})"/>'
# 01 21 + MINDSET
A['01_21_mindset']=svg(glow+mono(C,C-50,360,gap=.3,c1=PU)+MIND(C+240,54))
# 02 head line with 21 inside
A['02_head_21']=svg(glow+head(C-20,C+30,1.45,WH,12)+mono(C-10,C-55,190,gap=.3,c1=PU))
# 03 filled purple head, white 21
A['03_head_filled']=svg(f'<defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9F7BFF"/><stop offset="1" stop-color="#4B22B8"/></linearGradient></defs>'+head(C-20,C+30,1.45,PUL,8,'url(#hg)',True,'gp')+mono(C-10,C-55,200,gap=.3))
# 04 head with stairs + hero inside (mind = climb)
st=''; sx=C-250; sy=C+170; SWd=105; SHd=78
for i in range(4):
    st+=f'M{sx+i*SWd} {sy-i*SHd} h{SWd} '+(f'v{-SHd} ' if i<3 else '')
A['04_head_stairs']=svg(glow+head(C-20,C+30,1.45,WH,12)+SP(st,WH,9)+hero(sx+3*SWd+SWd/2-8,sy-3*SHd-4,.46))
# 05 chess king with 21
KING=('M-170 300 H170 M-160 300 Q-170 300 -170 288 V268 Q-170 256 -158 256 H158 Q170 256 170 268 V288 Q170 300 160 300 '
 'M-135 256 V228 Q-135 216 -123 216 H123 Q135 216 135 228 V256 M-110 216 C-90 120 -70 20 -95 -40 L95 -40 C70 20 90 120 110 216 '
 'M-120 -40 V-68 Q-120 -80 -108 -80 H108 Q120 -80 120 -68 V-40 M-95 -80 C-110 -150 -50 -190 0 -190 C50 -190 110 -150 95 -80')
CROSS='M0 -190 V-290 M-45 -248 H45'
def king(x,y,k): return f'<g filter="url(#gs)"><path transform="translate({x},{y}) scale({k})" d="{KING}" stroke="{WH}" stroke-width="{12/k:.1f}" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g><g filter="url(#gp)"><path transform="translate({x},{y}) scale({k})" d="{CROSS}" stroke="{PU}" stroke-width="{16/k:.1f}" stroke-linecap="round" fill="none"/></g>'
A['05_chess_king']=svg(glow+king(C,C+20,1.25)+mono(C,C+105,105,gap=.3,c1=PU))
# 06 king left + 21 right
A['06_king_and_21']=svg(glow+king(C-230,C+40,1.0)+mono(C+190,C+40,300,gap=.3,c1=PU))
# 07 mountain summit flag
mt=f'M{C-380} {C+250} L{C-170} {C-20} L{C-80} {C+70} L{C+60} {C-190} L{C+380} {C+250}'
fl=f'M{C+60} {C-190} V{C-330} M{C+60} {C-330} L{C+170} {C-295} L{C+60} {C-260}'
A['07_summit_flag']=svg(glow+SP(mt,WH,12)+SP(f'M{C+60} {C-190} V{C-330}',WH,10)+SP(f'M{C+64} {C-330} L{C+170} {C-295} L{C+64} {C-260} Z',PU,8,fill=PU)+mono(C,C+370,120,gap=.3,c1=PU))
# 08 crown over 21
cr=f'M{C-210} {C-120} L{C-210} {C-300} L{C-105} {C-200} L{C} {C-340} L{C+105} {C-200} L{C+210} {C-300} L{C+210} {C-120} Z'
dots=''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{PU}" filter="url(#gp)"/>' for x,y in [(C-210,C-318),(C,C-360),(C+210,C-318)])
A['08_crown']=svg(glow+SP(cr,PU,12)+dots+mono(C,C+110,320,gap=.3))
# 09 focus target
rings=''.join(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{WH}" stroke-opacity="{o}" stroke-width="5" filter="url(#gs)"/>' for r,o in [(420,.18),(330,.3),(240,.45)])
cross_=SP(f'M{C} {C-470} V{C-380} M{C} {C+380} V{C+470} M{C-470} {C} H{C-380} M{C+380} {C} H{C+470}',WH,8)
A['09_focus_target']=svg(rings+cross_+mono(C,C,230,gap=.3,c1=PU))
# 10 hourglass + 21
hx,hy=C+215,C
hg=f'''<g stroke="{WH}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#gs)"><path d="M{hx-100} {hy-245} h200 M{hx-100} {hy+245} h200"/><path d="M{hx-80} {hy-245} C{hx-80} {hy-95} {hx-12} {hy-42} {hx-12} {hy} C{hx-12} {hy+42} {hx-80} {hy+95} {hx-80} {hy+245}"/><path d="M{hx+80} {hy-245} C{hx+80} {hy-95} {hx+12} {hy-42} {hx+12} {hy} C{hx+12} {hy+42} {hx+80} {hy+95} {hx+80} {hy+245}"/></g>
<path d="M{hx-56} {hy-160} Q{hx} {hy-128} {hx+56} {hy-160} C{hx+42} {hy-95} {hx+8} {hy-52} {hx} {hy-22} C{hx-8} {hy-52} {hx-42} {hy-95} {hx-56} {hy-160}Z" fill="{PU}" filter="url(#gp)"/><path d="M{hx} {hy-10} V{hy+160}" stroke="{PU}" stroke-width="5" filter="url(#gp)"/><path d="M{hx-66} {hy+236} Q{hx} {hy+128} {hx+66} {hy+236}Z" fill="{PU}" filter="url(#gp)"/>'''
A['10_hourglass']=svg(glow+hg+mono(C-160,C,250,gap=.3,c1=PU))
# 11 the 1 becomes an arrow up
h1=380; x2=C-250; w2=gw(0,h1); x1=x2+w2+.3*h1; w1=gw(1,h1); ytop=C-h1/2+60
arr=SP(f'M{x1+w1*.62-70} {ytop-40} L{x1+w1*.62} {ytop-120} L{x1+w1*.62+70} {ytop-40}',PU,26)+SP(f'M{x1+w1*.62} {ytop-110} V{ytop+20}',PU,26)
A['11_one_arrow_up']=svg(glow+glyph(0,x2,ytop,h1,WH,'gw')+glyph(1,x1,ytop,h1,PU,'gp')+arr)
# 12 light bulb with 21
bulb=f'M{C-130} {C+130} C{C-130} {C+60} {C-230} {C-10} {C-230} {C-130} A230 230 0 1 1 {C+230} {C-130} C{C+230} {C-10} {C+130} {C+60} {C+130} {C+130} Z'
base=f'M{C-120} {C+175} H{C+120} M{C-105} {C+225} H{C+105} M{C-70} {C+275} H{C+70}'
rays=''.join(SP(f'M{C+math.cos(a)*300:.0f} {C-130+math.sin(a)*300:.0f} L{C+math.cos(a)*360:.0f} {C-130+math.sin(a)*360:.0f}',PU,10) for a in [math.radians(d) for d in (-150,-120,-90,-60,-30)])
A['12_lightbulb']=svg(glow+SP(bulb,WH,12)+SP(base,WH,12)+rays+mono(C,C-110,190,gap=.3,c1=PU))
# 13 meditating stickman with aura
mx,my=C,C+160
med=f'''<g stroke="{WH}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#gs)"><path d="M{mx} {my-250} V{my-60}"/><path d="M{mx} {my-200} L{mx-110} {my-90} L{mx-150} {my+10}"/><path d="M{mx} {my-200} L{mx+110} {my-90} L{mx+150} {my+10}"/><path d="M{mx} {my-60} Q{mx-120} {my-30} {mx-200} {my+40} Q{mx-40} {my+70} {mx+90} {my+30}"/><path d="M{mx} {my-60} Q{mx+120} {my-30} {mx+200} {my+40} Q{mx+40} {my+70} {mx-90} {my+30}"/></g><circle cx="{mx}" cy="{my-310}" r="46" fill="{WH}" filter="url(#gs)"/>'''
aura=f'<circle cx="{mx}" cy="{my-310}" r="95" fill="none" stroke="{PU}" stroke-width="8" filter="url(#gp)"/><circle cx="{mx}" cy="{my-310}" r="140" fill="none" stroke="{PU}" stroke-opacity=".45" stroke-width="5" filter="url(#gp)"/>'
A['13_meditation']=svg(glow+aura+med+mono(C,C+330,110,gap=.3,c1=PU))
# 14 quote marks
A['14_quotes']=svg(glow+TXT(C-330,C+130,420,'„',PU,700,0,'gp')+TXT(C+330,C-20,420,'”',PU,700,0,'gp')+mono(C,C,300,gap=.3))
# 15 21 as steps + hero + MINDSET
h2,h1=230,350; base_=C+200; x2=C-270; w2=gw(0,h2); x1=x2+w2+70; w1=gw(1,h1)
A['15_steps_mindset']=svg(glow+glyph(0,x2,base_-h2,h2,WH,'gw')+glyph(1,x1,base_-h1,h1,PU,'gp')+hero(x1+w1*.62,base_-h1-2,.62)+MIND(C+330,50))
# 16 badge with curved text
ring=f'<circle cx="{C}" cy="{C}" r="455" fill="#100E17"/><circle cx="{C}" cy="{C}" r="455" fill="none" stroke="{PU}" stroke-width="8" filter="url(#gp)"/><circle cx="{C}" cy="{C}" r="330" fill="none" stroke="{WH}" stroke-opacity=".2" stroke-width="3"/>'
tp=f'<defs><path id="circ" d="M{C} {C} m-392 0 a392 392 0 1 1 784 0 a392 392 0 1 1 -784 0"/></defs><text font-family="Poppins" font-weight="500" font-size="54" letter-spacing="17" fill="{WH}" filter="url(#gs)"><textPath href="#circ" startOffset="0">21RESELL • MINDSET • 21RESELL • MINDSET •</textPath></text>'
A['16_badge_text']=svg(ring+tp+mono(C,C,250,gap=.3,c1=PU))
# 17 full wordmark + MINDSET
A['17_wordmark_mindset']=svg(f'<circle cx="{C}" cy="{C}" r="380" fill="url(#pglow)" opacity=".3"/>'+wordmark(C,C-20,118)+MIND(C+140,46))
# 18 head + 21 inside + MINDSET under
A['18_head_21_mindset']=svg(glow+head(C-15,C-30,1.2,WH,11)+mono(C-5,C-100,160,gap=.3,c1=PU)+MIND(C+400,40))
os.makedirs('svg6',exist_ok=True)
for k,v in A.items(): open(f'svg6/{k}.svg','w').write(v)
print(len(A))
