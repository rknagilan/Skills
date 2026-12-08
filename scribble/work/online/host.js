// Host mascot — built with the explainer-assets / gsap-explainer character-factory recipe:
// singleton host with uid gradients, faces API, class hooks (hwrap bob, hwl/hwr wings, heyes blink, harm arm),
// one top-left light, ground-contact shadow. Restyled for a black (dark-mood) world: rim light + glow.
var _hostSeq = 0;
// Scribble Ledger host — explainer-assets factory: silhouette -> one top-left light (radial gradients) ->
// depth cues (hood opening, contact shadow, rim light) -> 3-5 accents -> motion hooks (hwrap, hwl/hwr strings, heyes, hmouth, harm).
function hostSVG(face, size) {
  var u = 's' + (++_hostSeq), K = '#16161a';
  var E = function (ex) { return ex; };
  var F = {
    happy: { eyes: '<ellipse cx="-24" cy="-56" rx="7" ry="8.5" fill="' + K + '"/><ellipse cx="24" cy="-56" rx="7" ry="8.5" fill="' + K + '"/><circle cx="-21" cy="-60" r="2.6" fill="#fff"/><circle cx="27" cy="-60" r="2.6" fill="#fff"/>',
      brows: '<path d="M-38 -90 Q-25 -95 -12 -90" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M12 -90 Q25 -95 38 -90" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/>',
      mouth: '<path d="M-16 -24 Q0 -6 16 -24 Z" fill="#7a2b2b"/><path d="M-10 -22 Q0 -18 10 -22" stroke="#fff" stroke-width="3" fill="none"/>' },
    aha: { eyes: '<ellipse cx="-24" cy="-56" rx="8.5" ry="10.5" fill="' + K + '"/><ellipse cx="24" cy="-56" rx="8.5" ry="10.5" fill="' + K + '"/><circle cx="-27" cy="-60" r="3" fill="#fff"/><circle cx="21" cy="-60" r="3" fill="#fff"/>',
      brows: '<path d="M-38 -94 Q-25 -100 -12 -94" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M12 -94 Q25 -100 38 -94" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/>',
      mouth: '<ellipse cx="0" cy="-20" rx="8" ry="9" fill="#7a2b2b"/>' },
    shock: { eyes: '<circle cx="-24" cy="-56" r="13" fill="#fff"/><circle cx="24" cy="-56" r="13" fill="#fff"/><circle cx="-24" cy="-56" r="5.5" fill="' + K + '"/><circle cx="24" cy="-56" r="5.5" fill="' + K + '"/>',
      brows: '<path d="M-40 -100 Q-25 -108 -10 -100" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M10 -100 Q25 -108 40 -100" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/>',
      mouth: '<ellipse cx="0" cy="-16" rx="13" ry="17" fill="#7a2b2b"/><ellipse cx="0" cy="-7" rx="8" ry="5" fill="#e9877f"/>' },
    sad: { eyes: '<ellipse cx="-24" cy="-54" rx="7" ry="7.5" fill="' + K + '"/><ellipse cx="24" cy="-54" rx="7" ry="7.5" fill="' + K + '"/><circle cx="-26" cy="-57" r="2.4" fill="#fff"/><circle cx="22" cy="-57" r="2.4" fill="#fff"/><path d="M33 -44 q6 11 0 15 q-6 -4 0 -15z" fill="#7fd4ff"/>',
      brows: '<path d="M-38 -84 L-14 -90" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M38 -84 L14 -90" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/>',
      mouth: '<path d="M-13 -14 Q0 -27 13 -14" stroke="#7a2b2b" stroke-width="5" fill="none" stroke-linecap="round"/>' },
    ugh: { eyes: '<path d="M-34 -55 L-14 -55" stroke="' + K + '" stroke-width="5.5" stroke-linecap="round"/><path d="M14 -55 L34 -55" stroke="' + K + '" stroke-width="5.5" stroke-linecap="round"/>',
      brows: '<path d="M-38 -82 L-12 -78" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M38 -82 L12 -78" stroke="' + K + '" stroke-width="5" fill="none" stroke-linecap="round"/>',
      mouth: '<path d="M-16 -18 q8 -7 16 0 q8 7 16 0" stroke="#7a2b2b" stroke-width="5" fill="none" stroke-linecap="round" transform="translate(-8,0)"/>' }
  };
  var f = F[face] || F.happy;
  return '<svg width="' + size + '" height="' + (size * 292 / 240) + '" viewBox="-120 -152 240 292" style="overflow:visible">'
    + '<defs>'
    + '<radialGradient id="sk' + u + '" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffe4c8"/><stop offset=".6" stop-color="#f2c9a0"/><stop offset="1" stop-color="#cf9771"/></radialGradient>'
    + '<radialGradient id="hd' + u + '" cx="30%" cy="20%" r="90%"><stop offset="0" stop-color="#6fc3d6"/><stop offset=".5" stop-color="#3f8fa3"/><stop offset="1" stop-color="#245d6c"/></radialGradient>'
    + '<radialGradient id="hr' + u + '" cx="35%" cy="25%" r="80%"><stop offset="0" stop-color="#4a4a50"/><stop offset=".5" stop-color="#232327"/><stop offset="1" stop-color="#0d0d10"/></radialGradient>'
    + '</defs>'
    + '<ellipse class="hshadow" cx="0" cy="128" rx="70" ry="11" fill="#000" opacity=".6"/>'
    + '<g class="hwrap">'
    // hoodie body
    + '<path d="M-70 124 Q-78 40 -40 14 Q0 2 40 14 Q78 40 70 124 Z" fill="url(#hd' + u + ')"/>'
    + '<path d="M-70 124 Q-78 40 -40 14 Q0 2 40 14 Q78 40 70 124 Z" fill="none" stroke="rgba(160,230,255,.45)" stroke-width="3" stroke-dasharray="90 400" stroke-dashoffset="-40"/>'
    + '<path d="M-34 84 H34 Q38 110 30 118 H-30 Q-38 110 -34 84Z" fill="#2f7686"/><path d="M-34 84 H34" stroke="rgba(255,255,255,.25)" stroke-width="2"/>'
    + '<path d="M0 22 V124" stroke="#245d6c" stroke-width="3"/>'
    // hood opening (darker inner ellipse = depth cue)
    + '<ellipse cx="0" cy="12" rx="52" ry="20" fill="#245d6c"/><ellipse cx="0" cy="16" rx="34" ry="11" fill="#173f49"/>'
    + '<g class="hwl"><path d="M-14 22 Q-16 46 -12 62" stroke="#e9eef2" stroke-width="4" fill="none" stroke-linecap="round"/><rect x="-16" y="60" width="8" height="12" rx="3" fill="#cfd6dc"/></g>'
    + '<g class="hwr"><path d="M14 22 Q16 46 12 62" stroke="#e9eef2" stroke-width="4" fill="none" stroke-linecap="round"/><rect x="8" y="60" width="8" height="12" rx="3" fill="#cfd6dc"/></g>'
    // left arm (static) + right arm (harm, pivot 62 40)
    + '<path d="M-60 40 Q-84 70 -76 104" stroke="#3f8fa3" stroke-width="26" fill="none" stroke-linecap="round"/><circle cx="-76" cy="110" r="13" fill="url(#sk' + u + ')"/>'
    + '<g class="harm"><path d="M62 40 Q72 70 66 100" stroke="#3f8fa3" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M58 44 Q66 66 62 90" stroke="rgba(160,230,255,.35)" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="66" cy="108" r="13" fill="url(#sk' + u + ')"/></g>'
    // head
    + '<ellipse cx="-62" cy="-52" rx="11" ry="15" fill="#e2b48b"/><ellipse cx="62" cy="-52" rx="11" ry="15" fill="#e2b48b"/>'
    + '<circle cx="0" cy="-56" r="64" fill="url(#sk' + u + ')"/>'
    + '<path d="M-58 -30 Q-40 -2 0 6 Q40 -2 58 -30" stroke="rgba(0,0,0,.12)" stroke-width="6" fill="none"/>'
    // hair: dome + spiky fringe + sheen
    + '<path d="M-66 -64 Q-70 -128 0 -132 Q70 -128 66 -64 Q56 -96 40 -100 L34 -86 L22 -102 L10 -86 L-4 -104 L-16 -88 L-30 -102 L-38 -86 Q-56 -94 -66 -64Z" fill="url(#hr' + u + ')"/>'
    + '<path d="M-36 -118 Q-10 -130 20 -124" stroke="rgba(255,255,255,.35)" stroke-width="5" fill="none" stroke-linecap="round"/>'
    // eyes inside big round glasses
    + '<circle cx="-24" cy="-56" r="21" fill="#fff" opacity=".92"/><circle cx="24" cy="-56" r="21" fill="#fff" opacity=".92"/>'
    + '<g class="heyes">' + f.eyes + '</g>'
    + '<circle cx="-24" cy="-56" r="21" fill="none" stroke="' + K + '" stroke-width="6"/><circle cx="24" cy="-56" r="21" fill="none" stroke="' + K + '" stroke-width="6"/>'
    + '<path d="M-3 -58 Q0 -62 3 -58" stroke="' + K + '" stroke-width="5" fill="none"/><path d="M-45 -60 L-60 -64 M45 -60 L60 -64" stroke="' + K + '" stroke-width="5"/>'
    + '<path d="M-36 -66 l8 -6" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".85"/><path d="M12 -66 l8 -6" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".85"/>'
    + f.brows + '<g class="hmouth">' + f.mouth + '</g>'
    + '<circle cx="-44" cy="-28" r="8" fill="#f08c80" opacity=".4"/><circle cx="44" cy="-28" r="8" fill="#f08c80" opacity=".4"/>'
    + '</g></svg>';
}
// population minion (id-free) — used for the repos being wiped
function minionSVG(size) {
  var w = size || 26, h = w * 0.8;
  return '<svg width="' + w + '" height="' + h + '" viewBox="0 0 26 21" style="overflow:visible">'
    + '<ellipse cx="9" cy="5.6" rx="4.6" ry="2.8" fill="#fff" opacity=".8" transform="rotate(-24 9 5.6)"/><ellipse cx="17" cy="5.6" rx="4.6" ry="2.8" fill="#fff" opacity=".8" transform="rotate(24 17 5.6)"/>'
    + '<ellipse cx="13" cy="12.5" rx="9.5" ry="7.4" fill="#FFD978" stroke="#1E1E24" stroke-width="1.6"/>'
    + '<rect x="6" y="10" width="14" height="3.4" rx="1.7" fill="#1E1E24"/><rect x="7" y="15" width="12" height="3" rx="1.5" fill="#1E1E24"/>'
    + '<circle cx="10" cy="9" r="1.6" fill="#1E1E24"/><circle cx="16" cy="9" r="1.6" fill="#1E1E24"/><ellipse cx="11" cy="8" rx="3" ry="1" fill="#fff" opacity=".5"/>'
    + '<rect x="15" y="13" width="9" height="7" rx="1.5" fill="#e6edf3" stroke="#1E1E24" stroke-width=".8"/><path d="M17 15.5h5M17 17.5h4" stroke="#1E1E24" stroke-width=".7"/></svg>';
}
