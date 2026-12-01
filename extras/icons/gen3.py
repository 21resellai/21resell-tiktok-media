exec(open('gen2.py').read().split("# 16 stairs")[0])
A={}
SWD=24
def S(d,col,f,w=SWD,fill='none'): return f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="{fill}" filter="url(#{f})"/>'
def ff(col): return 'gp' if col==PU else 'gs'
H2=440
def hanger2(x0,y0,col,hooktip=True):
    d=(f'M{x0+58} {y0+122} Q{x0+20} {y0+138} {x0+20} {y0+100} ' if hooktip else f'M{x0+20} {y0+110} ')+\
      f'C{x0+22} {y0+30} {x0+90} {y0-5} {x0+150} {y0-5} C{x0+225} {y0-5} {x0+280} {y0+45} {x0+280} {y0+115} C{x0+280} {y0+175} {x0+240} {y0+215} {x0+190} {y0+262} L{x0+12} {y0+440} L{x0+300} {y0+440}'
    return S(d,col,ff(col))
def man1(xs,y0,col,arm='flag'):
    out=f'<circle cx="{xs}" cy="{y0+38}" r="40" fill="{col}" filter="url(#{ff(col)})"/>'
    d=f'M{xs} {y0+102} L{xs} {y0+325} M{xs} {y0+325} L{xs-58} {y0+440} M{xs} {y0+325} L{xs+58} {y0+440} M{xs} {y0+140} L{xs+52} {y0+250}'
    d+= f' M{xs} {y0+140} L{xs-112} {y0+232}' if arm=='flag' else f' M{xs} {y0+140} L{arm[0]} {arm[1]}'
    return out+S(d,col,ff(col))
def man2(x0,y0,col):
    out=f'<circle cx="{x0+34}" cy="{y0+70}" r="40" fill="{col}" filter="url(#{ff(col)})"/>'
    d=f'M{x0+80} {y0+42} C{x0+110} {y0+5} {x0+140} {y0-5} {x0+165} {y0-5} C{x0+235} {y0-5} {x0+285} {y0+45} {x0+285} {y0+115} C{x0+285} {y0+175} {x0+245} {y0+215} {x0+195} {y0+262} L{x0+12} {y0+440} L{x0+290} {y0+440} L{x0+300} {y0+405}'

    return out+S(d,col,ff(col))
def tie1(xs,y0,col):
    d=f'M{xs-32} {y0+18} L{xs+32} {y0+18} L{xs+20} {y0+74} L{xs-20} {y0+74} Z M{xs-20} {y0+74} L{xs-40} {y0+360} L{xs} {y0+440} L{xs+40} {y0+360} L{xs+20} {y0+74} M{xs-32} {y0+18} L{xs-120} {y0+125} L{xs-46} {y0+112}'
    return S(d,col,ff(col),20)
def tag1(xs,y0,col):
    d=f'M{xs} {y0} L{xs+58} {y0+62} L{xs+58} {y0+408} Q{xs+58} {y0+440} {xs+26} {y0+440} L{xs-26} {y0+440} Q{xs-58} {y0+440} {xs-58} {y0+408} L{xs-58} {y0+62} Z'
    s_=f'M{xs} {y0+78} C{xs-50} {y0+40} {xs-110} {y0+110} {xs-140} {y0+200}'
    return S(d,col,ff(col),20)+f'<circle cx="{xs}" cy="{y0+78}" r="15" stroke="{col}" stroke-width="12" fill="none" filter="url(#{ff(col)})"/>'+S(s_,col,ff(col),10)
y0=C-H2/2
# 28: 2=hanger white, 1=stickman purple
def pair_h_m(cx,y0,c2,c1,arm='flag'):
    x0=cx-300; xs=cx+170
    return hanger2(x0,y0,c2)+man1(xs,y0,c1,arm)
A['28_hanger2_man1_purple']=svg(f'<ellipse cx="{C}" cy="{C}" rx="360" ry="330" fill="url(#pglow)" opacity=".3"/>'+pair_h_m(C,y0,WH,PU))
A['29_hanger2_purple_man1']=svg(f'<ellipse cx="{C}" cy="{C}" rx="360" ry="330" fill="url(#pglow)" opacity=".3"/>'+pair_h_m(C,y0,PU,WH))
A['30_man2_tie1']=svg(f'<ellipse cx="{C}" cy="{C}" rx="360" ry="330" fill="url(#pglow)" opacity=".3"/>'+man2(C-310,y0,WH)+tie1(C+175,y0,PU))
A['31_man2_tag1']=svg(f'<ellipse cx="{C}" cy="{C}" rx="360" ry="330" fill="url(#pglow)" opacity=".3"/>'+man2(C-320,y0,WH)+tag1(C+185,y0,PU))
# 32: hanger 2 holds a tee, stickman 1 purple
yb=C-H2/2-70
A['32_hanger2_tee_man1']=svg(pair_h_m(C,yb,WH,PU)+tee(C-150,yb+440+70,.5,PUL,9,'none','gp'))
# 33: badge + SCALES
yc=C-H2/2-40; k=.82
inner=f'<g transform="translate({C},{C-40}) scale({k}) translate({-C},{-C})">{pair_h_m(C,C-H2/2,WH,PU)}</g>'
A['33_badge_scales']=svg(f'<circle cx="{C}" cy="{C}" r="440" fill="#121019"/><circle cx="{C}" cy="{C}" r="440" fill="none" stroke="{PU}" stroke-width="10" filter="url(#gp)"/>'+inner+TXT(C+12,C+300,48,'SCALES',PUL,500,28))
# 34: stickman 1 hanging the hanger (arm grabs the hook)
A['34_man1_holds_hanger']=svg(f'<ellipse cx="{C}" cy="{C}" rx="360" ry="330" fill="url(#pglow)" opacity=".3"/>'+hanger2(C-300,y0,PU)+man1(C+170,y0,WH,(C-22,y0+80)))
# 35: reversed colours 2=stickman purple, 1=tag white
A['35_man2_purple_tag1']=svg(f'<ellipse cx="{C}" cy="{C}" rx="360" ry="330" fill="url(#pglow)" opacity=".3"/>'+man2(C-320,y0,PU)+tag1(C+185,y0,WH))
import os; os.makedirs('svg3',exist_ok=True)
for k_,v in A.items(): open(f'svg3/{k_}.svg','w').write(v)
print(len(A))
