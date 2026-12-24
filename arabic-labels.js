// Arabic on Cesium labels. Cesium draws a label one glyph at a time, left to right: Arabic letters come out
// unjoined (isolated forms) and in reverse order. On the Arabic page, every label's text is first shaped
// (each letter turned into its joined presentation form: initial, medial, final or isolated, and lam-alef
// ligatures) and then laid out right to left (runs of Latin letters and numbers keep their own order).
// Short vowel marks are dropped: drawn as glyphs of their own they would sit beside their letters.
(function(){
'use strict';
// Letter: [isolated, final, initial, medial] (U+FExx). Two forms: joins only the letter before it.
var F = {
  0x621:[0xFE80], 0x622:[0xFE81,0xFE82], 0x623:[0xFE83,0xFE84], 0x624:[0xFE85,0xFE86], 0x625:[0xFE87,0xFE88],
  0x626:[0xFE89,0xFE8A,0xFE8B,0xFE8C], 0x627:[0xFE8D,0xFE8E], 0x628:[0xFE8F,0xFE90,0xFE91,0xFE92], 0x629:[0xFE93,0xFE94],
  0x62A:[0xFE95,0xFE96,0xFE97,0xFE98], 0x62B:[0xFE99,0xFE9A,0xFE9B,0xFE9C], 0x62C:[0xFE9D,0xFE9E,0xFE9F,0xFEA0],
  0x62D:[0xFEA1,0xFEA2,0xFEA3,0xFEA4], 0x62E:[0xFEA5,0xFEA6,0xFEA7,0xFEA8], 0x62F:[0xFEA9,0xFEAA], 0x630:[0xFEAB,0xFEAC],
  0x631:[0xFEAD,0xFEAE], 0x632:[0xFEAF,0xFEB0], 0x633:[0xFEB1,0xFEB2,0xFEB3,0xFEB4], 0x634:[0xFEB5,0xFEB6,0xFEB7,0xFEB8],
  0x635:[0xFEB9,0xFEBA,0xFEBB,0xFEBC], 0x636:[0xFEBD,0xFEBE,0xFEBF,0xFEC0], 0x637:[0xFEC1,0xFEC2,0xFEC3,0xFEC4],
  0x638:[0xFEC5,0xFEC6,0xFEC7,0xFEC8], 0x639:[0xFEC9,0xFECA,0xFECB,0xFECC], 0x63A:[0xFECD,0xFECE,0xFECF,0xFED0],
  0x641:[0xFED1,0xFED2,0xFED3,0xFED4], 0x642:[0xFED5,0xFED6,0xFED7,0xFED8], 0x643:[0xFED9,0xFEDA,0xFEDB,0xFEDC],
  0x644:[0xFEDD,0xFEDE,0xFEDF,0xFEE0], 0x645:[0xFEE1,0xFEE2,0xFEE3,0xFEE4], 0x646:[0xFEE5,0xFEE6,0xFEE7,0xFEE8],
  0x647:[0xFEE9,0xFEEA,0xFEEB,0xFEEC], 0x648:[0xFEED,0xFEEE], 0x649:[0xFEEF,0xFEF0], 0x64A:[0xFEF1,0xFEF2,0xFEF3,0xFEF4],
  0x6A9:[0xFB8E,0xFB8F,0xFB90,0xFB91], 0x6CC:[0xFBFC,0xFBFD,0xFBFE,0xFBFF], 0x67E:[0xFB56,0xFB57,0xFB58,0xFB59]};
var LAM_ALEF = {0x622:[0xFEF5,0xFEF6], 0x623:[0xFEF7,0xFEF8], 0x625:[0xFEF9,0xFEFA], 0x627:[0xFEFB,0xFEFC]};
var TATWEEL = 0x640, MARKS = /[\u064B-\u065F\u0670\u06D6-\u06ED]/g;
function dual(c){ return c === TATWEEL || (F[c] && F[c].length === 4); }
function joins(c){ return c === TATWEEL || (F[c] && c !== 0x621); }
function shape(s){
  var cs = Array.from(s.replace(MARKS, '')).map(function(x){ return x.codePointAt(0); }), out = [];
  for(var i = 0; i < cs.length; i++){
    var c = cs[i], prev = cs[i - 1], next = cs[i + 1];
    var fromPrev = prev != null && dual(prev) && joins(c);
    if(c === 0x644 && LAM_ALEF[next]){ out.push(LAM_ALEF[next][fromPrev ? 1 : 0]); i++; continue; }
    if(!F[c]){ out.push(c); continue; }
    var toNext = dual(c) && next != null && joins(next), f = F[c];
    out.push(fromPrev && toNext ? f[3] : fromPrev ? f[1] : toNext ? f[2] : f[0]);
  }
  return String.fromCodePoint.apply(null, out);
}
var RTL = /[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]/, LTR = /[A-Za-z0-9\u00C0-\u024F]/;
var MIRROR = {'(':')', ')':'(', '[':']', ']':'[', '{':'}', '}':'{', '<':'>', '>':'<', '«':'»', '»':'«'};
// One line, right to left: runs of Latin and numbers keep their order (with the marks between them),
// everything else is reversed, brackets mirrored.
function visual(line){
  if(!RTL.test(line)){ return line; }
  var ch = Array.from(line), type = ch.map(function(c){ return RTL.test(c) ? 'R' : LTR.test(c) ? 'L' : 'N'; });
  // As the Unicode bidi rules have it, roughly: marks between two Latin words belong to them (Esri World
  // Imagery); a comma or point inside a number belongs to it (2,736). Any other mark, a dash or colon between
  // numbers included, takes the line's right-to-left order: 2004–2026 reads from the right, as in Arabic text.
  for(var i = 0; i < ch.length; i++){
    if(type[i] !== 'N'){ continue; }
    var a = i - 1, b = i + 1;
    while(a >= 0 && type[a] === 'N'){ a--; }
    while(b < ch.length && type[b] === 'N'){ b++; }
    if(a < 0 || b >= ch.length || type[a] !== 'L' || type[b] !== 'L'){ continue; }
    var digits = /\d/.test(ch[a]) && /\d/.test(ch[b]);
    if(digits ? b - a === 2 && (ch[i] === ',' || ch[i] === '.') : !/\d/.test(ch[a]) && !/\d/.test(ch[b])){ type[i] = 'L'; }
  }
  var runs = [];
  ch.forEach(function(c, j){ var t = type[j] === 'L' ? 'L' : 'R'; if(runs.length && runs[runs.length - 1].t === t){ runs[runs.length - 1].c.push(c); } else { runs.push({t:t, c:[c]}); } });
  return runs.reverse().map(function(r){ return r.t === 'L' ? r.c.join('') : r.c.reverse().map(function(c){ return MIRROR[c] || c; }).join(''); }).join('');
}
window.arabicLabel = function(s){ return String(s).split('\n').map(function(l){ return visual(shape(l)); }).join('\n'); };
// A label's text for Cesium: a string, or a property giving one, shaped on the Arabic page. A property's
// last text is kept, so text that has not changed is not shaped again each frame.
window.arLabelText = function(Cesium, t){
  if(window.LANG !== 'ar' || t == null){ return t; }
  if(typeof t === 'string'){ return window.arabicLabel(t); }
  var raw = null, out = null;
  return new Cesium.CallbackProperty(function(time){ var v = t.getValue(time); if(v !== raw){ raw = v; out = v == null ? v : window.arabicLabel(v); } return out; }, false);
};
})();
