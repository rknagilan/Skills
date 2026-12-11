// Zorp — alien host factory (explainer-assets recipe): silhouette -> one top-left key light + cool rim ->
// depth cues (eye sockets, collar opening, contact shadow) -> 3-5 accents -> motion hooks
// (.zwrap bob, .zeyes blink, .zmouth talk, .zarm point, .zant antenna wobble).
var _zSeq = 0;
var ZPAL = { skin0: '#c9d8b4', skin1: '#94ad84', skin2: '#4f6b4d', eye: '#0b0d10' };
var ZCOST = {
  anchor: { c0: '#3a3d45', c1: '#24262c', c2: '#121317', acc: '#c9a54c', shirt: '#e8e2d4', name: 'anchor' },
  chess:  { c0: '#6b2a2f', c1: '#4a1b20', c2: '#240c0f', acc: '#e8dcc4', shirt: '#e8dcc4', name: 'chess' },
  trader: { c0: '#2d4a5a', c1: '#1c3240', c2: '#0e1a22', acc: '#d9743a', shirt: '#e8e2d4', name: 'trader' },
  tux:    { c0: '#2a2a2e', c1: '#151518', c2: '#050506', acc: '#b3263b', shirt: '#f2efe8', name: 'tux' },
  cowboy: { c0: '#8a5a32', c1: '#5e3b1f', c2: '#2e1c0e', acc: '#d9b26a', shirt: '#b8483a', name: 'cowboy' },
  chef:   { c0: '#f2efe8', c1: '#d6d1c4', c2: '#9c968a', acc: '#2a2a2e', shirt: '#f2efe8', name: 'chef' },
  boxer:  { c0: '#c0303f', c1: '#8a1f2c', c2: '#3d0c13', acc: '#e0bd5a', shirt: '#f2efe8', name: 'boxer' },
  zoo:    { c0: '#8f8052', c1: '#6e623c', c2: '#3a321c', acc: '#c9a54c', shirt: '#e8e2d4', name: 'zoo' },
  hawaii: { c0: '#d9743a', c1: '#b5552a', c2: '#6e2f14', acc: '#f2d36b', shirt: '#d9743a', name: 'hawaii' }
};
function alienSVG(face, size, cost, o) {
  o = o || {};
  var u = 'z' + (++_zSeq), K = ZPAL.eye, C = ZCOST[cost] || ZCOST.anchor;
  // big almond eyes; pupil highlight positions per face
  var eyeL = 'M-62 -78 Q-44 -104 -14 -86 Q-10 -60 -36 -52 Q-60 -52 -62 -78Z';
  var eyeR = 'M62 -78 Q44 -104 14 -86 Q10 -60 36 -52 Q60 -52 62 -78Z';
  var F = {
    happy: { lid: 0, brow: '<path d="M-56 -112 Q-38 -120 -18 -110" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/><path d="M56 -112 Q38 -120 18 -110" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>',
      mouth: '<path d="M-22 -26 Q0 -8 22 -26 Q0 -16 -22 -26Z" fill="#2a1416"/><path d="M-22 -26 Q0 -14 22 -26" stroke="' + ZPAL.skin2 + '" stroke-width="3" fill="none" stroke-linecap="round"/>' },
    smug: { lid: .35, brow: '<path d="M-56 -108 Q-38 -112 -18 -112" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/><path d="M56 -118 Q38 -124 18 -112" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>',
      mouth: '<path d="M-16 -22 Q6 -16 22 -30" stroke="#2a1416" stroke-width="5" fill="none" stroke-linecap="round"/>' },
    shock: { lid: 0, big: 1, brow: '<path d="M-56 -122 Q-38 -132 -18 -122" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/><path d="M56 -122 Q38 -132 18 -122" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>',
      mouth: '<ellipse cx="0" cy="-18" rx="11" ry="14" fill="#2a1416"/><ellipse cx="0" cy="-10" rx="7" ry="4" fill="#9c4a52"/>' },
    sad: { lid: .2, brow: '<path d="M-54 -104 L-20 -114" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/><path d="M54 -104 L20 -114" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>',
      mouth: '<path d="M-14 -16 Q0 -28 14 -16" stroke="#2a1416" stroke-width="5" fill="none" stroke-linecap="round"/>' },
    talk: { lid: 0, brow: '<path d="M-56 -114 Q-38 -122 -18 -112" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/><path d="M56 -114 Q38 -122 18 -112" stroke="' + ZPAL.skin2 + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>',
      mouth: '<path d="M-16 -26 Q0 -2 16 -26 Q0 -22 -16 -26Z" fill="#2a1416"/><ellipse cx="0" cy="-12" rx="7" ry="3.5" fill="#9c4a52"/>' }
  };
  var f = F[face] || F.happy;
  var sc = f.big ? 'scale(1.08)' : '';
  var eye = function (d, hx) {
    return '<g transform="' + sc + '"><path d="' + d + '" fill="url(#ey' + u + ')"/>'
      + '<path d="' + d + '" fill="none" stroke="' + ZPAL.skin2 + '" stroke-width="3" opacity=".8"/>'
      + '<ellipse cx="' + hx + '" cy="-84" rx="9" ry="6" fill="#fff" opacity=".9" transform="rotate(-20 ' + hx + ' -84)"/>'
      + '<circle cx="' + (hx + 14) + '" cy="-66" r="3" fill="#fff" opacity=".55"/>'
      + (f.lid ? '<path d="' + d + '" fill="url(#lid' + u + ')" clip-path="url(#lc' + u + ')" transform="translate(0 ' + (-40 + f.lid * 40) + ')" opacity="0"/>' : '')
      + '</g>';
  };
  var lidCover = function (d) { return f.lid ? '<g transform="' + sc + '"><clipPath id="cl' + u + d.length + '"><path d="' + d + '"/></clipPath><rect x="-70" y="-110" width="140" height="' + (14 + f.lid * 40) + '" fill="url(#sk' + u + ')" clip-path="url(#cl' + u + d.length + ')"/></g>' : ''; };
  var CT = C;
  return '<svg width="' + size + '" height="' + (size * 330 / 260) + '" viewBox="-130 -190 260 330" style="overflow:visible">'
    + '<defs>'
    + '<radialGradient id="sk' + u + '" cx="35%" cy="25%" r="80%"><stop offset="0" stop-color="' + ZPAL.skin0 + '"/><stop offset=".55" stop-color="' + ZPAL.skin1 + '"/><stop offset="1" stop-color="' + ZPAL.skin2 + '"/></radialGradient>'
    + '<radialGradient id="ey' + u + '" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="#2a3238"/><stop offset=".6" stop-color="#0b0d10"/><stop offset="1" stop-color="#000"/></radialGradient>'
    + '<linearGradient id="su' + u + '" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="' + CT.c0 + '"/><stop offset=".6" stop-color="' + CT.c1 + '"/><stop offset="1" stop-color="' + CT.c2 + '"/></linearGradient>'
    + '<linearGradient id="rim' + u + '" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#9fd6e0" stop-opacity=".55"/><stop offset=".3" stop-color="#9fd6e0" stop-opacity="0"/></linearGradient>'
    + '</defs>'
    + '<ellipse class="zshadow" cx="0" cy="134" rx="84" ry="12" fill="#000" opacity=".55"/>'
    + '<g class="zwrap">'
    // ---- body / costume
    + '<path d="M-84 134 Q-92 50 -52 22 Q0 8 52 22 Q92 50 84 134Z" fill="url(#su' + u + ')"/>'
    + '<path d="M-84 134 Q-92 50 -52 22 Q0 8 52 22 Q92 50 84 134Z" fill="url(#rim' + u + ')"/>'
    + (CT.name === 'tux' ? '<path d="M-22 18 L0 72 L22 18 Q0 12 -22 18Z" fill="' + CT.shirt + '"/><path d="M-16 26 L0 32 L-16 40Z M16 26 L0 32 L16 40Z" fill="' + CT.acc + '"/><circle cx="0" cy="32" r="4" fill="' + CT.acc + '"/><circle cx="0" cy="50" r="2.5" fill="#222"/><circle cx="0" cy="62" r="2.5" fill="#222"/><path d="M-24 18 L-4 70 L-34 56Z M24 18 L4 70 L34 56Z" fill="#000" opacity=".6"/><path d="M34 52 l14 -6 l3 6 l-12 8z" fill="#f2efe8"/>'
      : CT.name === 'cowboy' ? '<path d="M-22 18 L0 60 L22 18 Q0 12 -22 18Z" fill="' + CT.shirt + '"/><path d="M-30 18 L-4 26 L0 20 L4 26 L30 18 L22 40 L0 30 L-22 40Z" fill="' + CT.acc + '"/><circle cx="-24" cy="70" r="5" fill="' + CT.acc + '"/><circle cx="24" cy="70" r="5" fill="' + CT.acc + '"/><path d="M-50 40 v80 M50 40 v80" stroke="#2e1c0e" stroke-width="4" opacity=".5"/><path d="M-12 100 h24 v14 h-24z" fill="' + CT.acc + '"/><circle cx="0" cy="107" r="4" fill="#8a5a32"/>'
      : CT.name === 'chef' ? '<path d="M-24 16 Q0 34 24 16" fill="none" stroke="' + CT.c2 + '" stroke-width="5"/><g fill="' + CT.acc + '"><circle cx="-16" cy="50" r="5"/><circle cx="16" cy="50" r="5"/><circle cx="-16" cy="74" r="5"/><circle cx="16" cy="74" r="5"/><circle cx="-16" cy="98" r="5"/><circle cx="16" cy="98" r="5"/></g><path d="M-10 22 Q0 40 10 22 L16 34 L0 44 L-16 34Z" fill="#b3263b"/>'
      : CT.name === 'hawaii' ? '<path d="M-22 18 L0 54 L22 18" fill="#9c4a2a"/><path d="M-22 18 L0 54 M22 18 L0 54" stroke="' + CT.c2 + '" stroke-width="3"/><g fill="' + CT.acc + '" opacity=".95"><g transform="translate(-48 60)"><circle r="7"/><circle cx="9" r="6"/><circle cx="-9" r="6"/><circle cy="9" r="6"/><circle cy="-9" r="6"/></g><g transform="translate(40 86)"><circle r="7"/><circle cx="9" r="6"/><circle cx="-9" r="6"/><circle cy="9" r="6"/><circle cy="-9" r="6"/></g><g transform="translate(-20 108)"><circle r="6"/><circle cx="8" r="5"/><circle cx="-8" r="5"/><circle cy="8" r="5"/><circle cy="-8" r="5"/></g></g><g fill="#2f6b4a"><path d="M20 40 q20 -10 30 6 q-16 2 -30 -6z"/><path d="M-60 96 q14 -16 30 -4 q-16 8 -30 4z"/></g>'
      : CT.name === 'zoo' ? '<path d="M-22 18 L0 56 L22 18 Q0 12 -22 18Z" fill="' + CT.shirt + '"/><path d="M-26 18 L-4 64 L-36 54 L-44 30Z" fill="' + CT.c1 + '"/><path d="M26 18 L4 64 L36 54 L44 30Z" fill="' + CT.c1 + '"/><rect x="-62" y="74" width="40" height="34" rx="4" fill="' + CT.c2 + '" opacity=".7"/><rect x="22" y="74" width="40" height="34" rx="4" fill="' + CT.c2 + '" opacity=".7"/><circle cx="-42" cy="82" r="3" fill="' + CT.acc + '"/><circle cx="42" cy="82" r="3" fill="' + CT.acc + '"/><circle cx="0" cy="72" r="3" fill="' + CT.acc + '"/>'
      : '')
    + (CT.name === 'anchor' || CT.name === 'trader'
      ? '<path d="M-22 18 L0 70 L22 18 Q0 12 -22 18Z" fill="' + CT.shirt + '"/>'
        + '<path d="M-7 26 L7 26 L10 34 L4 80 L0 88 L-4 80 L-10 34Z" fill="' + CT.acc + '"/><path d="M-7 26 L7 26 L5 33 L-5 33Z" fill="rgba(0,0,0,.25)"/>'
        + '<path d="M-24 18 L-6 64 L-30 52 L-38 30Z" fill="' + CT.c1 + '"/><path d="M24 18 L6 64 L30 52 L38 30Z" fill="' + CT.c1 + '"/>'
        + '<path d="M-24 18 L-6 64" stroke="rgba(255,255,255,.18)" stroke-width="2"/><path d="M24 18 L6 64" stroke="rgba(255,255,255,.12)" stroke-width="2"/>'
        + '<path d="M34 56 l16 -3 l1 8 l-16 3z" fill="' + CT.acc + '" opacity=".9"/>'
        + (CT.name === 'trader' ? '<rect x="-46" y="70" width="30" height="40" rx="4" fill="' + CT.acc + '"/><text x="-31" y="96" font-size="15" font-weight="900" text-anchor="middle" fill="#111" font-family="Arial">Z-1</text>' : '')
      : CT.name !== 'chess' ? '' : '<path d="M-26 16 Q0 40 26 16 Q0 24 -26 16Z" fill="' + CT.c2 + '"/>'
        + '<path d="M-60 60 H60 M-66 84 H66 M-70 108 H70" stroke="' + CT.c2 + '" stroke-width="5" opacity=".6"/>'
        + '<g transform="translate(-40 74)"><path d="M-8 18 H8 L6 4 Q12 -2 6 -8 L3 -6 L0 -12 L-3 -6 L-6 -8 Q-12 -2 -6 4Z" fill="' + CT.acc + '"/></g>')
    + (CT.name === 'boxer' ? '<path d="M-30 14 L-6 66 L-34 56 L-44 28Z" fill="' + CT.c0 + '" stroke="' + CT.acc + '" stroke-width="3"/><path d="M30 14 L6 66 L34 56 L44 28Z" fill="' + CT.c0 + '" stroke="' + CT.acc + '" stroke-width="3"/><path d="M-60 92 H60" stroke="' + CT.acc + '" stroke-width="9"/><path d="M-72 118 H72" stroke="' + CT.acc + '" stroke-width="4" opacity=".8"/><rect x="-16" y="80" width="32" height="24" rx="5" fill="' + CT.acc + '" stroke="#7a5d18" stroke-width="2"/><text x="0" y="98" font-size="17" font-weight="900" text-anchor="middle" fill="#3d0c13" font-family="Arial">Z</text>' : '')
    // left arm
    + '<path d="M-70 44 Q-98 80 -88 116" stroke="' + CT.c1 + '" stroke-width="30" fill="none" stroke-linecap="round"/>'
    + '<path d="M-82 112 q-10 6 -6 16 M-86 114 q-14 2 -14 12 M-90 110 q-12 -4 -18 4" stroke="' + ZPAL.skin1 + '" stroke-width="7" fill="none" stroke-linecap="round"/>'
    + (CT.name === 'boxer' ? '<g transform="translate(-92 122)"><ellipse cx="0" cy="0" rx="22" ry="20" fill="#d9253b" stroke="#6e0f1c" stroke-width="3"/><ellipse cx="-6" cy="-6" rx="8" ry="5" fill="#fff" opacity=".35"/><rect x="-14" y="14" width="28" height="10" rx="4" fill="#f2efe8"/></g>' : '')
    // right arm (point) pivot 70 44
    + '<g class="zarm"><path d="M70 44 Q90 78 82 112" stroke="' + CT.c1 + '" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M66 50 Q80 74 76 98" stroke="rgba(159,214,224,.25)" stroke-width="5" fill="none" stroke-linecap="round"/>'
    + '<path d="M80 110 q8 8 4 18 M84 112 q14 4 14 14 M86 108 q14 -2 20 6" stroke="' + ZPAL.skin1 + '" stroke-width="7" fill="none" stroke-linecap="round"/>' + (CT.name === 'boxer' ? '<g transform="translate(92 122)"><ellipse cx="0" cy="0" rx="22" ry="20" fill="#d9253b" stroke="#6e0f1c" stroke-width="3"/><ellipse cx="-6" cy="-6" rx="8" ry="5" fill="#fff" opacity=".35"/><rect x="-14" y="14" width="28" height="10" rx="4" fill="#f2efe8"/></g>' : '') + '</g>'
    // neck
    + '<path d="M-14 4 Q0 26 14 4 L12 -12 L-12 -12Z" fill="' + ZPAL.skin1 + '"/><path d="M-14 4 Q0 26 14 4" stroke="rgba(0,0,0,.2)" stroke-width="3" fill="none"/>'
    // antenna
    + '<g class="zant"><path d="M-30 -160 Q-44 -186 -52 -190" stroke="' + ZPAL.skin1 + '" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="-53" cy="-191" r="8" fill="' + CT.acc + '"/><circle cx="-55" cy="-194" r="3" fill="#fff" opacity=".7"/>'
    + '<path d="M30 -160 Q44 -186 52 -190" stroke="' + ZPAL.skin1 + '" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="53" cy="-191" r="8" fill="' + CT.acc + '"/><circle cx="51" cy="-194" r="3" fill="#fff" opacity=".7"/></g>'
    // head: big bulb cranium tapering to chin
    + '<path d="M0 -176 C70 -176 96 -128 88 -86 C82 -50 44 -6 0 0 C-44 -6 -82 -50 -88 -86 C-96 -128 -70 -176 0 -176Z" fill="url(#sk' + u + ')"/>'
    + '<path d="M0 -176 C70 -176 96 -128 88 -86 C82 -50 44 -6 0 0" fill="none" stroke="#bfe6ec" stroke-width="4" opacity=".35"/>'
    + '<ellipse cx="-34" cy="-150" rx="26" ry="10" fill="#fff" opacity=".22" transform="rotate(-18 -34 -150)"/>'
    + '<path d="M-40 -134 Q0 -142 40 -134" stroke="' + ZPAL.skin2 + '" stroke-width="2.5" fill="none" opacity=".35"/>'
    // eye sockets (depth), eyes, lids
    + '<path d="' + eyeL + '" fill="' + ZPAL.skin2 + '" opacity=".45" transform="translate(-1 3) scale(1.06)"/><path d="' + eyeR + '" fill="' + ZPAL.skin2 + '" opacity=".45" transform="translate(1 3) scale(1.06)"/>'
    + '<g class="zeyes">' + eye(eyeL, -44) + eye(eyeR, 28) + lidCover(eyeL) + lidCover(eyeR) + '</g>'
    + f.brow
    // nostrils + mouth + cheeks
    + '<path d="M-5 -42 q-2 3 0 5 M5 -42 q2 3 0 5" stroke="' + ZPAL.skin2 + '" stroke-width="3" fill="none" stroke-linecap="round"/>'
    + '<g class="zmouth">' + (o.talk != null ? (o.talk < 0.08 ? '<path d="M-16 -24 Q0 -14 16 -24" stroke="#2a1416" stroke-width="5" fill="none" stroke-linecap="round"/>' : '<path d="M-' + (14 + 4 * o.talk) + ' -26 Q0 ' + (-24 + 30 * o.talk) + ' ' + (14 + 4 * o.talk) + ' -26 Q0 -22 -' + (14 + 4 * o.talk) + ' -26Z" fill="#2a1416"/><ellipse cx="0" cy="' + (-24 + 22 * o.talk) + '" rx="' + (5 + 3 * o.talk) + '" ry="' + (2 + 3 * o.talk) + '" fill="#9c4a52"/>') : f.mouth) + '</g>'
    + (o.blink ? '<g><ellipse cx="-38" cy="-78" rx="30" ry="' + (30 * o.blink) + '" fill="' + ZPAL.skin1 + '" transform="translate(0 ' + (-28 * (1 - o.blink)) + ')"/><ellipse cx="38" cy="-78" rx="30" ry="' + (30 * o.blink) + '" fill="' + ZPAL.skin1 + '" transform="translate(0 ' + (-28 * (1 - o.blink)) + ')"/></g>' : '')
    + (o.disguise ? '<g><circle cx="-36" cy="-76" r="30" fill="none" stroke="#111" stroke-width="7"/><circle cx="36" cy="-76" r="30" fill="none" stroke="#111" stroke-width="7"/><path d="M-6 -78 Q0 -84 6 -78" stroke="#111" stroke-width="6" fill="none"/><path d="M-10 -60 Q0 -40 10 -60 Q8 -34 0 -32 Q-8 -34 -10 -60Z" fill="#c6a08a"/><path d="M-30 -34 Q-14 -46 0 -36 Q14 -46 30 -34 Q20 -24 0 -30 Q-20 -24 -30 -34Z" fill="#2a1a12"/></g>' : '')
    + '<ellipse cx="-56" cy="-40" rx="12" ry="7" fill="#d98a7a" opacity=".22"/><ellipse cx="56" cy="-40" rx="12" ry="7" fill="#d98a7a" opacity=".22"/>'
    // anchor earpiece mic
    + (CT.name === 'anchor' ? '<path d="M86 -86 Q96 -60 70 -34 L40 -28" stroke="#1a1b1f" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="38" cy="-28" r="6" fill="#1a1b1f"/><ellipse cx="88" cy="-88" rx="7" ry="10" fill="#1a1b1f"/>' : '')
    + (CT.name === 'trader' ? '<path d="M-86 -100 Q0 -210 86 -100" stroke="#1a1b1f" stroke-width="7" fill="none"/><rect x="-96" y="-108" width="18" height="34" rx="8" fill="#1a1b1f"/><rect x="78" y="-108" width="18" height="34" rx="8" fill="#1a1b1f"/><path d="M-88 -76 Q-80 -34 -36 -28" stroke="#1a1b1f" stroke-width="4" fill="none"/><circle cx="-34" cy="-28" r="6" fill="' + CT.acc + '"/>' : '')
    + (o.hat === 'safari' ? '<g transform="translate(0 -150)"><ellipse cx="0" cy="14" rx="112" ry="20" fill="#b79f62"/><path d="M-62 12 Q-62 -52 0 -54 Q62 -52 62 12Z" fill="#cdb877"/><path d="M-62 4 Q0 18 62 4 L62 -6 Q0 8 -62 -6Z" fill="#6e623c"/><circle cx="-40" cy="-8" r="3" fill="#3a321c"/><circle cx="40" cy="-8" r="3" fill="#3a321c"/></g>' : '')
    + (o.hat === 'cowboy' ? '<g transform="translate(0 -150)"><ellipse cx="0" cy="16" rx="120" ry="22" fill="#5e3b1f"/><path d="M-60 14 Q-64 -44 0 -48 Q64 -44 60 14Z" fill="#8a5a32"/><path d="M-60 6 Q0 16 60 6 L60 14 Q0 24 -60 14Z" fill="#2e1c0e"/><path d="M-30 -36 Q0 -50 30 -36" stroke="#b07a48" stroke-width="5" fill="none"/></g>' : '')
    + (o.hat === 'santa' ? '<g transform="translate(0 -150)"><path d="M-74 6 Q-60 -90 10 -104 Q70 -110 104 -40 Q112 -14 96 4 Q80 -46 40 -60 Q20 10 74 6Z" fill="#b3263b"/><path d="M-60 0 Q-40 -80 10 -96" stroke="#d9454f" stroke-width="10" fill="none" opacity=".6"/><path d="M40 -60 Q80 -46 96 4" stroke="#6e1420" stroke-width="6" fill="none" opacity=".6"/><rect x="-84" y="-6" width="168" height="34" rx="17" fill="#f2efe8"/><path d="M-70 2 h140" stroke="#d6d1c4" stroke-width="4" stroke-dasharray="6 8"/><circle cx="100" cy="10" r="20" fill="#f2efe8"/><circle cx="94" cy="4" r="7" fill="#fff"/></g>' : '')
    + (o.hat === 'chef' ? '<g transform="translate(0 -160)"><rect x="-56" y="-6" width="112" height="34" rx="6" fill="#e8e2d4"/><circle cx="-40" cy="-30" r="34" fill="#f2efe8"/><circle cx="40" cy="-30" r="34" fill="#f2efe8"/><circle cx="0" cy="-50" r="40" fill="#fff"/><path d="M-56 22 H56" stroke="#c9c2b2" stroke-width="4"/></g>' : '')
    + (o.hat === 'top' ? '<g transform="translate(0 -168)"><ellipse cx="0" cy="10" rx="78" ry="14" fill="#111"/><rect x="-48" y="-80" width="96" height="92" rx="6" fill="#151518"/><rect x="-48" y="-10" width="96" height="14" fill="#b3263b"/></g><circle cx="38" cy="-76" r="30" fill="none" stroke="#c9a54c" stroke-width="5"/><path d="M68 -76 Q80 -30 70 10" stroke="#c9a54c" stroke-width="2" fill="none"/>' : '')
    + (o.hat === 'lei' ? '<g>' + [-60,-40,-20,0,20,40,60].map(function (x, i) { return '<circle cx="' + x + '" cy="' + (16 + Math.abs(x) * -0.2 + 22) + '" r="11" fill="' + ['#f2d36b','#e86a8a','#f2efe8'][i % 3] + '"/>'; }).join('') + '</g>' : '')
    + (o.acc === 'headphones' ? '<path d="M-88 -96 Q0 -214 88 -96" stroke="#1a1b1f" stroke-width="9" fill="none"/><path d="M-80 -108 Q0 -196 80 -108" stroke="#c9a54c" stroke-width="3" fill="none" opacity=".7"/><rect x="-104" y="-112" width="24" height="52" rx="11" fill="#1a1b1f"/><rect x="-100" y="-104" width="9" height="36" rx="4" fill="#c9a54c"/><rect x="80" y="-112" width="24" height="52" rx="11" fill="#1a1b1f"/><rect x="91" y="-104" width="9" height="36" rx="4" fill="#c9a54c"/>' : '')
    + (o.prop === 'mug' ? '<g transform="translate(' + (o.propX || 96) + ' ' + (o.propY || 96) + ') rotate(' + (o.propR || 0) + ')"><rect x="-20" y="-28" width="40" height="46" rx="6" fill="#e8dcc4"/><path d="M20 -18 q16 0 16 12 q0 12 -16 12" stroke="#e8dcc4" stroke-width="7" fill="none"/><rect x="-20" y="-20" width="40" height="10" fill="#c9a54c"/><text x="0" y="10" font-size="13" font-weight="900" text-anchor="middle" fill="#3a2a1a" font-family="Arial">EARTH</text></g>' : '')
    + '</g></svg>';
}
