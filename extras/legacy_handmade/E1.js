// ===================== R1 — Wymówki mają cenę (pion, sam lektor, bez CTA) =====================
const TXT = [
  "I don't have time.", "I don't have money.", "I don't know how.", "Sound familiar?", "Every excuse has a price.",
  "One jumper. Bought for five pounds...", "sold for fifty.", "Three a day.",
  "Every day of excuses costs you a hundred and thirty-five pounds.", "A week of excuses?", "Almost a thousand.",
  "A year?", "Nearly fifty thousand pounds.", "Excuses are free.", "But you pay for them for the rest of your life."];
const L = buildLines(TXT);
const S = i => L[i].s, E = i => L[i].e;
const END = E(14) + 2.6; window.DUR = END;
const EX = ['I don’t have time', 'I don’t have money', 'I don’t know how'];

function cards(lt, n, y0, gap, tags = 0, cross = 0, extraA = 1) {
  for (let i = 0; i < n; i++) excuse(CX, y0 + i * gap, 860, EX[i], extraA, cross, tags ? '−£45' : null, tags ? eOC(P(lt, .2 + i * .25, .5 + i * .25)) : 0, (i - 1) * .015);
}
function sA(lt) { spotlight(CX, 260, 1500, 90, 520, eOC(P(lt, 0, .6)) * .6); stick(CX, 1440, 1.25, 'sit', eOC(P(lt, 0, .4))); excuse(CX, 760, 860, EX[0], eOC(P(lt, .1, .4))); }
function sB(lt) { spotlight(CX, 260, 1500, 90, 520, .6); stick(CX, 1440, 1.25, 'sit', 1); excuse(CX, 640, 860, EX[0], 1, 0, null, 0, -.015); excuse(CX, 820, 860, EX[1], eOC(P(lt, .05, .35))); }
function sC(lt) { spotlight(CX, 260, 1500, 90, 520, .6); stick(CX, 1440, 1.25, 'sit', 1); cards(lt, 2, 580, 180); excuse(CX, 940, 860, EX[2], eOC(P(lt, .05, .35)), 0, null, 0, .015); }
function sD(lt) { const k = eIOC(P(lt, 0, .5)); ctx.save(); ctx.globalAlpha *= 1 - k * .65; cards(lt, 3, 580 + k * 520, 180 - k * 40); ctx.restore(); capsWords([["SOUND"], ["FAMILIAR?", PURL]], CX, 560, 80, lt - .15, .12); }
function sE(lt) { cards(lt, 3, 760, 200, 1); capsWords([["EVERY"], ["EXCUSE"]], CX, 430, 72, lt, .1); capsWords([["HAS"], ["A"], ["PRICE.", PURL]], CX, 535, 72, lt - .3, .1); }
function sF(lt) { spotlight(CX, 260, 1200, 90, 440, .7); jumper(CX, 980, 1.7, eOC(P(lt, 0, .5)), { rot: Math.sin(lt * 1.4) * .04 }); pricePill('£5', CX, 1290, eOC(P(lt, .5, .9)), 66, false); capsWords([["ONE"], ["JUMPER"]], CX, 520, 96, lt, .12); }
function sG(lt) { jumper(330, 980, 1.15, 1); arrowLine(470, 980, 740, 980, eOC(P(lt, 0, .6)), .8, WH, -170); vtile(770, 980, 200, eOC(P(lt, .15, .45))); bigNum('£50', CX, 1340, 150, eOC(P(lt, .45, .75))); capsWords([["SOLD"], ["FOR"]], CX, 520, 96, lt, .1); }
function sH(lt) { for (let k = 0; k < 3; k++) { const p = eOB(P(lt, .05 + k * .16, .4 + k * .16), 1.7); jumper(CX - 300 + k * 300, 1000, 1.05 * clamp(p * 1.2), clamp(p * 2), { rot: (k - 1) * .08 }); } capsWords([["3"], ["A"], ["DAY"]], CX, 560, 110, lt, .1); }
function sI(lt) { receipt(CX, 1000, 820, [['no time', '£45'], ['no money', '£45'], ['don’t know how', '£45']], '£135', lt, eOC(P(lt, 0, .35)), 'THE BILL FOR YOUR EXCUSES'); capsWords([["ONE"], ["DAY"], ["COSTS"]], CX, 340, 76, lt, .1); }
function sJ(lt) { const n = Math.min(7, 1 + Math.floor(eIOC(P(qlt(lt), 0, 1.1)) * 6.99)); for (let i = 0; i < 7; i++) { const on = i < n; dayCard(CX - 390 + i * 130, 1000, 112, 140, ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'][i], on ? '×' : '', on ? 1 : .3, 0, on ? PUR : null); } capsWords([["A"], ["WEEK"], ["OF"], ["EXCUSES?", PURL]], CX, 560, 66, lt, .12); }
function sK(lt) { tiny('you lose', CX, 800, 34, eOC(P(lt, 0, .3)), 'rgba(255,255,255,.85)'); const v = lerp(135, 945, eOE(P(qlt(lt), .05, 1.3))); bigNum('−' + gbp(v), CX, 1010, 170, 1, WH, 'rgba(255,255,255,.7)'); tiny('£45 × 3 a day × 7 days', CX, 1130, 24, eOC(P(lt, .6, 1)), 'rgba(255,255,255,.55)'); capsWords([["ALMOST"], ["£1,000"]], CX, 560, 90, lt, .1); }
const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
function yearRing(lt, pr, cy = 1000, R = 270) { ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(CX, cy, R, 0, 6.2832); ctx.stroke(); ctx.strokeStyle = PUR; ctx.shadowColor = PUR; ctx.shadowBlur = 24; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(CX, cy, R, -Math.PI / 2, -Math.PI / 2 + 6.2832 * pr); ctx.stroke(); ctx.restore();
  MONTHS.forEach((m, i) => { const a2 = -Math.PI / 2 + 6.2832 * (i + .5) / 12; tiny(m, CX + Math.cos(a2) * (R + 60), cy + Math.sin(a2) * (R + 60) + 7, 20, pr * 12 > i ? 1 : .35, pr * 12 > i ? PURXL : 'rgba(255,255,255,.6)'); }); }
function sL(lt, d) { yearRing(lt, eIOC(P(lt, .05, d + .2))); caps('365 DAYS', CX, 1020, 60, eOC(P(lt, .1, .4))); capsWords([["A"], ["YEAR?", PURL]], CX, 520, 120, lt, .1); }
function sM(lt) { yearRing(lt, 1); const a = eOC(P(lt, 0, .25)); shake(lt, .15, .4, 10);
  const v = lerp(945, 49275, eOE(P(qlt(lt), .05, 1.5))); bigNum('−' + gbp(v), CX, 1040, 100, a, WH, 'rgba(255,255,255,.75)'); tiny('£45 × 3 a day × 365 days', CX, 1460, 24, eOC(P(lt, .6, 1)), 'rgba(255,255,255,.55)'); capsWords([["NEARLY"], ["£50,000."]], CX, 520, 72, lt, .1); }
function sN(lt) { for (let i = 0; i < 3; i++) excuse(CX, 760 + i * 200, 860, EX[i], 1, 0, '£0', eOC(P(lt, .2 + i * .2, .5 + i * .2)), (i - 1) * .015); capsWords([["EXCUSES"], ["ARE"]], CX, 430, 90, lt, .1); capsWords([["FREE.", PURL]], CX, 550, 120, lt - .3, .1); }
function sO(lt) { // finale — no branding
  const fade = eOC(P(lt, 0, .6)); ctx.save(); ctx.globalAlpha *= .35 * fade; for (let i = 0; i < 3; i++) excuse(CX, 1300 + i * 120, 860, EX[i], 1, eIOC(P(lt, .6 + i * .2, 1 + i * .2)), null, 0, (i - 1) * .02); ctx.restore();
  finale(lt, ['BUT YOU PAY', 'FOR THEM', 'FOR LIFE.'], [76, 76, 110]);
}
SCENE_FN = (t) => {
  bgM(t);
  shot(t, 0, S(1), sA, .01); shot(t, S(1), S(2), sB, .01); shot(t, S(2), S(3), sC, .01); shot(t, S(3), S(4), sD, .01); shot(t, S(4), S(5), sE);
  shot(t, S(5), S(6), sF, .4); shot(t, S(6), S(7), sG); shot(t, S(7), S(8), sH); shot(t, S(8), S(9), sI); shot(t, S(9), S(10), sJ); shot(t, S(10), S(11), sK, .01);
  shot(t, S(11), S(12), sL); shot(t, S(12), S(13), sM, .01); shot(t, S(13), S(14), sN); shot(t, S(14), END + 1, sO, .4, .01);
  const e = P(t, END - 1.0, END); if (e > 0) { ctx.fillStyle = `rgba(0,0,0,${eIC(e)})`; ctx.fillRect(0, 0, W, H); }
};
window.EVENTS = { whoosh: [], boom: [] };
