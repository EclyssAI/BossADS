/* Reusable scene: stylised "city drive at dusk" (2D vector, parallax-ready).
 * MDKScenes.cityDrive(seed, palette) -> SVG string (1896x1066, 16:9 at 1066 px high; crop to any aspect with a "cover" scale).
 * palette = [skyTop, skyBottom, sun, farBuildings, nearBuildings, road, accent]
 * Animatable groups: .sun .far .near .lanes .car .palms  (drift them at different speeds = parallax; the only legal linear motion)
 * Use: a stand-in for "gameplay/live footage" when real footage cannot be shown (rights / streamer likeness). License: MIT (Eclyss). */
(function (root) {
  const mulberry32 = (root.MDK && root.MDK.mulberry32) || ((s) => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; });
function sceneSVG(seed, pal) {
  const R = mulberry32(seed); let far = '', near = '', palms = '';
  for (let x = -40; x < 1960; x += 70 + R() * 60) { const h = 140 + R() * 260; far += `<rect x="${x}" y="${640 - h}" width="${60 + R() * 50}" height="${h + 40}" rx="6"/>`; }
  for (let x = -60; x < 1960; x += 110 + R() * 90) { const h = 90 + R() * 200; near += `<rect x="${x}" y="${700 - h}" width="${90 + R() * 70}" height="${h + 60}" rx="8"/>`; }
  const palm = (x, s) => `<g transform="translate(${x} 760) scale(${s})"><path d="M0 0 Q14 -170 -6 -340 l12 -2 Q30 -170 16 0z"/>` +
    [[-120, -330], [130, -350], [-60, -400], [90, -410], [-150, -280], [160, -300]].map(([dx, dy]) => `<path d="M3 -338 Q${dx / 2} ${dy - 60} ${dx} ${dy} Q${dx / 2} ${dy - 20} 3 -330z"/>`).join('') + `</g>`;
  [[120, 1.25], [420, 0.9], [1430, 1.1], [1760, 1.35]].forEach(([x, s]) => (palms += palm(x, s)));
  return `<svg viewBox="0 0 1896 1066" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">
  <defs><linearGradient id="sky${seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${pal[0]}"/><stop offset=".62" stop-color="${pal[1]}"/></linearGradient>
  <radialGradient id="sun${seed}"><stop offset=".55" stop-color="${pal[2]}"/><stop offset="1" stop-color="${pal[2]}" stop-opacity="0"/></radialGradient></defs>
  <rect width="1896" height="1066" fill="url(#sky${seed})"/>
  <circle class="sun" cx="948" cy="560" r="300" fill="url(#sun${seed})"/>
  <g class="far" fill="${pal[3]}">${far}</g><g class="near" fill="${pal[4]}">${near}</g>
  <rect y="740" width="1896" height="330" fill="${pal[5]}"/>
  <g class="lanes" stroke="${pal[6]}" stroke-width="10" stroke-linecap="round" opacity=".7">${Array.from({length: 26}, (_, i) => `<line x1="${i * 160}" y1="880" x2="${i * 160 + 80}" y2="880"/>`).join('')}</g>
  <g class="car"><rect x="-150" y="-92" width="300" height="70" rx="20" fill="#101013"/><path d="M-90 -92 L-50 -140 H60 L100 -92z" fill="#101013"/><path d="M-70 -96 L-42 -128 H0 V-96z M10 -96 V-128 H52 L80 -96z" fill="${pal[6]}" opacity=".65"/><circle cx="-85" cy="-20" r="28" fill="#0a0a0c"/><circle cx="85" cy="-20" r="28" fill="#0a0a0c"/><rect x="128" y="-80" width="22" height="14" rx="4" fill="#fff3c4"/></g>
  <g class="palms" fill="#17121c">${palms}</g>
  </svg>`;
}
  function bind(container) { const q = (c) => container.querySelector(c); return { sun: q('.sun'), far: q('.far'), near: q('.near'), lanes: q('.lanes'), car: q('.car'), palms: q('.palms') }; }
  // drive the parallax at time t (seconds); speed multiplier k
  function drive(sv, t, k = 1, carX = 948) {
    sv.far.setAttribute('transform', `translate(${-t * 14 * k} 0)`); sv.near.setAttribute('transform', `translate(${-t * 30 * k} 0)`);
    sv.palms.setAttribute('transform', `translate(${-t * 70 * k} 0)`); sv.lanes.setAttribute('transform', `translate(${-(t * 420 * k) % 160} 0)`);
    sv.car.setAttribute('transform', `translate(${carX + Math.sin(t * 1.3) * 26} ${905 + Math.sin(t * 17) * 2})`);
  }
  const PALETTES = {
    dusk: ['#efa9ce', '#ff8f73', '#ffd1a1', '#7865ac', '#4b3a78', '#2a2136', '#a4e5dc'],
    mint: ['#a4e5dc', '#7865ac', '#f4f3ef', '#3d2f6b', '#2a2152', '#17142a', '#ff795f'],
    peach: ['#ffd1a1', '#ff795f', '#fff3c4', '#c0567a', '#7a2f5a', '#3a1d33', '#a4e5dc'],
    night: ['#2a2152', '#7865ac', '#efa9ce', '#17142a', '#0f0c1c', '#0b0a12', '#ff795f'],
    noon: ['#bfe9ff', '#a4e5dc', '#fff8d6', '#7fa6c9', '#4f6f99', '#2e3b52', '#ff795f'],
    berry: ['#efa9ce', '#7865ac', '#ffd1a1', '#5a3f8f', '#33245c', '#1b1430', '#a4e5dc'],
  };
  root.MDKScenes = Object.assign(root.MDKScenes || {}, { cityDrive: sceneSVG, bindCityDrive: bind, driveCity: drive, PALETTES });
})(window);
