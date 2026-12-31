/* Cold Ischemia Foundation — cinematic opening statement for the homepage ("We are not your doctors").
   Loaded at the very top of <body> in index.html so it covers the page before anything else is seen.
   - The visitor presses "Enter with sound" (browsers do not allow music without a tap). The show runs 54 seconds.
   - Letters are timed to cif-opening.mp3 (original score). If you change a scene time, change the score too.
   - The introduction pop-up (cif-intro-popup.js) and the exit pop-up wait for window.cifOpening.done.
   - Plays once per browser session. Skip button and Escape work at any time.
   - Visitors whose device asks for reduced motion get a still version of the same statement.
   To remove it, delete the <script src="cif-opening.js"> line from index.html. */
(function () {
  'use strict';
  if (window.cifOpening || window.self !== window.top) return;
  var KEY = 'cifOpeningSeen', seen = false, reduce = false;
  try { seen = sessionStorage.getItem(KEY) === '1'; } catch (e) {}
  try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  var api = window.cifOpening = { done: seen, onDone: function (fn) { if (api.done) fn(); else waiting.push(fn); } };
  var waiting = [];
  if (seen) return;

  var ICE = '#8fdcff', GOLD = '#f2b93b', WHITE = '#ffffff', RED = '#ff5a4d';
  var END = 54, CUT = 45.2, FINALE = 46.4;
  /* t = start, out = end, from = where the letters fly in from, lines = [text, color, size, delay] */
  var SCENES = [
    { t: 4, out: 9.7, from: 'deep', glow: '190,40,40', lines: [['WE ARE NOT', WHITE, 1, 0], ['YOUR DOCTORS.', GOLD, 1.18, .45]] },
    { t: 10, out: 15.8, from: 'top', glow: '150,40,50', lines: [['NOT A HOSPITAL.', WHITE, .92, 0], ['NOT A CLINIC.', ICE, .92, 1.5], ['NOT A COMPANY.', GOLD, .92, 3]] },
    { t: 16, out: 21.3, from: 'left', glow: '40,130,220', lines: [['WE ARE PATIENTS', ICE, 1.1, 0], ['who learned the system by surviving it.', WHITE, .46, 1.1, 's']] },
    { t: 21.5, out: 26.8, from: 'right', glow: '200,140,40', lines: [['WE ARE CARE PARTNERS', GOLD, 1.1, 0], ['who held the line when no one else did.', WHITE, .46, 1.1, 's']] },
    { t: 27, out: 32.8, from: 'bottom', glow: '40,150,210', lines: [['WE ARE INDEPENDENT', WHITE, .9, 0], ['HEALTHCARE PROVIDERS', ICE, 1.02, .5], ['who stand with this cause.', WHITE, .46, 1.6, 's']] },
    { t: 33, out: 39.8, from: 'spin', glow: '180,40,40', lines: [['WE DON’T PRACTICE MEDICINE.', WHITE, .78, 0], ['WE DON’T SELL IT.', ICE, .78, 2], ['WE DON’T ANSWER TO COMPANIES THAT DO.', RED, .78, 4]] },
    { t: 40, out: 45.15, from: 'deep', glow: '210,150,40', lines: [['WE WILL TELL YOU THE TRUTH.', GOLD, .82, 0], ['SHOW YOU THE SOURCE.', WHITE, .82, 1.6], ['AND STAND BESIDE YOU.', ICE, .82, 3.2]] },
    { t: FINALE, out: 99, from: 'burst', glow: '60,170,240', logo: true, lines: [['WE ARE THE', WHITE, .62, 0], ['COLD ISCHEMIA FOUNDATION', ICE, 1.12, .12], ['Fighting for patients and the people who care for them.', GOLD, .4, 1.7, 's']] }
  ];
  var HITS = [4, 10, 11.5, 13, 16, 21.5, 27, 33, 35, 37, 40, 41.6, 43.2, FINALE];

  var css = '@font-face{font-family:"CIF Anton";src:url(fonts/anton-400-normal.woff2) format("woff2");font-display:swap}' +
    '.co,.co *{box-sizing:border-box}' +
    '.co:focus{outline:none}.co{position:fixed;inset:0;z-index:2147483200;background:#02040a;color:#fff;overflow:hidden;font-family:"Crimson Pro",Georgia,serif;transition:opacity .8s ease}' +
    '.co.bye{opacity:0;pointer-events:none}' +
    '.co canvas{position:absolute;inset:0;width:100%;height:100%}' +
    '.co-stage{position:absolute;inset:0;perspective:900px}' +
    '.co-sc{position:absolute;left:4vw;right:4vw;top:66px;bottom:92px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform-style:preserve-3d;transition:opacity .28s ease-in,transform .28s ease-in,filter .28s ease-in}' +
    '.co-sc.off{opacity:0;transform:scale(1.18);filter:blur(10px)}' +
    '.co-l{font-family:"CIF Anton","Bebas Neue",Impact,sans-serif;line-height:1.12;letter-spacing:.012em;transform-style:preserve-3d;text-shadow:0 0 .32em currentColor}' +
    '.co-l.s{font-family:"Crimson Pro",Georgia,serif;font-style:italic;font-weight:600;letter-spacing:0;line-height:1.3;margin-top:.45em;text-shadow:0 2px 18px #000}' +
    '.co-w{display:inline-block;white-space:nowrap;transform-style:preserve-3d}' +
    '.co-c{display:inline-block;opacity:0;will-change:transform,opacity;animation:coIn .62s cubic-bezier(.12,.9,.22,1.12) both}' +
    '@keyframes coIn{0%{opacity:0;transform:translate3d(var(--x),var(--y),var(--z)) rotateX(var(--rx)) rotateY(var(--ry)) rotateZ(var(--rz))}55%{opacity:1}100%{opacity:1;transform:none}}' +
    '.co-logo{display:block;width:min(34vh,40vw,300px);height:auto;margin:0 auto 2.2vh;filter:drop-shadow(0 0 40px rgba(80,180,255,.7));animation:coLogo 1.1s cubic-bezier(.1,.9,.2,1) both}' +
    '@keyframes coLogo{from{opacity:0;transform:scale(2.6)}to{opacity:1;transform:none}}' +
    '.co-foot{position:absolute;left:0;right:0;bottom:0;padding:12px 18px 16px;text-align:center;font:600 clamp(13px,1.5vw,17px)/1.35 "Crimson Pro",Georgia,serif;color:#e6eef7;background:linear-gradient(transparent,rgba(2,4,10,.92) 38%)}' +
    '.co-bar{position:absolute;left:0;bottom:0;height:3px;width:100%;background:' + GOLD + ';transform:scaleX(0);transform-origin:0 0}' +
    '.co-top{position:absolute;right:14px;top:14px;display:flex;gap:10px;z-index:3}' +
    '.co-b{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid rgba(255,255,255,.45);background:rgba(2,4,10,.72);color:#fff;font:500 13px/1 "IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;letter-spacing:.08em;cursor:pointer}' +
    '.co-b:hover,.co-b:focus-visible{background:#fff;color:#02040a;outline:3px solid ' + ICE + ';outline-offset:2px}' +
    '.co-gate{position:absolute;inset:0;overflow:auto;display:flex;flex-direction:column;align-items:center;justify-content:safe center;gap:2.6vh;padding:64px 20px 96px;text-align:center;transition:opacity .5s ease,transform .5s ease;z-index:2}' +
    '.co-gate.off{opacity:0;transform:scale(1.25);pointer-events:none}' +
    '.co-gate img{width:min(46vh,70vw,420px);height:auto;animation:coBeat 1.07s ease-in-out infinite}' +
    '@keyframes coBeat{0%,40%,100%{transform:scale(1)}10%{transform:scale(1.035)}25%{transform:scale(1.018)}}' +
    '.co-gate p{margin:0;font-size:clamp(19px,2.4vw,27px);line-height:1.35;color:#eaf3fb;max-width:32em}' +
    '.co-go{min-height:64px;padding:0 38px;border:0;border-radius:999px;background:' + GOLD + ';color:#0a0f1c;font:400 clamp(22px,2.6vw,30px)/1 "CIF Anton","Bebas Neue",Impact,sans-serif;letter-spacing:.05em;cursor:pointer;animation:coGlow 1.8s ease-in-out infinite}' +
    '.co-go:hover,.co-go:focus-visible{background:#fff;outline:3px solid ' + ICE + ';outline-offset:4px}' +
    '@keyframes coGlow{0%,100%{box-shadow:0 0 0 0 rgba(242,185,59,.6),0 0 40px rgba(242,185,59,.35)}50%{box-shadow:0 0 0 18px rgba(242,185,59,0),0 0 70px rgba(242,185,59,.6)}}' +
    '.co-vh{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}' +
    '.co-still{font-family:"CIF Anton","Bebas Neue",Impact,sans-serif;font-weight:400;font-size:clamp(34px,6vw,68px);line-height:1.12;margin:0}' +
    '@media (prefers-reduced-motion:reduce){.co *{animation:none!important}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var FULL = 'We are not your doctors. We are not a hospital, a clinic or a company. We are patients who learned the system by surviving it. ' +
    'We are care partners who held the line when no one else did. We are independent healthcare providers who stand with this cause. ' +
    'We don’t practice medicine. We don’t sell it. We don’t answer to companies that do. ' +
    'We will tell you the truth, show you the source, and stand beside you. We are the Cold Ischemia Foundation.';
  var root = document.createElement('div');
  root.className = 'co'; root.tabIndex = -1;
  root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', 'Who we are: a statement from the Cold Ischemia Foundation');
  root.innerHTML = '<canvas aria-hidden="true"></canvas><div class="co-stage" aria-hidden="true"></div>' +
    (reduce
      ? '<div class="co-gate"><h2 class="co-still"><span>We are not </span><span style="color:' + GOLD + '">your doctors.</span></h2><p>' + FULL.replace('We are not your doctors. ', '') + '</p><button type="button" class="co-go" data-skip>Enter the site</button></div>'
      : '<div class="co-gate"><img src="cold-ischemia-logo-clear.png" alt="Cold Ischemia Foundation" width="1000" height="714"><p>Before you go any further, you should know who we are.</p>' +
        '<button type="button" class="co-go" data-go>Enter with sound</button><p class="co-vh">' + FULL + '</p></div>') +
    '<div class="co-top"><button type="button" class="co-b" data-mute hidden>Mute</button><button type="button" class="co-b" data-skip>Skip</button></div>' +
    '<div class="co-foot">Education and advocacy only. Not medical advice. Talk with your care team. In an emergency, call 911.</div><div class="co-bar"></div>';
  document.body.insertBefore(root, document.body.firstChild);
  document.documentElement.style.overflow = 'hidden';

  var $ = function (q) { return root.querySelector(q); };
  var stage = $('.co-stage'), gate = $('.co-gate'), bar = $('.co-bar'), bMute = $('[data-mute]'), bGo = $('[data-go]'), cv = $('canvas'), cx = cv.getContext('2d');
  try { root.focus({ preventScroll: true }); } catch (e) {}

  var audio = null;
  if (!reduce) { audio = new Audio(); audio.preload = 'auto'; audio.src = 'cif-opening.mp3'; }

  /* ---------- clock: follows the music; falls back to a silent timer if sound is blocked or stalls ---------- */
  var running = false, useAudio = false, base = 0, last = 0, T = 0, stall = 0;
  function tick(now) {
    var dt = Math.min(.1, (now - last) / 1000); last = now;
    if (!running) return;
    if (useAudio) {
      var a = audio.currentTime;
      if (a > T + .001) { T = a; stall = 0; }
      else if (!audio.ended) { stall += dt; if (stall > 4) useAudio = false; }
      if (audio.ended) { useAudio = false; }
    } else T += dt;
  }

  /* ---------- letters ---------- */
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function vec(from, i, n) {
    var W = innerWidth, H = innerHeight, x = 0, y = 0, z = 0;
    if (from === 'left') { x = -W * rnd(.6, 1.1); y = rnd(-H, H) * .3; }
    else if (from === 'right') { x = W * rnd(.6, 1.1); y = rnd(-H, H) * .3; }
    else if (from === 'top') { y = -H * rnd(.6, 1); x = rnd(-W, W) * .15; }
    else if (from === 'bottom') { y = H * rnd(.6, 1); x = rnd(-W, W) * .15; }
    else if (from === 'burst') { var a = Math.random() * 6.283; x = Math.cos(a) * W * .7; y = Math.sin(a) * H * .7; }
    else if (from === 'spin') { x = (i < n / 2 ? -1 : 1) * W * rnd(.4, .8); z = -400; }
    else { z = 780; x = (i - n / 2) * 26; }
    return '--x:' + x.toFixed(0) + 'px;--y:' + y.toFixed(0) + 'px;--z:' + z + 'px;--rx:' + rnd(-160, 160).toFixed(0) + 'deg;--ry:' + rnd(-160, 160).toFixed(0) + 'deg;--rz:' + rnd(-70, 70).toFixed(0) + 'deg;';
  }
  function build(s) {
    var el = document.createElement('div'); el.className = 'co-sc';
    if (s.logo) { var im = document.createElement('img'); im.src = 'cold-ischemia-logo-mark.png'; im.alt = ''; im.className = 'co-logo'; im.style.borderRadius = '16%'; el.appendChild(im); }
    var late = Math.max(0, T - s.t);
    s.lines.forEach(function (L) {
      var d = document.createElement('div'); d.className = 'co-l' + (L[4] ? ' s' : ''); d.style.color = L[1]; d.dataset.k = L[2];
      var n = L[0].length, i = 0, step = L[4] ? .014 : .024;
      L[0].split(' ').forEach(function (w, wi, all) {
        var ws = document.createElement('span'); ws.className = 'co-w';
        w.split('').forEach(function (c) {
          var sp = document.createElement('span'); sp.className = 'co-c'; sp.textContent = c;
          sp.style.cssText = vec(L[4] ? 'bottom' : s.from, i, n) + 'animation-delay:' + (L[3] + i * step - late).toFixed(3) + 's'; ws.appendChild(sp); i++;
        });
        d.appendChild(ws); if (wi < all.length - 1) d.appendChild(document.createTextNode(' ')); i++;
      });
      el.appendChild(d);
    });
    stage.appendChild(el); fit(el); return el;
  }
  function fit(el) {                                   /* biggest size that fits the screen */
    var ls = [].slice.call(el.querySelectorAll('.co-l')), size = Math.min(innerWidth * .15, innerHeight * .25, 210), i;
    for (i = 0; i < 40; i++) {
      ls.forEach(function (l) { l.style.fontSize = Math.max(l.classList.contains('s') ? 19 : 0, size * l.dataset.k) + 'px'; });
      var h = 0, ok = true;
      [].forEach.call(el.children, function (c) { var m = getComputedStyle(c); h += c.offsetHeight + parseFloat(m.marginTop) + parseFloat(m.marginBottom); });
      [].forEach.call(el.querySelectorAll('.co-w'), function (w) { if (w.offsetWidth > el.clientWidth) ok = false; });
      if (ok && h <= el.clientHeight) break;
      size *= .93;
    }
  }

  /* ---------- background: drifting ice, heartbeat line, glow and shock rings on every hit ---------- */
  var P = [], W, H, dpr, rings = [], kick = 0, glow = '40,110,190', hi = 0;
  function size() { dpr = Math.min(devicePixelRatio || 1, 1.5); W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; cx.setTransform(dpr, 0, 0, dpr, 0, 0); [].forEach.call(stage.children, fit); }
  size(); addEventListener('resize', size);
  for (var q = 0; q < 110; q++) P.push({ x: Math.random(), y: Math.random(), z: rnd(.2, 1), r: rnd(0, 6.3) });
  function ecg(u) { u = u % 1; return u < .4 ? 0 : u < .44 ? -.25 * (u - .4) / .04 : u < .48 ? -.25 + 1.25 * (u - .44) / .04 : u < .53 ? 1 - 1.5 * (u - .48) / .05 : u < .57 ? -.5 + .5 * (u - .53) / .04 : 0; }
  function draw(now) {
    var hush = T > CUT && T < FINALE, sp = running ? (T > 33 ? 2.6 : T > 16 ? 1.7 : 1) : .6;
    kick *= .93;
    cx.fillStyle = '#02040a'; cx.fillRect(0, 0, W, H);
    if (!hush) {
      var g = cx.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, Math.max(W, H) * .62), al = .2 + kick * .38;
      g.addColorStop(0, 'rgba(' + glow + ',' + al.toFixed(3) + ')'); g.addColorStop(1, 'rgba(' + glow + ',0)'); cx.fillStyle = g; cx.fillRect(0, 0, W, H);
      cx.strokeStyle = 'rgba(143,220,255,.2)'; cx.lineWidth = 2; cx.beginPath();
      for (var x = 0; x <= W; x += 4) { var y = H * .5 - ecg(x / 420 + now / 1070 * .5) * H * .13; x ? cx.lineTo(x, y) : cx.moveTo(x, y); } cx.stroke();
      for (var i = 0; i < P.length; i++) {
        var p = P[i]; p.y -= .0007 * sp * p.z; p.x += .0002 * sp; p.r += .01 * p.z; if (p.y < -.03) { p.y = 1.03; p.x = Math.random(); } if (p.x > 1.03) p.x = -.03;
        var s = 1 + p.z * 3.4, X = p.x * W, Y = p.y * H; cx.save(); cx.translate(X, Y); cx.rotate(p.r); cx.fillStyle = i % 7 ? 'rgba(170,225,255,' + (.12 + p.z * .42) + ')' : 'rgba(242,185,59,.6)'; cx.beginPath(); cx.moveTo(0, -s * 1.7); cx.lineTo(s * .7, 0); cx.lineTo(0, s * 1.7); cx.lineTo(-s * .7, 0); cx.fill(); cx.restore();
      }
    }
    rings = rings.filter(function (r) { r.a += .028; if (r.a >= 1) return false; cx.strokeStyle = 'rgba(' + r.c + ',' + (1 - r.a) * .8 + ')'; cx.lineWidth = 10 * (1 - r.a) + 1; cx.beginPath(); cx.arc(W / 2, H / 2, Math.pow(r.a, .6) * Math.max(W, H) * .75, 0, 6.29); cx.stroke(); return true; });
    stage.style.transform = kick > .03 ? 'translate(' + (rnd(-1, 1) * kick * 9).toFixed(1) + 'px,' + (rnd(-1, 1) * kick * 9).toFixed(1) + 'px)' : 'none';
  }

  /* ---------- show ---------- */
  var cur = -1, els = [], alive = true;
  function frame(now) {
    if (!alive) return;
    tick(now); draw(now);
    if (running) {
      var want = -1; SCENES.forEach(function (s, i) { if (T >= s.t && T < s.out) want = i; });
      if (want !== cur) {
        els.forEach(function (e) { e.classList.add('off'); setTimeout(function () { e.remove(); }, 300); }); els = [];
        cur = want; if (want >= 0) { glow = SCENES[want].glow; els.push(build(SCENES[want])); }
      }
      while (hi < HITS.length && T >= HITS[hi]) { kick = 1; rings.push({ a: 0, c: glow }); hi++; }
      bar.style.transform = 'scaleX(' + Math.min(1, T / END) + ')';
      if (T >= END) finish();
    }
    requestAnimationFrame(frame);
  }
  if (!reduce) requestAnimationFrame(function (n) { last = n; frame(n); });

  function start() {
    if (running) return;
    gate.classList.add('off'); setTimeout(function () { gate.remove(); }, 520);
    bMute.hidden = false; root.focus({ preventScroll: true });
    var go = function (snd) { if (running) return; useAudio = snd; if (!snd) bMute.hidden = true; T = 0; running = true; };
    var p; try { audio.volume = 1; p = audio.play(); } catch (e) { go(false); return; }
    if (p && p.then) { p.then(function () { go(true); }, function () { go(false); }); setTimeout(function () { go(!audio.paused); }, 3500); } else go(true);
  }
  function finish() {
    if (!alive) return; alive = false; running = false;
    try { sessionStorage.setItem(KEY, '1'); } catch (e) {}
    if (audio && !audio.paused) { var f = setInterval(function () { audio.volume = Math.max(0, audio.volume - .1); if (audio.volume <= .01) { clearInterval(f); audio.pause(); } }, 45); }
    root.classList.add('bye'); document.documentElement.style.overflow = '';
    document.removeEventListener('keydown', key, true); removeEventListener('resize', size);
    setTimeout(function () { root.remove(); st.remove(); api.done = true; waiting.forEach(function (fn) { fn(); }); waiting = []; }, 820);
  }
  function key(e) {
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); finish(); return; }
    if (e.key === 'Tab') {
      var f = [].slice.call(root.querySelectorAll('button')).filter(function (b) { return !b.hidden && b.offsetParent !== null; }); if (!f.length) return;
      var i = f.indexOf(document.activeElement); e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
    }
  }
  document.addEventListener('keydown', key, true);
  document.addEventListener('visibilitychange', function () { if (!running || !useAudio) return; if (document.hidden) audio.pause(); else { stall = 0; audio.play().catch(function () { useAudio = false; }); } });
  root.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.hasAttribute('data-go')) start();
    else if (b.hasAttribute('data-skip')) finish();
    else if (b.hasAttribute('data-mute')) { audio.muted = !audio.muted; b.textContent = audio.muted ? 'Unmute' : 'Mute'; }
  });
})();
