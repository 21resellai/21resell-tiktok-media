import asyncio, os
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__))
F='file:///usr/share/fonts/truetype/google-fonts/'
CSS=f'''
@font-face{{font-family:Pop;font-weight:400;src:url({F}Poppins-Regular.ttf)}}
@font-face{{font-family:Pop;font-weight:500;src:url({F}Poppins-Medium.ttf)}}
@font-face{{font-family:Pop;font-weight:700;src:url({F}Poppins-Bold.ttf)}}
@font-face{{font-family:Lora;font-style:italic;font-weight:400 700;src:url({F}Lora-Italic-Variable.ttf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;background:#07060B;overflow:hidden;font-family:Pop;color:#F5F2FF;position:relative}}
.crop{{position:absolute;left:0;width:1080px;background-repeat:no-repeat;background-size:1080px auto}}
.fade{{position:absolute;left:0;width:1080px}}
.mid{{top:50%!important;transform:translateY(-50%)}}
.card{{position:absolute;left:60px;width:960px;border-radius:48px;padding:64px 64px 60px;
  background:linear-gradient(160deg,rgba(26,18,48,.92),rgba(9,7,16,.94));
  border:2px solid rgba(160,120,255,.55);
  box-shadow:0 0 0 1px rgba(255,255,255,.04) inset,0 30px 90px rgba(0,0,0,.65),0 0 80px rgba(139,92,246,.35);
  backdrop-filter:blur(18px);text-align:center}}
.pill{{display:inline-flex;align-items:center;gap:14px;padding:14px 30px;border-radius:999px;border:2px solid rgba(180,155,255,.5);
  background:rgba(139,92,246,.14);font-weight:700;font-size:26px;letter-spacing:6px;color:#CDBBFF}}
.pill i{{width:12px;height:12px;border-radius:50%;background:#A78BFA;box-shadow:0 0 14px #A78BFA}}
.step{{position:absolute;right:46px;top:40px;font-weight:700;font-size:24px;letter-spacing:4px;color:rgba(205,187,255,.7)}}
h1{{font-weight:700;font-size:70px;line-height:1.12;letter-spacing:-1px}}
.ser{{font-family:Lora;font-style:italic;font-weight:700;color:#C9B6FF;text-shadow:0 0 40px rgba(139,92,246,.75)}}
.row{{display:flex;align-items:center;gap:30px;text-align:left;padding:26px 30px;border-radius:30px;background:rgba(255,255,255,.04);border:1.5px solid rgba(255,255,255,.08)}}
.num{{flex:none;width:84px;height:84px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:40px;color:#fff;
  background:linear-gradient(150deg,#A78BFA,#7C3AED);box-shadow:0 10px 30px rgba(124,58,237,.55)}}
.row b{{font-weight:700;font-size:52px;line-height:1.1}}
.row small{{display:block;font-size:27px;color:rgba(245,242,255,.6);font-weight:500;margin-top:4px}}
.muted{{color:rgba(245,242,255,.72);font-weight:500}}
.cta{{display:inline-flex;align-items:center;gap:18px;padding:34px 58px;border-radius:30px;font-weight:700;font-size:44px;color:#fff;
  background:linear-gradient(180deg,#A78BFA,#7C3AED);box-shadow:0 0 0 2px rgba(255,255,255,.18) inset,0 18px 50px rgba(124,58,237,.65),0 0 70px rgba(139,92,246,.5)}}
.next{{position:absolute;left:0;width:1080px;text-align:center;font-weight:700;font-size:28px;letter-spacing:5px;color:rgba(205,187,255,.85)}}
.dots{{display:flex;gap:12px;justify-content:center;margin-top:44px}}
.dots span{{width:46px;height:8px;border-radius:9px;background:rgba(255,255,255,.18)}} .dots span.on{{background:#A78BFA;box-shadow:0 0 14px #A78BFA}}
'''
def crop(img,sy,sh,dy,dim=.0,blur=0,op=1):
    # show source rows sy..sy+sh at dest y=dy
    f=(f'filter:brightness({1-dim}) blur({blur}px);' if dim or blur else '')+f'opacity:{op};'
    return f'<div class="crop" style="top:{dy}px;height:{sh}px;background-image:url({D}/{img});background-position:0 -{sy}px;{f}"></div>'
def fade(y,h,a,b): return f'<div class="fade" style="top:{y}px;height:{h}px;background:linear-gradient(180deg,{a},{b})"></div>'
def dots(i): return '<div class="dots">'+''.join(f'<span class="{"on" if k==i else ""}"></span>' for k in range(3))+'</div>'
BG='#07060B'; T='rgba(7,6,11,0)'
S={}
# ---------- 1: na czym polega
S['1']=(crop('s1.webp',87,1920,0,0,0,.035)+
 f'''<div class="card mid">
 <div class="step">01 / 03</div>
 <div class="pill"><i></i>JAK TO DZIAŁA</div>
 <h1 style="margin-top:40px">Na czym polega</h1>
 <div class="ser" style="font-size:132px;line-height:1.05;margin:6px 0 46px">reselling?</div>
 <div class="row"><div class="num">1</div><div><b>Kupujesz tanio</b><small>u sprawdzonego dostawcy hurtowego</small></div></div>
 <div class="row" style="margin-top:20px;border-color:rgba(167,139,250,.45);background:rgba(139,92,246,.12)"><div class="num">2</div><div><b style="color:#D8CBFF">Sprzedajesz drożej</b><small>np. na Vinted, OLX, Allegro</small></div></div>
 <div class="muted" style="font-size:34px;margin-top:38px">I to naprawdę <span class="ser" style="font-size:44px">wszystko.</span></div>
 {dots(0)}
 </div>''')
# ---------- 2: dostawca
S['2']=(crop('s2.webp',290,1400,140,0,0,.2)+fade(1000,560,T,BG)+f'<div class="fade" style="top:1540px;height:380px;background:{BG}"></div>'+
 f'''<div class="card" style="top:1020px">
 <div class="step">02 / 03</div>
 <div class="pill"><i></i>CAŁY SEKRET</div>
 <h1 style="margin-top:38px;font-size:62px">Potrzebujesz tylko</h1>
 <div class="ser" style="font-size:118px;line-height:1.05;margin:4px 0 30px">dobrego dostawcy.</div>
 <div class="muted" style="font-size:36px;line-height:1.45">Kupujesz taniej u sprawdzonego hurtownika<br>i od razu zaczynasz <b style="color:#D8CBFF;font-weight:700">zyskownie.</b></div>
 {dots(1)}
 </div>''')
# ---------- 3: CTA
S['3']=(crop('s3.webp',0,945,0,0,0,.2)+crop('s3.webp',1350,700,1220,0,0,.2)+
 f'''<div class="card mid">
 <div class="step">03 / 03</div>
 <div class="pill"><i></i>START TUTAJ</div>
 <h1 style="margin-top:40px;font-size:60px" class="muted">Wpadaj na</h1>
 <div style="font-weight:700;font-size:128px;letter-spacing:-3px;line-height:1.05;margin:2px 0 30px;text-shadow:0 0 50px rgba(139,92,246,.7)">21resell<span style="color:#A78BFA">.pl</span></div>
 <div class="muted" style="font-size:36px;line-height:1.45">Masz tam wszystko, czego potrzebujesz na start, a przede wszystkim</div>
 <div class="ser" style="font-size:64px;line-height:1.15;margin:16px 0 48px">osobiście zweryfikowaną<br>bazę dostawców</div>
 <div class="cta">Wejdź na 21resell.pl <span style="font-size:50px">→</span></div>
 <div style="font-size:34px;margin-top:34px;font-weight:700;color:#F5F2FF"><span style="color:#C9B6FF">−5%</span> po dołączeniu do Discorda</div>
 <div class="muted" style="font-size:24px;margin-top:6px;opacity:.75">(link u góry strony 21resell.pl)</div>
 {dots(2)}
 </div>''')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        for k,body in S.items():
            open(f'{D}/s{k}.html','w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
            await pg.goto(f'file://{D}/s{k}.html'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{D}/21resell_start_{k}.png')
        await b.close()
asyncio.run(main())
