// ===================== W1 — Co ty kurwa robisz? (pion, sam lektor, bez CTA) =====================
const TXT = [
  "Co ty kurwa robisz?", "Serio. Zatrzymaj się na sekundę.", "W tej chwili ktoś pakuje paczkę.", "Ktoś inny właśnie dostał przelew.",
  "A ktoś kupuje towar, który sprzeda za dziesięć razy więcej.", "Wszyscy dookoła zarabiają.", "Oprócz ciebie.", "Bo ty leżysz pod kocem i skrolujesz.",
  "Jeden sweter za dwadzieścia pięć złotych.", "Sprzedany za dwieście pięćdziesiąt.", "Trzy dziennie to ponad dwadzieścia tysięcy miesięcznie.",
  "Oni to wiedzą.", "Ty też już wiesz.", "Więc przestań pierdolić, że się nie da."];
const L = buildLines(TXT);
const S = i => L[i].s, E = i => L[i].e;
const END = E(13) + 1.6; window.DUR = END;
const SNOWSPD = t => (t > S(1) && t < S(2)) ? .15 : 1;

function sA(lt) { shake(lt, 0, .5, 22); flash(lt, 0, .25, .5); winWindow(CX + 250, 900, 260, 320, lt, .8); couch(CX - 40, 1350, 1.15, lt);
  capsWords([["CO"], ["TY"]], CX, 430, 120, lt, .06); capsWords([["K*RWA", '#FF6B8A']], CX, 570, 130, lt - .15, .06); capsWords([["ROBISZ?"]], CX, 710, 120, lt - .3, .06); }
function sB(lt) { const p = eOC(P(lt, 0, .4)); ctx.save(); ctx.globalAlpha *= p; ctx.fillStyle = WH; ctx.shadowColor = 'rgba(255,255,255,.8)'; ctx.shadowBlur = 30; RR(ctx, CX - 110, 820, 70, 260, 20); ctx.fill(); RR(ctx, CX + 40, 820, 70, 260, 20); ctx.fill(); ctx.restore();
  capsWords([["SERIO."]], CX, 470, 110, lt, .1); capsWords([["ZATRZYMAJ"], ["SIĘ."]], CX, 1300, 84, lt - .4, .1); }
function sC(lt) { mpill('● teraz', CX, 400, 1, 28, false, '#FF4D6D');
  for (let i = 0; i < 6; i++) { const c = i % 3, r = Math.floor(i / 3), t0 = .1 + i * .12, p = eOB(P(lt, t0, t0 + .4), 1.6); parcel(CX - 60 + c * 140, 1350 - r * 100 - (1 - clamp(p)) * 260, 1, clamp(p * 2), i === 5 ? PUR : WH, i === 5); }
  stick(CX - 330, 1350, 1.4, 'carry', 1, WH, lt * 3); capsWords([["KTOŚ"], ["PAKUJE"], ["PACZKĘ"]], CX, 560, 64, lt, .1); }
function sD(lt) { phone(CX, 1050, 420, 780, eOC(P(lt, 0, .3)), (w, h) => { transfer(0, -h / 2 + 110, w - 20, eOC(P(lt, .25, .55)), '+1 250 zł'); transfer(0, -h / 2 + 230, w - 20, eOC(P(lt, .7, 1)), '+480 zł'); });
  capsWords([["KTOŚ"], ["DOSTAŁ"], ["PRZELEW"]], CX, 470, 62, lt, .1); }
function sE(lt) { for (let i = 0; i < 6; i++) { const p = eOB(P(lt, i * .1, i * .1 + .4), 1.6); parcel(240 + (i % 3) * 300, 1000 + Math.floor(i / 3) * 170 - (1 - clamp(p)) * 200, 1.3, clamp(p * 2)); }
  pricePill('×10', CX, 1420, eOC(P(lt, .7, 1)), 90); capsWords([["KUPUJE"], ["TOWAR"]], CX, 470, 84, lt, .1); }
function sF(lt) { for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) { const i = r * 5 + c, x = 160 + c * 190, y = 1000 + r * 230; person(x, y, .6, eOC(P(lt, .03 * i, .03 * i + .3))); moneyUp(x, y - 170, lt + i * .37, .9, ['+' + (150 + (i * 37) % 300) + ' zł']); }
  capsWords([["WSZYSCY"], ["ZARABIAJĄ."]], CX, 470, 68, lt, .1); }
function sG(lt) { const z = eIOC(P(lt, 0, .6)); for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) { const i = r * 5 + c, x = 160 + c * 190, y = 1000 + r * 230, me = i === 7; person(x, y, .6, me ? 1 : 1 - z * .85, me ? { col: '#9a9aa6' } : {}); if (!me) moneyUp(x, y - 170, lt + i * .37, .9 * (1 - z * .8), ['+' + (150 + (i * 37) % 300) + ' zł']); }
  spotlight(160 + 2 * 190, 300, 1270, 80, 260, z); capsWords([["OPRÓCZ"], ["CIEBIE.", PURL]], CX, 470, 82, lt, .12); }
function sH(lt) { winWindow(CX + 250, 820, 300, 360, lt, 1); couch(CX - 40, 1350, 1.15, lt); capsWords([["POD"], ["KOCEM"]], CX, 420, 96, lt, .1); capsWords([["SKROLUJESZ.", PURL]], CX, 540, 84, lt - .3, .1); }
function sI(lt) { jumper(CX, 980, 1.8, eOC(P(lt, 0, .4)), { rot: Math.sin(lt * 1.6) * .05 }); pricePill('25 zł', CX, 1300, eOC(P(lt, .3, .6)), 70, false); capsWords([["SWETER"], ["ZA"], ["25"]], CX, 520, 96, lt, .1); }
function sJ(lt) { shake(lt, .1, .4, 12); jumper(330, 980, 1.1, 1); arrowLine(460, 980, 740, 980, eOC(P(lt, 0, .5)), .8, WH, -170); vtile(770, 980, 200, eOC(P(lt, .1, .4))); bigNum('250 zł', CX, 1340, 170 * lerp(1.2, 1, eOQ(P(lt, .3, .6))), eOC(P(lt, .3, .5)));
  capsWords([["SPRZEDANY"], ["ZA"]], CX, 520, 84, lt, .1); }
function sK(lt, d) { for (let k = 0; k < 3; k++) { const p = eOB(P(lt, k * .12, .3 + k * .12), 1.7); jumper(CX - 300 + k * 300, 820, .8 * clamp(p * 1.2), clamp(p * 2)); }
  const v = lerp(0, 20250, eOE(P(qlt(lt), .5, d - .3))); bigNum(gbp(v), CX, 1230, 160, eOC(P(lt, .4, .7))); tiny('miesięcznie', CX, 1330, 34, eOC(P(lt, .6, .9)), PURXL);
  footnote2('* 225 zł zysku × 3 dziennie × 30 dni', eOC(P(lt, .8, 1.2))); capsWords([["3"], ["DZIENNIE"]], CX, 470, 100, lt, .1); }
function sL(lt) { for (let i = 0; i < 5; i++) { const x = 180 + i * 180; person(x, 1150, .75, 1); checkCircle(x, 860, 34, eOC(P(lt, .1 + i * .1, .6 + i * .1))); } capsWords([["ONI"], ["TO"], ["WIEDZĄ."]], CX, 520, 86, lt, .1); }
function sM(lt) { spotlight(CX, 300, 1400, 90, 440, .6); stick(CX, 1400, 1.3, 'stand', 1); const p = eOC(P(lt, .3, .7)); ctx.save(); ctx.globalAlpha *= p; ctx.fillStyle = PURXL; ctx.shadowColor = PUR; ctx.shadowBlur = 50; ctx.beginPath(); ctx.arc(CX, 1030, 22 + 4 * Math.sin(lt * 6), 0, 6.29); ctx.fill(); ctx.restore();
  capsWords([["TY"], ["TEŻ"]], CX, 450, 110, lt, .1); capsWords([["JUŻ"], ["WIESZ.", PURL]], CX, 580, 110, lt - .3, .1); }
function sN(lt) { shake(lt, 0, .4, 14); const p = eIOC(P(lt, 1.2, 1.6));
  capsWords([["PRZESTAŃ"]], CX, 640, 110, lt, .06); capsWords([["P*ERDOLIĆ,", '#FF6B8A']], CX, 780, 92, lt - .15, .06); capsWords([["ŻE"], ["SIĘ"], ["NIE"], ["DA."]], CX, 930, 104, lt - .35, .06);
  if (p > 0) { ctx.save(); ctx.strokeStyle = '#FF6B8A'; ctx.lineWidth = 12; ctx.lineCap = 'round'; ctx.shadowColor = '#FF6B8A'; ctx.shadowBlur = 20; ctx.beginPath(); ctx.moveTo(CX - 60, 895); ctx.lineTo(CX - 60 + 380 * p, 895); ctx.stroke(); ctx.restore(); }
  stairsLine(CX - 330, 1500, 170, 100, 4, eOC(P(lt, .4, .8)), 1, PUR); }
SCENE_FN = (t) => {
  bgM(t); snow(t, 55, .55, SNOWSPD(t));
  shot(t, 0, S(1), sA, .01, .15); shot(t, S(1), S(2), sB, .12, .15); shot(t, S(2), S(3), sC, .12, .15); shot(t, S(3), S(4), sD, .12, .15); shot(t, S(4), S(5), sE, .12, .15); shot(t, S(5), S(6), sF, .12, .01);
  shot(t, S(6), S(7), sG, .01, .15); shot(t, S(7), S(8), sH, .12, .15); shot(t, S(8), S(9), sI, .12, .15); shot(t, S(9), S(10), sJ, .01, .15); shot(t, S(10), S(11), sK, .12, .15); shot(t, S(11), S(12), sL, .12, .15);
  shot(t, S(12), S(13), sM, .12, .15); shot(t, S(13), END + 1, sN, .01, .01);
  const e = P(t, END - .7, END); if (e > 0) { ctx.fillStyle = `rgba(0,0,0,${eIC(e)})`; ctx.fillRect(0, 0, W, H); }
};
window.EVENTS = { whoosh: [], boom: [] };
