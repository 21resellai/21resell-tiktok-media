exec(open('gen9.py').read().split("# 01-02 play")[0])
import os
A={}
STY={'A':dict(bg=DEEP,col=WH,acc=WH,f='gs',f2='gs'),
     'B':dict(bg=BK,col=PU,acc=WH,f='gp',f2='gs'),
     'C':dict(bg=LAV,col=PU,acc=INK,f=None,f2=None)}
def wrap(s,body): return svg2((GL if s!='C' else '')+body,bg=STY[s]['bg'])
# ---------- icon paths (centred on C) ----------
def i_arrow(s,k=1):  t=STY[s]; return PP(f'M{C} {C-250*k} V{C+170*k} M{C-150*k} {C+30*k} L{C} {C+180*k} L{C+150*k} {C+30*k}',t['col'],40,t['f'])
def i_pin(s):  t=STY[s]; return PP(f'M{C} {C+300} C{C-90} {C+170} {C-220} {C+40} {C-220} {C-90} A220 220 0 1 1 {C+220} {C-90} C{C+220} {C+40} {C+90} {C+170} {C} {C+300} Z',t['col'],30,t['f'])+f'<g {"filter=\"url(#"+t["f2"]+")\"" if t["f2"] else ""}><circle cx="{C}" cy="{C-90}" r="70" fill="{t["acc"]}"/></g>'
def i_box(s):  t=STY[s]; return PP(f'M{C} {C-260} L{C+250} {C-140} V{C+150} L{C} {C+270} L{C-250} {C+150} V{C-140} Z M{C-250} {C-140} L{C} {C-20} L{C+250} {C-140} M{C} {C-20} V{C+270} M{C-125} {C-200} L{C+125} {C-80}',t['col'],26,t['f'])
def i_star(s): 
    t=STY[s]; import math; pts=[]
    for i in range(10):
        r=290 if i%2==0 else 125; a=-math.pi/2+i*math.pi/5; pts.append(f'{C+r*math.cos(a):.0f} {C+20+r*math.sin(a):.0f}')
    return PP('M'+' L'.join(pts)+' Z',t['col'],28,t['f'])
def i_bubble(s): t=STY[s]; return PP(f'M{C-260} {C-200} Q{C-260} {C-250} {C-210} {C-250} H{C+210} Q{C+260} {C-250} {C+260} {C-200} V{C+90} Q{C+260} {C+140} {C+210} {C+140} H{C-60} L{C-170} {C+250} V{C+140} H{C-210} Q{C-260} {C+140} {C-260} {C+90} Z',t['col'],28,t['f'])+''.join(f'<g {"filter=\"url(#"+t["f2"]+")\"" if t["f2"] else ""}><circle cx="{C+dx}" cy="{C-55}" r="30" fill="{t["acc"]}"/></g>' for dx in (-120,0,120))
def i_q(s): t=STY[s]; return PP(f'M{C-150} {C-130} C{C-150} {C-300} {C+150} {C-300} {C+150} {C-130} C{C+150} {C-20} {C} {C-10} {C} {C+90}',t['col'],44,t['f'])+f'<g {"filter=\"url(#"+t["f2"]+")\"" if t["f2"] else ""}><circle cx="{C}" cy="{C+220}" r="34" fill="{t["acc"]}"/></g>'
def i_chart(s): t=STY[s]; return PP(f'M{C-280} {C+250} H{C+280}',t['acc'],22,t['f2'])+''.join(PP(f'M{C-190+i*130} {C+200} V{C+200-h}',t['col'],56,t['f'],cap='round') for i,h in enumerate([110,190,280,380]))+PP(f'M{C-230} {C-60} L{C-60} {C-170} L{C+40} {C-110} L{C+230} {C-260} M{C+120} {C-260} H{C+230} V{C-150}',t['acc'],24,t['f2'])
def i_book(s): t=STY[s]; return PP(f'M{C} {C-170} C{C-80} {C-240} {C-200} {C-250} {C-290} {C-220} V{C+200} C{C-200} {C+170} {C-80} {C+180} {C} {C+250} C{C+80} {C+180} {C+200} {C+170} {C+290} {C+200} V{C-220} C{C+200} {C-250} {C+80} {C-240} {C} {C-170} Z M{C} {C-170} V{C+250}',t['col'],26,t['f'])
def i_bulb(s): t=STY[s]; return PP(f'M{C-90} {C+150} C{C-90} {C+60} {C-210} {C} {C-210} {C-120} A210 210 0 1 1 {C+210} {C-120} C{C+210} {C} {C+90} {C+60} {C+90} {C+150} Z',t['col'],28,t['f'])+PP(f'M{C-80} {C+220} H{C+80} M{C-50} {C+285} H{C+50}',t['acc'],26,t['f2'])
def i_bag(s): t=STY[s]; return PP(f'M{C-230} {C-110} H{C+230} L{C+260} {C+270} H{C-260} Z',t['col'],28,t['f'])+PP(f'M{C-110} {C-110} V{C-170} A110 110 0 0 1 {C+110} {C-170} V{C-110}',t['acc'],26,t['f2'])
def i_tag(s): t=STY[s]; return PP(f'M{C-40} {C-280} H{C+260} V{C+20} L{C-20} {C+300} L{C-320} {C} Z',t['col'],28,t['f'])+f'<g {"filter=\"url(#"+t["f2"]+")\"" if t["f2"] else ""}><circle cx="{C+160}" cy="{C-180}" r="42" fill="none" stroke="{t["acc"]}" stroke-width="22"/></g>'
def i_hanger(s): t=STY[s]; return PP(f'M{C-80} {C-180} A80 80 0 1 1 {C} {C-100} V{C-40} L{C+300} {C+180} H{C-300} Z',t['col'],28,t['f'])
def i_chats(s): t=STY[s]; return PP(f'M{C-280} {C-210} H{C+90} V{C+20} H{C-130} L{C-220} {C+110} V{C+20} H{C-280} Z',t['col'],26,t['f'])+PP(f'M{C+150} {C-110} H{C+280} V{C+170} H{C+220} V{C+260} L{C+130} {C+170} H{C-90} V{C+90}',t['acc'],26,t['f2'])
def i_flag(s): t=STY[s]; return PP(f'M{C-190} {C+300} V{C-300}',t['acc'],30,t['f2'])+PP(f'M{C-190} {C-290} C{C-60} {C-360} {C+30} {C-220} {C+230} {C-280} V{C+10} C{C+30} {C+70} {C-60} {C-70} {C-190} {C} Z',t['col'],26,t['f'],t['col'])
def i_play(s): t=STY[s]; return play(C+20,C,300,t['col'],s=='A',30,t['f'])
def i_key(s): t=STY[s]; return f'<g {"filter=\"url(#"+t["f"]+")\"" if t["f"] else ""}><circle cx="{C-140}" cy="{C}" r="120" fill="none" stroke="{t["col"]}" stroke-width="30"/></g>'+PP(f'M{C-20} {C} H{C+290} M{C+200} {C} V{C+90} M{C+110} {C} V{C+70}',t['acc'],30,t['f2'])
# ---------- START family (text variants) ----------
def tw(s,y,size,txt,which='acc',ls=4): t=STY[s]; return TX(C,y,size,txt,t[which],700,ls,t['f2'] if which=='acc' else t['f'])
for s in 'ABC':
    A[f'start_{s}01_ZACZNIJ_TU_strzalka']=wrap(s,tw(s,C-120,150,'ZACZNIJ')+tw(s,C+70,150,'TU','col',8)+i_arrow(s,.42).replace(f'M{C} {C-250*.42}',f'M{C} {C+160}') if False else wrap(s,tw(s,C-150,140,'ZACZNIJ',ls=6)+tw(s,C+40,190,'TU','col',10)+PP(f'M{C} {C+120} V{C+300} M{C-80} {C+225} L{C} {C+305} L{C+80} {C+225}',STY[s]['col'],30,STY[s]['f'])))
    A[f'start_{s}02_ZACZNIJ_TU_pin']=wrap(s,i_pin(s).replace(f'r="70"','r="0"')+tw(s,C-60,110,'TU',ls=8))
    A[f'start_{s}03_START_play']=wrap(s,i_play(s).replace(str(300),str(300))+'' ) if False else wrap(s,play(C+20,C-90,190,STY[s]['col'],s=='A',26,STY[s]['f'])+tw(s,C+250,150,'START',ls=10))
    A[f'start_{s}04_START']=wrap(s,tw(s,C+70,210,'START','col',6))
    A[f'start_{s}05_POCZATEK_flaga']=wrap(s,'<g transform="translate(0,-90) scale(1)"><g transform="translate(540,540) scale(.62) translate(-540,-540)">'+i_flag(s)+'</g></g>'+tw(s,C+260,118,'POCZĄTEK',ls=6))
    A[f'start_{s}06_POCZATEK']=wrap(s,tw(s,C-40,110,'TWÓJ',ls=16)+tw(s,C+120,150,'POCZĄTEK','col',4))
    A[f'start_{s}07_strzalka_w_dol']=wrap(s,i_arrow(s)+ring(400,STY[s]['acc'] if s!='C' else PU,12,STY[s]['f2'] or 'gs',.5 if s!='C' else 0))
    A[f'start_{s}08_krok_1']=wrap(s,tw(s,C+170,480,'1','col',0)+tw(s,C+320,60,'ZACZNIJ TU',ls=14))
# ---------- category set ----------
CAT=[('01_zacznij_tu',lambda s:i_arrow(s)),('02_dostawcy',i_box),('03_opinie',i_star),('04_pytania_FAQ',i_q),('05_wyniki',i_chart),
     ('06_ebook',i_book),('07_porady',i_bulb),('08_sklep',i_bag),('09_ceny',i_tag),('10_ciuchy',i_hanger),('11_discord_spolecznosc',i_chats),('12_wiadomosci',i_bubble),('13_start',i_play),('14_dostep',i_key)]
for s in 'ABC':
    for n,f in CAT: A[f'set_{s}_{n}']=wrap(s,f(s))
os.makedirs('svg10',exist_ok=True)
for f in os.listdir('svg10'): os.remove('svg10/'+f)
for k,v in A.items(): open(f'svg10/{k}.svg','w').write(v)
print(len(A))
