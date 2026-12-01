import asyncio, os
src=open('make.py').read(); exec(src.split("S={}")[0])
EXTRA='''
.neon{font-weight:700;color:#C9B6FF;text-shadow:0 0 18px rgba(139,92,246,.9),0 0 60px rgba(139,92,246,.6)}
.big{font-weight:700;letter-spacing:2px;line-height:1.05}
.dark2{background:radial-gradient(ellipse at 50% 42%,rgba(124,58,237,.28),rgba(7,6,11,0) 60%),#07060B}
.light{background:linear-gradient(180deg,#F4EFFF 0%,#FFFFFF 45%,#F1EBFF 100%);color:#1C1433}
.lcard .muted{color:rgba(28,20,51,.66)} .lcard .ser{color:#6D28D9;text-shadow:none}
.lcard{position:absolute;left:70px;width:940px;border-radius:44px;padding:60px;background:#fff;border:2px solid #E4DAFF;box-shadow:0 30px 80px rgba(76,29,149,.14);text-align:center}
.lpill{display:inline-flex;align-items:center;gap:12px;padding:12px 28px;border-radius:999px;background:#F1EBFF;color:#6D28D9;font-weight:700;font-size:26px;letter-spacing:6px}
.lrow{display:flex;align-items:center;gap:28px;text-align:left;padding:24px 28px;border-radius:28px;background:#F7F3FF;border:1.5px solid #E9E0FF}
.lrow b{font-size:50px;font-weight:700;color:#1C1433}
.lnum{flex:none;width:80px;height:80px;border-radius:22px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:38px;color:#fff;background:linear-gradient(150deg,#8B5CF6,#6D28D9)}
.check{display:flex;align-items:center;gap:24px;font-size:40px;font-weight:500;margin:14px 0;text-align:left}
.check i{flex:none;width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:700;font-size:32px}
.no i{background:rgba(255,107,138,.15);color:#FF8FA3;border:2px solid rgba(255,107,138,.5)} .no{color:rgba(245,242,255,.55);text-decoration:line-through;text-decoration-color:rgba(255,107,138,.7)}
.yes i{background:linear-gradient(150deg,#A78BFA,#7C3AED);color:#fff} .yes{color:#fff;font-weight:700}
.dotsl{display:flex;gap:12px;justify-content:center;margin-top:44px}.dotsl span{width:46px;height:8px;border-radius:9px;background:#E4DAFF}.dotsl span.on{background:#7C3AED}
'''
def dotsl(i): return '<div class="dotsl">'+''.join(f'<span class="{"on" if k==i else ""}"></span>' for k in range(3))+'</div>'
BG='#07060B'
S={}
# ---------------- V1: karta na tle strony (styl z poprzednich slajdów) ----------------
S['1_V1']=(crop('s1.webp',87,1920,0,0,0,.035)+f'''<div class="card mid"><div class="step">01 / 03</div><div class="pill"><i></i>JAK TO DZIAŁA</div>
 <h1 style="margin-top:40px">Na czym polega</h1><div class="ser" style="font-size:128px;line-height:1.05;margin:6px 0 42px">reselling?</div>
 <div class="row"><div class="num">1</div><div><b>Kupujesz tanio</b><small>u sprawdzonego dostawcy</small></div></div>
 <div class="row" style="margin-top:18px"><div class="num">2</div><div><b>Sprzedajesz drożej</b><small>np. na Vinted, OLX, Allegro</small></div></div>
 <div class="row" style="margin-top:18px;border-color:rgba(167,139,250,.45);background:rgba(139,92,246,.12)"><div class="num">3</div><div><b style="color:#D8CBFF">Powtarzasz</b><small>i za każdym razem kupujesz więcej</small></div></div>
 <div class="muted" style="font-size:34px;margin-top:36px">I to naprawdę <span class="ser" style="font-size:44px">wszystko.</span></div>{dots(0)}</div>''')
S['2_V1']=(crop('s2.webp',290,1400,140,0,0,.2)+fade(1000,560,'rgba(7,6,11,0)',BG)+f'<div class="fade" style="top:1540px;height:380px;background:{BG}"></div>'+
 f'''<div class="card" style="top:1000px"><div class="step">02 / 03</div><div class="pill"><i></i>CAŁY SEKRET</div>
 <h1 style="margin-top:36px;font-size:58px">Jedyne, czego potrzebujesz:</h1><div class="ser" style="font-size:118px;line-height:1.05;margin:6px 0 28px">dobrego dostawcy.</div>
 <div class="muted" style="font-size:38px;line-height:1.45">I możesz zaczynać. <b style="color:#D8CBFF">To tyle.</b></div>{dots(1)}</div>''')
S['3_V1']=(crop('s3.webp',0,945,0,0,0,.2)+crop('s3.webp',1350,700,1220,0,0,.2)+f'''<div class="card mid"><div class="step">03 / 03</div><div class="pill"><i></i>START TUTAJ</div>
 <h1 style="margin-top:40px;font-size:60px" class="muted">Wpadaj na</h1>
 <div style="font-weight:700;font-size:128px;letter-spacing:-3px;line-height:1.05;margin:2px 0 30px;text-shadow:0 0 50px rgba(139,92,246,.7)">21resell<span style="color:#A78BFA">.pl</span></div>
 <div class="muted" style="font-size:36px;line-height:1.45">Masz tam wszystko na start, a przede wszystkim</div>
 <div class="ser" style="font-size:64px;line-height:1.15;margin:16px 0 48px">osobiście zweryfikowaną<br>bazę dostawców</div>
 <div class="cta">Wejdź na 21resell.pl <span style="font-size:50px">→</span></div>
 <div style="font-size:34px;margin-top:34px;font-weight:700"><span style="color:#C9B6FF">−5%</span> po dołączeniu do Discorda</div>
 <div class="muted" style="font-size:24px;margin-top:6px;opacity:.75">(link u góry strony 21resell.pl)</div>{dots(2)}</div>''')
# ---------------- V2: minimal neon, czarne tło, sama typografia ----------------
def v2wrap(body): return f'<div class="dark2" style="position:absolute;inset:0"></div><div style="position:absolute;left:0;top:50%;transform:translateY(-50%);width:1080px;text-align:center;padding:0 80px">{body}</div>'
S['1_V2']=v2wrap(f'''<div class="pill"><i></i>01 / 03</div>
 <div class="big neon" style="font-size:150px;margin:50px 0 70px">RESELLING</div>
 <div class="big" style="font-size:84px">KUPUJESZ<br><span class="neon">TANIO.</span></div>
 <div style="font-size:70px;color:#A78BFA;margin:18px 0">↓</div>
 <div class="big" style="font-size:84px">SPRZEDAJESZ<br><span class="neon">DROŻEJ.</span></div>
 <div style="font-size:70px;color:#A78BFA;margin:18px 0">↓</div>
 <div class="big" style="font-size:84px">POWTARZASZ.</div>
 <div class="muted" style="font-size:34px;margin-top:60px">To cały sekret.</div>''')
S['2_V2']=v2wrap(f'''<div class="pill"><i></i>02 / 03</div>
 <div style="margin:60px auto 50px;width:760px">
 <div class="check no"><i>✕</i>doświadczenia</div><div class="check no"><i>✕</i>własnego sklepu</div><div class="check no"><i>✕</i>wielkiego budżetu</div></div>
 <div class="big" style="font-size:66px">POTRZEBUJESZ TYLKO</div>
 <div class="big neon" style="font-size:118px;margin:10px 0 50px">DOBREGO<br>DOSTAWCY.</div>
 <div class="big" style="font-size:52px;color:rgba(245,242,255,.85)">I MOŻESZ ZACZYNAĆ.</div>
 <div class="muted" style="font-size:36px;margin-top:20px">To tyle.</div>''')
S['3_V2']=v2wrap(f'''<div class="pill"><i></i>03 / 03</div>
 <div class="big" style="font-size:60px;margin-top:60px;color:rgba(245,242,255,.85)">TWÓJ START JEST TU</div>
 <div style="font-size:90px;color:#A78BFA;margin:10px 0">↓</div>
 <div class="big neon" style="font-size:150px;letter-spacing:-2px">21RESELL.PL</div>
 <div class="muted" style="font-size:38px;line-height:1.45;margin:40px 0 56px">Sprawdzona baza dostawców,<br>poradniki i wszystko na start.</div>
 <div class="cta">Wejdź teraz <span style="font-size:50px">→</span></div>
 <div style="font-size:34px;margin-top:40px;font-weight:700"><span style="color:#C9B6FF">−5%</span> po dołączeniu do Discorda</div>
 <div class="muted" style="font-size:24px;margin-top:6px;opacity:.75">(link u góry strony 21resell.pl)</div>''')
# ---------------- V3: jasny, czysty ----------------
def v3wrap(body): return f'<div class="light" style="position:absolute;inset:0"></div><div class="lcard" style="top:50%;transform:translateY(-50%)">{body}</div>'
loop='''<svg width="620" height="560" viewBox="0 0 620 560" style="display:block;margin:30px auto 0"><defs><marker id="ar" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#7C3AED"/></marker></defs>
<path d="M200 120 A230 230 0 0 1 470 250" fill="none" stroke="#C4B5FD" stroke-width="8" marker-end="url(#ar)"/><path d="M470 360 A230 230 0 0 1 200 470" fill="none" stroke="#C4B5FD" stroke-width="8" marker-end="url(#ar)"/><path d="M120 400 A230 230 0 0 1 120 170" fill="none" stroke="#C4B5FD" stroke-width="8" marker-end="url(#ar)"/>
<g font-family="Pop" font-weight="700" text-anchor="middle"><circle cx="150" cy="105" r="70" fill="#7C3AED"/><text x="150" y="122" fill="#fff" font-size="48">1</text><text x="150" y="215" fill="#1C1433" font-size="34">KUP TANIO</text>
<circle cx="500" cy="305" r="70" fill="#7C3AED"/><text x="500" y="322" fill="#fff" font-size="48">2</text><text x="470" y="415" fill="#1C1433" font-size="34">SPRZEDAJ DROŻEJ</text>
<circle cx="150" cy="490" r="62" fill="#EDE5FF" stroke="#7C3AED" stroke-width="6"/><text x="150" y="505" fill="#7C3AED" font-size="44">↻</text><text x="330" y="505" fill="#1C1433" font-size="34">POWTÓRZ</text></g></svg>'''
S['1_V3']=v3wrap(f'''<div class="lpill">01 / 03 · RESELLING</div><h1 style="margin-top:36px;font-size:66px;color:#1C1433">Na czym polega<br><span style="color:#6D28D9">reselling?</span></h1>
 <div style="margin-top:40px;display:flex;flex-direction:column;gap:16px">
 <div class="lrow"><div class="lnum">1</div><b>Kupujesz tanio</b></div>
 <div class="lrow"><div class="lnum">2</div><b>Sprzedajesz drożej</b></div>
 <div class="lrow" style="background:#EFE7FF;border-color:#C4B5FD"><div class="lnum">↻</div><b style="color:#6D28D9">Powtarzasz</b></div></div>
 <div class="muted" style="font-size:34px;margin-top:34px">Prosty schemat. <b style="color:#1C1433">To cały sekret.</b></div>{dotsl(0)}''')
S['2_V3']=v3wrap(f'''<div class="lpill">02 / 03 · SEKRET</div>
 <div class="muted" style="font-size:44px;margin-top:44px;font-weight:500">Jedyne, czego potrzebujesz, to</div>
 <div style="font-weight:700;font-size:120px;line-height:1.05;margin:14px 0 30px;color:#6D28D9">dobry<br>dostawca.</div>
 <div class="lrow" style="justify-content:center"><b style="font-size:46px">Dostawca</b><span style="font-size:52px;color:#7C3AED;font-weight:700">=</span><b style="font-size:46px;color:#6D28D9">start</b></div>
 <div class="muted" style="font-size:38px;margin-top:30px">I możesz zaczynać. <b style="color:#1C1433">To tyle.</b></div>{dotsl(1)}''')
S['3_V3']=v3wrap(f'''<div class="lpill">03 / 03 · START</div>
 <div style="margin:44px auto 34px;width:800px;border-radius:24px;border:2px solid #E4DAFF;background:#FBF9FF;display:flex;align-items:center;gap:16px;padding:22px 28px;text-align:left">
 <span style="width:18px;height:18px;border-radius:50%;background:#FF8FA3"></span><span style="width:18px;height:18px;border-radius:50%;background:#FCD34D"></span><span style="width:18px;height:18px;border-radius:50%;background:#7CF2B0"></span>
 <span style="margin-left:18px;font-size:40px;font-weight:700;color:#1C1433">🔒 21resell<span style="color:#7C3AED">.pl</span></span></div>
 <div style="font-weight:700;font-size:84px;line-height:1.08;color:#1C1433">Wszystko na start<br><span style="color:#6D28D9">w jednym miejscu.</span></div>
 <div class="muted" style="font-size:36px;line-height:1.45;margin:26px 0 44px">Osobiście zweryfikowana baza dostawców i poradniki krok po kroku.</div>
 <div class="cta">Wejdź na 21resell.pl <span style="font-size:50px">→</span></div>
 <div style="font-size:34px;margin-top:34px;font-weight:700;color:#1C1433"><span style="color:#7C3AED">−5%</span> po dołączeniu do Discorda</div>
 <div class="muted" style="font-size:24px;margin-top:6px">(link u góry strony 21resell.pl)</div>{dotsl(2)}''')
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        for k,body in S.items():
            open(f'{D}/v_{k}.html','w').write(f'<html><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body>{body}</body></html>')
            await pg.goto(f'file://{D}/v_{k}.html'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{D}/story_slajd{k}.png')
        await b.close()
asyncio.run(main())
