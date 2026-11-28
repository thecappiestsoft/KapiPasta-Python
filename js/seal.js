/* ===== Answer seal =====
   tools/build.py removes answers from js/data/course.js:
     quiz: ah = H(id|correct option)   fill: ansh = H(id|blank|answer)   bug: lh = H(id|line)
     x = obfuscated {why, a | ans | line, fix | sol} – unsealed only after answering (or "show solution").
   This is obfuscation, not encryption: the key is in the page (see README → Bezpieczeństwo). */
const SEAL = 'KapiPasta-Python/seal#2026';   // must match tools/build.py
function sealFnv(s) { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h; }
const sealH = s => sealFnv(SEAL + s).toString(16).padStart(8, '0') + sealFnv(s + SEAL).toString(16).padStart(8, '0');
const sealNrm = s => (s || '').replace(/\s+/g, '').replace(/'/g, '"');
function unseal(t) {
  if (t._x) return t._x;
  try {
    const raw = atob(t.x), key = new TextEncoder().encode(SEAL + t.id), out = new Uint8Array(raw.length);
    for (let i = 0; i < raw.length; i++) out[i] = raw.charCodeAt(i) ^ key[i % key.length] ^ ((i * 31) & 255);
    t._x = JSON.parse(new TextDecoder().decode(out));
  } catch (e) { t._x = {}; }
  return t._x;
}
const isQuizRight = (t, opt) => sealH(t.id + '|' + opt) === t.ah;
const isBlankRight = (t, i, v) => (t.ansh[i] || []).includes(sealH(`${t.id}|${i}|${sealNrm(v)}`));
const isLineRight = (t, n) => sealH(`${t.id}|${n}`) === t.lh;
