exec(open('gen7.py').read().split("# ---------- 02 family")[0])
A={}
def scene(hx=C-40,hy=C+205,k=.9,headCol=WH,headFill='none',headF='gs',stCol=WH,topCol=PU,teeCol=PU,manCol=WH,t=(C-60,C-330,145),c2=WH,c1=PU,aura=False,extra=''):
    bx,by,bw,bh=hx-170*k,hy+40*k,72*k,76*k
    s=''
    if aura: s+=f'<defs><clipPath id="hc"><path transform="{headT(hx,hy,k)}" d="{HEAD} Z"/></clipPath></defs><g clip-path="url(#hc)"><circle cx="{hx}" cy="{hy-80*k}" r="{260*k}" fill="url(#aura)"/></g>'
    s+=headp(hx,hy,k,headCol,12,headFill,headFill!='none',headF)
    s+=SP(stairsD(bx,by,bw,bh,6),stCol,9)+SP(f'M{bx+5*bw} {by-5*bh} h{bw}',topCol,11)
    px,py=bx+5*bw+bw/2,by-5*bh-4; hk=.42*k
    m=hero(px,py,hk)
    if teeCol!=PU: m=m.replace(f'stroke="{PU}"',f'stroke="{teeCol}"')
    if manCol!=WH: m=m.replace(f'stroke="{WH}"',f'stroke="{manCol}"',1).replace(f'fill="{WH}"',f'fill="{manCol}"')
    s+=m
    if t: s+=mono(t[0],t[1],t[2],gap=.3,c2=c2,c1=c1)
    return s+extra
G0=glow
A['A_21_lewy_gorny']=svg2(G0+scene())
A['B_21_srodek']=svg2(G0+scene(hx=C-55,hy=C+215,k=.86,t=(C,C-345,130)))
A['C_21_duze']=svg2(G0+scene(hx=C-45,hy=C+240,k=.82,t=(C-70,C-310,195)))
A['D_fioletowa_glowa']=svg2(G0+scene(headCol=PU,headF='gp',c1=WH))
A['E_wypelniona_glowa']=svg2(scene(headCol=PUL,headFill='url(#hg)',headF='gp',teeCol=WH,topCol=WH))
A['F_aura']=svg2(scene(aura=True))
A['G_badge']=svg2(f'<circle cx="{C}" cy="{C}" r="455" fill="#100E17"/><circle cx="{C}" cy="{C}" r="455" fill="none" stroke="{PU}" stroke-width="8" filter="url(#gp)"/>'+f'<g transform="translate({C},{C}) scale(.88) translate({-C},{-C})">'+scene()+'</g>')
A['H_fioletowe_schody']=svg2(G0+scene(stCol=PU,topCol=PU,teeCol=WH))
A['I_neon']=svg2(G0+scene(headCol=PUL,headF='gp',stCol=PUL,topCol=WH,teeCol=WH,c2=PUL,c1=WH))
A['J_gradient_tlo']=svg2(scene(headCol=WH,stCol=WH,topCol=WH,teeCol=WH,c1=WH),bg='url(#deep)')
light=svg2(scene(headCol='#0A0A0F',headF='none',stCol='#0A0A0F',topCol=PU,manCol='#0A0A0F',c2='#0A0A0F',c1=PU),bg='#F5F3FA')
light=light.replace('filter="url(#gs)"','').replace('fill="#F5F2FF"','fill="#0A0A0F"')
A['K_jasna']=light
A['L_mindset']=svg2(G0+scene(hx=C-45,hy=C+235,k=.84,t=(C-65,C-345,130))+TXT(C-65+11,C-235,36,'MINDSET',PUL,500,22))
os.makedirs('svg8',exist_ok=True)
for k_,v in A.items(): open(f'svg8/{k_}.svg','w').write(v)
print(len(A))
