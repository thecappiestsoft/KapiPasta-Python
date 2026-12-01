/* ===== Teacher panel ===== */
let T = Object.assign({ pin: null, students: {}, gcfg: null, unl: [], fail: 0, lockUntil: 0 }, lsGet(LST) || {});
const TV = { auth: false, sort: 'xp', dir: -1, filter: '', msg: '', scope: 'all', ver: {}, mustChange: false };
const scopeG = s => TV.scope === 'all' ? s.g : s.chs[+TV.scope];
const tsave = () => lsSet(LST, T);
function openTeacher() { V.view = 'teacher'; V.drawer = false; render(); scrollTop(); }

/* ----- PIN: PBKDF2-SHA256, 250 000 iterations, random salt; lock after 5 wrong attempts ----- */
const PIN_IT = 250000;
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
async function pbkdf2(pin, salt, it) {
  if (window.crypto && crypto.subtle) {
    const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(pin), 'PBKDF2', false, ['deriveBits']);
    return hex(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: new TextEncoder().encode(salt), iterations: it }, k, 256));
  }
  let h = salt + pin; for (let i = 0; i < 20000; i++) h = fnv(h + i) + fnv(i + h);   // fallback without WebCrypto
  return h;
}
async function makePin(pin) { const salt = hex(crypto.getRandomValues(new Uint8Array(16))); return { salt, it: PIN_IT, hash: await pbkdf2(pin, salt, PIN_IT) }; }
async function checkPin(pin) {
  if (typeof T.pin === 'string') return fnv(SALT + 'pin' + pin) + fnv(pin + SALT) === T.pin;   // old format (before INF.04 update)
  return T.pin && await pbkdf2(pin, T.pin.salt, T.pin.it) === T.pin.hash;
}

/* ----- student statistics ----- */
function stuDone(o) { const d = {}; for (const id in o.done) { const r = o.done[id]; d[id] = { ok: r[0], first: r[1], tries: r[2], rv: r[3] || 0 }; } return d; }
const chapTasksOf = (C, st) => C.flatMap(ch => chapTasks(ch, st));
function maxXp(st) { const ts = chapTasksOf(course(), st); return ts.reduce((a, t) => a + BASE[t.t] + (t.l - 1) * 5 + 5, 0) + Math.floor(ts.length / 5) * 10; }
function stuStats(o) {
  const C = course(), done = stuDone(o), st = o.stage || 1;
  const all = chapTasksOf(C, st);
  const g = gradeOf(done, all, true);
  const chs = C.map(ch => gradeOf(done, chapTasks(ch, st), true));
  let att = 0; for (const id in o.done) if (o.done[id][2] > 0) att++;
  return { n: g.n, d: g.ok, p: g.p, acc: g.ok ? g.first / g.ok : 0, g, chs, lv: levelOf(o.xp).lv, att, time: timeOf(o.time, all), away: o.away || { n: 0, sec: 0 }, appSec: (o.appt || [])[0] || 0, ...clipStats(o), done };
}
/* ----- integrity: what the panel can check in a progress file ----- */
function integrity(k, o) {
  const C = course(), ids = {}, issues = [];
  C.forEach(ch => ch.lessons.forEach(L => L.tasks.forEach(t => ids[t.id] = t)));
  const mx = maxXp(3);
  if (o.xp > mx) issues.push(tr('tXpOver', { xp: o.xp, max: mx }));
  const unknown = Object.keys(o.done || {}).filter(id => !ids[id]).length;
  if (unknown) issues.push(tr('tUnknown', { n: unknown }));
  if ((o.v || 1) >= 2) {
    const miss = Object.keys(o.done).filter(id => ids[id] && ids[id].t === 'code' && o.done[id][0] && !(o.proof || {})[id] && !o.done[id][3]).length;
    if (miss) issues.push(tr('tVerMiss', { n: miss }));
  }
  const v = TV.ver[k];
  if (v && v.bad.length) issues.push(tr('tVerBad', { n: v.bad.length }));
  return { issues, v };
}
function integrityCell(k, o) {
  const { issues, v } = integrity(k, o);
  const vtxt = v ? tr('tVerOk', { n: v.ok }) : tr('tNoVer');
  return issues.length ? `<span class="chip" style="color:var(--bad)" title="${esc(issues.join('\n') + '\n' + vtxt)}">⚠️ ${issues.length}</span>` : `<span class="chip" style="color:var(--ok)" title="${esc(vtxt)}">${v ? '✅' : '🛡️'}</span>`;
}
/* ----- learning outcomes (INF.04) ----- */
const OUTCOMES = { start: ['o1'], dane: ['o1'], warunki: ['o2'], petle: ['o2'], teksty: ['o3'], kolekcje: ['o3'], funkcje: ['o4'], rozsz: ['o4', 'o5'], algorytmy: ['o6', 'o8'], oop: ['o7'], testy: ['o8'], struktury: ['o6', 'o3'] };
function outcomesOf(list) {
  const C = course(), res = {};
  for (const key of ['o1', 'o2', 'o3', 'o4', 'o5', 'o6', 'o7', 'o8']) {
    const chs = C.map((ch, i) => [ch, i]).filter(([ch]) => (OUTCOMES[ch.id] || []).includes(key));
    if (!chs.length || !list.length) continue;
    const v = list.reduce((a, x) => a + chs.reduce((b, [ch, i]) => b + x.s.chs[i].p, 0) / chs.length, 0) / list.length;
    res[key] = { v, chs: chs.map(([ch]) => chName(ch)) };
  }
  return res;
}
function heatColor(p) { if (p <= 0) return 'var(--line)'; const h = Math.round(p * 120); return `hsl(${h} 65% 45%)`; }

function pinView(title, act, extra = '') {
  const wait = Math.ceil((T.lockUntil - Date.now()) / 1000);
  return `<div class="doc"><div class="crumb"># teacher.py</div><div class="hero">${capy({ size: 120, mood: 'think' })}<div><h1>🧑‍🏫 ${tr('teacher')}</h1><p class="muted">${title}</p></div></div>
<div class="readme" style="max-width:380px">${extra}<input class="inp" id="tpin" type="password" inputmode="numeric" maxlength="20" placeholder="••••••" ${wait > 0 ? 'disabled' : ''}><div class="row-btns"><button class="btn pri" data-act="${act}" ${wait > 0 ? 'disabled' : ''}>${act === 'tlogin' ? tr('tEnter') : tr('save')}</button></div>${wait > 0 ? `<div class="pybox e">${tr('tPinWait', { s: wait })}</div>` : TV.msg ? `<div class="pybox e">${TV.msg}</div>` : ''}</div></div>`;
}
function cfgSection() {
  const c = normCfg(T.gcfg), unl = T.unl || [], code = makeUnlockCode(unl, T.gcfg), link = location.href.split('#')[0] + '#unlock-' + code.toLowerCase();
  const isDef = JSON.stringify(c.th) === JSON.stringify(GDEF.th) && c.rv === GDEF.rv;
  return `<details class="readme" ${TV.cfgOpen ? 'open' : ''}><summary><b>⚙️ ${tr('tCfg')}</b> <span class="muted">${c.th.join(' / ')}% · ${tr('rvShort')} ${c.rv} · 🔓 ${unl.length}</span></summary>
<h3>📝 ${tr('tGrades')}</h3><p class="muted">${tr('tGradesD')}</p>
<div class="cfggrid">${[2, 3, 4, 5, 6].map((g, i) => `<label>${gradeChip({ grade: g, started: true })} ${tr('gname' + g)} ${tr('from')}<input class="inp" type="number" min="1" max="100" id="tth${i}" value="${c.th[i]}"> %</label>`).join('')}</div>
<label class="lbl">${tr('rvLabel')}</label><select class="inp" id="trv">${[[0.5, 'rvHalf'], [0, 'rvZero'], [1, 'rvOne']].map(([v, k]) => `<option value="${v}" ${c.rv === v ? 'selected' : ''}>${tr(k)}</option>`).join('')}</select>
<h3 style="margin-top:14px">🔓 ${tr('tUnlock')}</h3><p class="muted" style="font-size:12.5px;margin:0 0 6px">${tr('tUnlockD')}</p>
<div class="cfggrid">${course().slice(1).map(ch => `<label><input type="checkbox" class="tun" value="${ch.id}" ${unl.includes(ch.id) ? 'checked' : ''}> ${ch.icon[S.theme]} ${esc(chName(ch))}</label>`).join('')}</div>
<div class="row-btns"><button class="btn pri" data-act="tcfgsave">${tr('tCfgSave')}</button><button class="btn ghost" data-act="tcfgdef">${tr('tGradesReset')}</button></div>
<div class="unlbox"><b>${tr('tUnlockCode')}:</b> <code class="big-code" id="tcode">${esc(code)}</code> <button class="btn sm" data-act="copy" data-src="tcode">📋</button><br>
<b>${tr('tUnlockLink')}:</b> <span class="codeout" id="tlink" style="display:inline-block;max-width:100%">${esc(link)}</span> <button class="btn sm" data-act="copy" data-src="tlink">📋</button>
<p class="muted" style="font-size:12.5px">${unl.length ? '' : tr('tUnlockPick') + ' '}${isDef ? '' : tr('tUnlockGrades')}</p></div>
${gradeLegend(c, 1)}${gradeLegend(c, 2)}${gradeLegend(c, 3)}</details>`;
}
function teacherView() {
  if (!T.pin) return pinView(tr('tPinSet'), 'tsetpin');
  if (!TV.auth) return pinView(tr('tPin'), 'tlogin');
  if (TV.mustChange) return pinView(tr('tPinNew'), 'tsetpin');
  const C = course();
  let list = Object.entries(T.students).map(([k, o]) => ({ k, o, s: stuStats(o) }));
  const classes = [...new Set(list.map(x => x.o.cls || '—'))].sort();
  if (TV.filter) list = list.filter(x => (x.o.cls || '—') === TV.filter);
  const key = { grade: x => scopeG(x.s).grade * 10 + scopeG(x.s).p, time: x => x.s.time, app: x => x.s.appSec, away: x => x.s.away.n, clip: x => x.s.clipAP * 1e4 + x.s.clipAC, rc: x => x.s.rcA, name: x => (x.o.name || '').toLowerCase(), cls: x => x.o.cls || '', stage: x => x.o.stage, lv: x => x.o.xp, xp: x => x.o.xp, prog: x => x.s.p, acc: x => x.s.acc, last: x => x.o.ts, int: x => integrity(x.k, x.o).issues.length }[TV.sort] || (x => x.o.xp);
  list.sort((a, b) => (key(a) > key(b) ? 1 : key(a) < key(b) ? -1 : 0) * TV.dir);
  const avg = f => list.length ? list.reduce((a, x) => a + f(x), 0) / list.length : 0;
  const th = (k, n) => `<th data-act="tsort" data-a="${k}">${n}${TV.sort === k ? (TV.dir < 0 ? ' ▼' : ' ▲') : ''}</th>`;
  const agg = {};
  list.forEach(({ o }) => { for (const id in o.done) { const r = o.done[id]; if (!r[2] && !r[0]) continue; const a = agg[id] || (agg[id] = { att: 0, fail: 0, time: 0, away: 0 }); a.att++; if (!r[1]) a.fail++; a.time += (o.time || {})[id] || 0; a.away += ((o.awayT || {})[id] || { n: 0 }).n; } });
  const tinfo = {}; C.forEach((ch, ci) => ch.lessons.forEach((L, li) => L.tasks.forEach(t => tinfo[t.id] = { t, L, ci, li })));
  const hard = Object.entries(agg).filter(([id, a]) => a.fail > 0 && tinfo[id]).sort((a, b) => b[1].fail / b[1].att - a[1].fail / a[1].att || b[1].fail - a[1].fail).slice(0, 10);
  const strip = s => s.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  const outs = outcomesOf(list);
  return `<div class="doc" style="max-width:1150px"><div class="crumb"># teacher.py</div>
<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><h1 style="flex:1">🧑‍🏫 ${tr('teacher')}</h1><button class="btn sm" data-act="tverify" ${TV.verifying ? 'disabled' : ''}>🧪 ${TV.verifying ? tr('checking') : tr('tVerify')}</button><button class="btn sm" data-act="tcsv">${tr('tCsv')}</button><button class="btn sm ghost" data-act="tclear" style="color:var(--bad)">🗑️ ${tr('tClear')}</button><button class="btn sm ghost" data-act="tlogout">🔒 ${tr('tLogout')}</button></div>
${cfgSection()}
<div class="readme"><h3>📥 ${tr('tImport')}</h3><p class="muted">${tr('tImportD')}</p>
<div class="drop" id="tdrop"><input type="file" id="tfile" accept=".txt,.kapi,text/plain" multiple hidden><button class="btn pri" data-act="pickfile" data-a="tfile">${tr('pickFile')}</button></div>
<textarea class="inp" id="tpaste" placeholder="${tr('pasteCode')}" style="margin-top:8px"></textarea><div class="row-btns"><button class="btn" data-act="tpaste">${tr('load')}</button>${TV.msg ? `<span class="chip acc">${TV.msg}</span>` : ''}</div></div>
${Object.keys(T.students).length ? `
<div class="statgrid"><div class="stat"><div class="l">👩‍🎓 ${tr('tStudents')}</div><div class="v">${list.length}</div></div><div class="stat"><div class="l">💎 ${tr('tAvgXp')}</div><div class="v">${Math.round(avg(x => x.o.xp))}</div></div>
<div class="stat"><div class="l">📈 ${tr('tAvgProg')}</div><div class="v">${Math.round(avg(x => x.s.p) * 100)}%</div></div><div class="stat"><div class="l">🎯 ${tr('tAcc')}</div><div class="v">${Math.round(avg(x => x.s.acc) * 100)}%</div></div><div class="stat"><div class="l">📝 ${tr('tGrade')}</div><div class="v">${avg(x => scopeG(x.s).grade).toFixed(2)}</div></div><div class="stat"><div class="l">⏱ ${tr('tAvgTime')}</div><div class="v">${fmtTime(avg(x => x.s.time))}</div></div><div class="stat" title="${esc(tr('tAwayTip'))}"><div class="l">👀 ${tr('tAvgAway')}</div><div class="v">${avg(x => x.s.away.n).toFixed(1)}</div></div></div>
<p class="muted" style="font-size:12.5px">ℹ️ ${tr('tGradeInfo')}</p>
<div class="row-btns" style="align-items:center"><span class="muted">📝 ${tr('tScope')}:</span><select class="inp" id="tscope" style="width:auto"><option value="all" ${TV.scope === 'all' ? 'selected' : ''}>${tr('tScopeAll')}</option>${C.map((ch, i) => `<option value="${i}" ${TV.scope === String(i) ? 'selected' : ''}>${i + 1}. ${esc(chName(ch))}</option>`).join('')}</select><span class="muted">${tr('tFilter')}:</span><select class="inp" id="tfilter" style="width:auto">${['', ...classes].map(c => `<option value="${esc(c)}" ${TV.filter === c ? 'selected' : ''}>${c ? esc(c) : tr('tAll')}</option>`).join('')}</select></div>
<div class="tscroll"><table class="tbl"><thead><tr>${th('name', tr('tName'))}${th('cls', tr('tClass'))}${th('stage', tr('tStage'))}${th('lv', tr('tLevel'))}${th('xp', 'XP')}${th('prog', tr('tProg'))}${th('acc', tr('tAcc'))}${th('grade', tr('tGrade'))}${th('app', '🕒')}${th('time', '⏱')}${th('away', '👀')}${th('clip', '📋')}${th('rc', '🖱️')}${th('int', '🛡️')}<th>${tr('tChapters')}</th>${th('last', tr('tLast'))}<th></th></tr></thead><tbody>
${list.map(({ k, o, s }) => `<tr><td><b>${esc(o.name)}</b></td><td>${esc(o.cls || '—')}</td><td>${['🌱', '🚀', '🏆'][o.stage - 1]}</td><td>${s.lv}</td><td>${o.xp}</td><td><div class="pbar" style="width:70px;display:inline-block;vertical-align:middle"><i style="width:${Math.round(s.p * 100)}%"></i></div> ${Math.round(s.p * 100)}%</td><td>${Math.round(s.acc * 100)}%</td><td>${scopeG(s).started ? starsHtml(scopeG(s)) + gradeChip(scopeG(s)) : '–'}</td><td title="${esc(tr('appTime'))}">${s.appSec ? fmtTime(s.appSec) : '–'}</td><td>${fmtTime(s.time)}</td><td title="${esc(tr('tAwayTip'))}">${s.away.n ? `<b style="color:${s.away.n > 5 ? 'var(--bad)' : 'inherit'}">${s.away.n}</b> <small class="muted">(${fmtTime(s.away.sec)})</small>` : '0'}</td>${clipCell(s)}${rcCell(s)}<td>${integrityCell(k, o)}</td>
<td>${s.chs.map((g, i) => `<span class="heat ${g.started ? 'g' + g.grade : ''}" style="${g.started ? '' : 'background:var(--line)'}" title="${esc(chName(C[i]))}: ${Math.round(g.p * 100)}%${g.started ? ' → ' + g.grade : ''}">${g.started ? g.grade : i + 1}</span>`).join(' ')}</td><td>${new Date(o.ts).toLocaleDateString()}</td><td><button class="btn sm" data-act="tdet" data-a="${esc(k)}">${tr('tDetails')}</button> <button class="btn sm ghost" data-act="tdel" data-a="${esc(k)}">✕</button></td></tr>`).join('')}
</tbody></table></div>
<p class="muted" style="font-size:12px">🛡️ ${tr('tIntegrity')}: ${tr('tIntD')}</p>
<h2 style="margin-top:20px">🎓 ${tr('tSkills')}</h2><p class="muted">${tr('tSkillsD')}</p>
<div class="skills">${Object.entries(outs).map(([kk, x]) => `<div class="skill"><div><b>${tr('out_' + kk)}</b><br><small class="muted">${x.chs.map(esc).join(', ')}</small></div><div class="pbar"><i style="width:${Math.round(x.v * 100)}%;background:${heatColor(x.v)}"></i></div><b>${Math.round(x.v * 100)}%</b></div>`).join('')}</div>
<h2 style="margin-top:20px">🔥 ${tr('tHard')}</h2><p class="muted">${tr('tHardD')}</p>
${hard.length ? `<div class="projlist">${hard.map(([id, a]) => { const I = tinfo[id]; return `<div class="proj" style="cursor:default"><span class="pi" style="background:${heatColor(1 - a.fail / a.att)}">${{ quiz: '❓', fill: '✍️', bug: '🐞', code: '💻' }[I.t.t]}</span><span style="flex:1;min-width:0"><span class="pn">${esc(strip(I.t.q)).slice(0, 110)}</span><br><span class="pp">${I.ci + 1}.${I.li + 1} ${esc(I.L.title)} · ${tr('tFails', { n: a.fail + '/' + a.att })} · ⏱ ${tr('tAvgTime')} ${fmtTime(a.time / a.att)}${a.away ? ' · 👀 ' + a.away : ''}</span></span></div>`; }).join('')}</div>` : `<p class="muted">${tr('tNone')}</p>`}
` : `<div class="readme">${capy({ size: 90, mood: 'think' })}<p>${tr('tEmpty')}</p></div>`}</div>`;
}
function studentDetails(k) {
  const o = T.students[k]; if (!o) return; const C = course(); const s = stuStats(o); const st = o.stage || 1;
  const sumAway = ts => ts.reduce((a, t) => { const w = (o.awayT || {})[t.id]; return w ? { n: a.n + w.n, sec: a.sec + w.sec } : a; }, { n: 0, sec: 0 });
  const rows = []; C.forEach((ch, ci) => ch.lessons.forEach((L, li) => { const ts = tasksFor(L, st); const g = gradeOf(s.done, ts); const tries = ts.reduce((a, t) => a + (s.done[t.id] ? s.done[t.id].tries : 0), 0); const aw = o.awayT ? sumAway(ts) : ((o.awayL || {})[L.id] || { n: 0, sec: 0 }); rows.push({ ci, li, L, g, tries, time: timeOf(o.time, ts), aw }); }));
  const weak = rows.filter(r => r.g.started && r.g.grade <= 3).map(r => `${r.ci + 1}.${r.li + 1} ${esc(r.L.title)} ${gradeChip(r.g)}`);
  const { issues, v } = integrity(k, o);
  modal(`<div class="mh">👩‍🎓 ${esc(o.name)} ${o.cls ? '· ' + esc(o.cls) : ''} · ${['🌱', '🚀', '🏆'][st - 1]} ${tr('st' + st)}<button class="btn sm ghost" data-act="close">✕</button></div><div class="mb">
<div class="statgrid">${clipTile(s)}${rcTile(s)}<div class="stat"><div class="l">📝 ${tr('tGrade')}</div><div class="v">${s.g.started ? gradeChip(s.g) + ' ' + starsHtml(s.g) : '–'}</div></div><div class="stat"><div class="l">⭐ ${tr('level')}</div><div class="v">${s.lv}</div></div><div class="stat"><div class="l">💎 XP</div><div class="v">${o.xp}</div></div><div class="stat"><div class="l">✅ ${tr('tasksDone')}</div><div class="v">${s.d}/${s.n}</div></div><div class="stat"><div class="l">🎯 ${tr('accuracy')}</div><div class="v">${Math.round(s.acc * 100)}%</div></div><div class="stat"><div class="l">⏱ ${tr('tTime')}</div><div class="v">${fmtTime(s.time)}</div></div><div class="stat"><div class="l">👀 ${tr('tAway')}</div><div class="v">${s.away.n} <small>(${fmtTime(s.away.sec)})</small></div></div><div class="stat"><div class="l">🔥 ${tr('streak')}</div><div class="v">${o.streak || 0}</div></div></div>
<h3 style="margin-top:14px">🛡️ ${tr('tIntegrity')}</h3><p>${issues.length ? issues.map(esc).join('<br>') : '✅'} <span class="muted">· ${v ? tr('tVerOk', { n: v.ok }) : tr('tNoVer')}</span></p>
<h3>📌 ${tr('tWeak')}</h3><p>${weak.length ? weak.join('<br>') : tr('tNone')}</p>
<div class="tscroll"><table class="tbl"><thead><tr><th>#</th><th>${W().les}</th><th>✅</th><th>🎯</th><th>↻</th><th>⭐</th><th>${tr('tGrade')}</th><th>⏱</th><th>👀</th><th title="${esc(tr('tClip'))}">📋</th></tr></thead><tbody>${rows.map(r => `<tr><td>${r.ci + 1}.${r.li + 1}</td><td>${esc(r.L.title)}</td><td>${r.g.ok}/${r.g.n}</td><td>${r.g.ok ? Math.round(r.g.first / r.g.ok * 100) + '%' : '—'}</td><td>${r.tries}</td><td>${r.g.started ? starsHtml(r.g) : '–'}</td><td>${gradeChip(r.g) || '–'}</td><td>${r.time ? fmtTime(r.time) : '–'}</td><td>${r.aw && r.aw.n ? `${r.aw.n} (${fmtTime(r.aw.sec)})` : '–'}</td><td>${clipLes(o, r.L)}</td></tr>`).join('')}</tbody></table></div></div>`, 'wide');
}
/* ----- "Check solutions": re-run every submitted solution in the browser's Python ----- */
async function verifyAll() {
  const C = course(), ids = {};
  C.forEach(ch => ch.lessons.forEach(L => L.tasks.forEach(t => ids[t.id] = t)));
  TV.verifying = true; renderMain();
  try { await Py.init(); } catch (e) { TV.verifying = false; toast('⚠️ ' + tr('pyFail')); renderMain(); return; }
  for (const [k, o] of Object.entries(T.students)) {
    const r = { ok: 0, bad: [] };
    for (const [id, code] of Object.entries(o.proof || {})) {
      const t = ids[id]; if (!t || t.t !== 'code') continue;
      let pass = true;
      for (const tc of (t.tests.length ? t.tests : [{ i: '', o: null }])) {
        const x = await Py.run(code, tc.i, t.setup || '', t.check || '', null, true);
        if (x.err || x.checkfail || (tc.o !== null && norm(x.out) !== norm(tc.o))) { pass = false; break; }
      }
      if (pass) r.ok++; else r.bad.push(id);
    }
    TV.ver[k] = r;
  }
  TV.verifying = false; toast('🧪 ' + tr('tVerDone')); renderMain();
}
async function addStudentCodes(texts) {
  let ok = 0, bad = 0;
  for (const tx of texts) {
    const parts = tx.match(/PYKAPI1\.[pz]\.[0-9a-f]{8}\.[A-Za-z0-9_\-\s]+?(?=PYKAPI1\.|$)/g) || [];
    if (!parts.length) { if (tx.trim()) bad++; continue; }
    for (const p of parts) {
      try { const o = await decodeProgress(p); if (o.kind === 'cfg') throw 0; const k = (o.name || '?') + '|' + (o.cls || '') + '|' + (o.created || 0); const old = T.students[k]; if (!old || old.ts <= o.ts) { T.students[k] = o; delete TV.ver[k]; } ok++; } catch (e) { bad++; }
    }
  }
  tsave(); TV.msg = tr('tAdded', { n: ok }) + (bad ? ' · ' + tr('tErrors', { n: bad }) : ''); if (ok) beep('ok'); else if (bad) beep('bad');
  renderMain();
}
async function teacherFiles(files) { const texts = []; for (const f of files) texts.push(await f.text()); addStudentCodes(texts); }
function csvExport() {
  const C = course(); const rows = [['name', 'class', 'stage', 'tasks_per_lesson', 'grade', 'stars', 'perfect', 'tasks_done', 'tasks_total', 'progress_%', 'first_try_%', 'app_min', 'time_min', 'left_app_count', 'left_app_min', 'copy_total', 'paste_total', 'copy_in_tasks', 'paste_in_tasks', 'right_click_total', 'right_click_in_tasks', 'level', 'xp', 'streak', 'badges', 'integrity_issues', 'verified_ok', 'verified_bad', 'last_export', ...C.map((ch, i) => `ch${i + 1}_grade`), ...C.map((ch, i) => `ch${i + 1}_%`)]];
  Object.entries(T.students).forEach(([k, o]) => { const s = stuStats(o); const I = integrity(k, o); rows.push([o.name, o.cls || '', o.stage, TPL_N[(o.stage || 1) - 1], s.g.started ? s.g.grade : '', s.g.stars, s.g.flawless ? 1 : 0, s.d, s.n, Math.round(s.p * 100), Math.round(s.acc * 100), Math.round(s.appSec / 60), Math.round(s.time / 60), s.away.n, Math.round(s.away.sec / 60), s.clipAC, s.clipAP, s.clipC, s.clipP, s.rcA, s.rcT, s.lv, o.xp, o.streak || 0, (o.badges || []).length, I.issues.length, I.v ? I.v.ok : '', I.v ? I.v.bad.length : '', new Date(o.ts).toISOString().slice(0, 10), ...s.chs.map(g => g.started ? g.grade : ''), ...s.chs.map(g => Math.round(g.p * 100))]); });
  return '﻿' + rows.map(r => r.map(v => /[;"\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : v).join(';')).join('\n');
}
async function teacherAct(act, a, el) {
  switch (act) {
    case 'tsetpin': {
      const p = document.getElementById('tpin').value.trim();
      if (!/^\d{6,20}$/.test(p)) { TV.msg = tr('tPinSet'); renderMain(); return; }
      T.pin = await makePin(p); T.fail = 0; T.lockUntil = 0; tsave(); TV.auth = true; TV.mustChange = false; TV.msg = ''; render(); break; }
    case 'tlogin': {
      if (Date.now() < T.lockUntil) { renderMain(); return; }
      const p = document.getElementById('tpin').value.trim();
      if (await checkPin(p)) { TV.auth = true; TV.msg = ''; T.fail = 0; if (typeof T.pin === 'string') TV.mustChange = true; beep('ok'); }
      else { T.fail = (T.fail || 0) + 1; TV.msg = tr('tPinBad'); if (T.fail >= 5) T.lockUntil = Date.now() + 30000 * 2 ** Math.min(T.fail - 5, 5); beep('bad'); }
      tsave(); renderMain();
      if (Date.now() < T.lockUntil) setTimeout(() => { if (V.view === 'teacher' && !TV.auth) renderMain(); }, T.lockUntil - Date.now() + 200);
      break; }
    case 'tlogout': TV.auth = false; TV.msg = ''; renderMain(); break;
    case 'tcfgsave': {
      const th = [0, 1, 2, 3, 4].map(i => Math.round(+document.getElementById('tth' + i).value));
      if (!th.every((x, i) => x >= 1 && x <= 100 && (i === 0 || x > th[i - 1]))) { toast('⚠️ ' + tr('tGradesBad')); return; }
      T.gcfg = { th, rv: +document.getElementById('trv').value }; T.unl = [...document.querySelectorAll('.tun:checked')].map(x => x.value);
      tsave(); TV.cfgOpen = true; toast('✔ ' + tr('saved2')); renderMain(); break; }
    case 'tcfgdef': T.gcfg = null; tsave(); TV.cfgOpen = true; renderMain(); break;
    case 'tverify': verifyAll(); break;
    case 'tsort': if (TV.sort === a) TV.dir *= -1; else { TV.sort = a; TV.dir = -1; } renderMain(); break;
    case 'tdet': studentDetails(a); break;
    case 'tdel': delete T.students[a]; tsave(); renderMain(); break;
    case 'tclear': confirmBox(tr('tClearQ'), () => { T.students = {}; TV.ver = {}; tsave(); renderMain(); }); break;
    case 'tpaste': addStudentCodes([document.getElementById('tpaste').value]); break;
    case 'tcsv': {
      const csv = csvExport();
      if (canSave()) { try { await saveFile(`kapipasta-klasa-${todayStr()}.csv`, csv, 'text/csv'); toast('✔ ' + tr('saved')); return; } catch (e) { if (e && e.code === 'declined') return; } }
      modal(`<div class="mh">${tr('tCsv')}<button class="btn sm ghost" data-act="close">✕</button></div><div class="mb"><p class="muted">${tr('dlNo')}</p><div class="codeout" id="csvout" style="white-space:pre;max-height:300px">${esc(csv)}</div><div class="row-btns"><button class="btn pri" data-act="copy" data-src="csvout">${tr('copyCode')}</button></div></div>`);
      break; }
  }
}
document.addEventListener('change', e => { if (e.target.id === 'tfilter') { TV.filter = e.target.value; renderMain(); } if (e.target.id === 'tscope') { TV.scope = e.target.value; renderMain(); } });
document.addEventListener('dragover', e => { const d = e.target.closest && e.target.closest('#tdrop'); if (d) { e.preventDefault(); d.classList.add('over'); } });
document.addEventListener('dragleave', e => { const d = e.target.closest && e.target.closest('#tdrop'); if (d) d.classList.remove('over'); });
document.addEventListener('drop', e => { const d = e.target.closest && e.target.closest('#tdrop'); if (d) { e.preventDefault(); d.classList.remove('over'); teacherFiles(e.dataTransfer.files); } });

/* copy / paste during tasks (o.clip: { taskId: [copies, pastes] }) */
function clipStats(o) { let clipC = 0, clipP = 0; for (const id in (o.clip || {})) { clipC += o.clip[id][0] || 0; clipP += o.clip[id][1] || 0; } const A = o.clipA || []; let rcT = 0; for (const id in (o.rc || {})) rcT += o.rc[id] || 0; return { clipC, clipP, clipAC: A[0] || 0, clipAP: A[1] || 0, rcA: o.rcA || 0, rcT }; }
const clipTxt = (c, p) => (c || p) ? `${c} / ${p ? `<b style="color:var(--bad)">${p}</b>` : 0}` : '0';
const clipBoth = s => clipTxt(s.clipAC, s.clipAP) + (s.clipC || s.clipP ? ` <small class="muted">(${clipTxt(s.clipC, s.clipP)})</small>` : '');
const clipCell = s => `<td title="${esc(tr('tClip'))}">${clipBoth(s)}</td>`;
const clipTile = s => `<div class="stat" title="${esc(tr('tClip'))}"><div class="l">📋 ${tr('clipCnt')}</div><div class="v">${clipBoth(s)}</div></div>`;
function clipLes(o, L) { let c = 0, p = 0; L.tasks.forEach(t => { const a = (o.clip || {})[t.id]; if (a) { c += a[0] || 0; p += a[1] || 0; } }); return (c || p) ? clipTxt(c, p) : ''; }
const rcBoth = s => `${s.rcA || 0}` + (s.rcT ? ` <small class="muted">(${s.rcT})</small>` : '');
const rcCell = s => `<td title="${esc(tr('tRc'))}">${rcBoth(s)}</td>`;
const rcTile = s => `<div class="stat" title="${esc(tr('tRc'))}"><div class="l">🖱️ ${tr('rcCnt')}</div><div class="v">${rcBoth(s)}</div></div>`;
