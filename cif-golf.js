/* Cold Ischemia Foundation — homepage invitation to "18 Holes Through the System" (/18-holes/).
   1. Pop-up: opens once per visit, after the opening statement and the introduction video have been closed.
      It holds a real putt: sink it and you walk onto the course. Test it any time with index.html?golf=now
   2. Feature band: animates the night course behind <section class="g18" id="play">.
   Turn the pop-up off by setting POPUP to false. */
(function () {
  'use strict';
  var POPUP = true, KEY = 'cifGolfSeen', GAME = '18-holes/', DELAY = 900;
  var qs = '', reduce = false, seen = false, done = 0, dlg, scene, putt, last;
  try { qs = new URLSearchParams(location.search).get('golf') || ''; } catch (e) {}
  try { reduce = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  try { seen = sessionStorage.getItem(KEY) === '1'; } catch (e) {}
  try { done = JSON.parse(localStorage.getItem('cif_18holes_state_v1')).stats.filter(function (s) { return s.completed; }).length; } catch (e) {}
  var going = done > 0 && done < 18, CTA = going ? 'Resume your round' : 'Tee off';

  /* ---------- feature band ---------- */
  function band() {
    var b = document.querySelector('.g18'); if (!b) return;
    var cv = b.querySelector('canvas'), a = b.querySelector('.g18-go');
    if (going && a) a.textContent = CTA + ' · ' + done + ' of 18 cleared';
    if (window.CIFCourse) CIFCourse(cv, { horizon: .4, shift: function (w) { return w > 800 ? .2 : 0; } }).start();
  }

  /* ---------- pop-up ---------- */
  function build() {
    dlg = document.createElement('div');
    dlg.className = 'cifg'; dlg.hidden = true;
    dlg.innerHTML = '<div class="cifg-bg" data-x></div>' +
      '<div class="cifg-box" role="dialog" aria-modal="true" aria-labelledby="cifg-h">' +
      '<canvas class="cifg-sc" aria-hidden="true"></canvas><div class="cifg-sh"></div>' +
      '<button type="button" class="cifg-x" data-x aria-label="Close and stay on the homepage">✕</button>' +
      '<div class="cifg-in"><h2 id="cifg-h"><b>18 holes.</b>One broken system.<br>Can you beat it?</h2>' +
      '<p>Putt past red tape, gatekeepers and sponsor sand. Answer right and the ball stays down. Answer wrong and you’re back at the tee.</p>' +
      '<div class="cifg-act"><a class="cifg-go" href="' + GAME + '">' + CTA + '</a><button type="button" class="cifg-no" data-x>Maybe later</button></div>' +
      '<small>Free · No sign-up · Plays on your phone</small>' +
      '<div class="cifg-more"><a href="webinar.html"><b>Free live webinar</b>Tue &amp; Thu, 8 PM Eastern</a><a href="command-center.html"><b>Free tools</b>Letters, complaints, contacts</a></div></div>' +
      '<div class="cifg-green"><canvas aria-hidden="true"></canvas><div class="cifg-hint">Sink this putt to walk onto the course. Drag the ball back and let go.</div></div></div>';
    document.body.appendChild(dlg);
    dlg.addEventListener('click', function (e) { if (e.target.closest('[data-x]')) close(); });
    document.addEventListener('keydown', function (e) {
      if (dlg.hidden) return;
      if (e.key === 'Escape') { close(); return; }
      if (e.key !== 'Tab') return;
      var f = [].slice.call(dlg.querySelectorAll('button,a[href]')), n = f.indexOf(document.activeElement);
      if (n < 0 || (e.shiftKey && n === 0) || (!e.shiftKey && n === f.length - 1)) { e.preventDefault(); f[e.shiftKey ? f.length - 1 : 0].focus(); }
    });
  }
  function busy() {                                   /* another pop-up is on screen */
    var i = document.querySelector('.cifp'), x = document.querySelector('.xp');
    return (i && !i.hidden) || (x && !x.hidden && x.classList.contains('on'));
  }
  function open() {
    if (!dlg) build();
    if (!dlg.hidden || busy()) return;
    try { sessionStorage.setItem(KEY, '1'); } catch (e) {}
    last = document.activeElement; dlg.hidden = false; document.documentElement.style.overflow = 'hidden';
    if (window.CIFCourse) { scene = scene || CIFCourse(dlg.querySelector('.cifg-sc'), { horizon: .36, shift: function (w) { return w > 700 ? .2 : 0; } }); scene.start(); }
    putt = putt || Putt(dlg.querySelector('.cifg-green canvas'), dlg.querySelector('.cifg-hint')); putt.start();
    requestAnimationFrame(function () { requestAnimationFrame(function () { dlg.classList.add('on'); }); });
    setTimeout(function () { dlg.querySelector('.cifg-go').focus({ preventScroll: true }); }, 80);
  }
  function close() {
    dlg.classList.remove('on'); document.documentElement.style.overflow = '';
    setTimeout(function () { dlg.hidden = true; if (scene) scene.stop(); putt.stop(); }, reduce ? 0 : 420);
    try { last && last.focus && last.focus({ preventScroll: true }); } catch (e) {}
  }

  /* ---------- the putt ---------- */
  function Putt(cv, hint) {
    var c = cv.getContext('2d'), W = 0, H = 0, on = false, raf = 0, t = 0, prev = 0, tries = 0, state = 'idle', wait = 0, bits = [];
    var b = { x: 0, y: 0, vx: 0, vy: 0, s: 1 }, drag = null, R = 11;
    function tee() { return { x: Math.max(96, W * .24), y: H * .56 }; }
    function cup() { return { x: W - Math.max(46, W * .1), y: H * .56, r: 19 + Math.min(tries, 3) * 4 }; }
    function size() { var r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); reset(); }
    function reset() { var p = tee(); b.x = p.x; b.y = p.y; b.vx = b.vy = 0; b.s = 1; state = 'idle'; }
    function at(e) { var r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }
    function hit(vx, vy) { b.vx = vx; b.vy = vy; state = 'roll'; hint.textContent = 'Rolling…'; }
    cv.addEventListener('pointerdown', function (e) { if (state !== 'idle') return; var p = at(e); drag = { x: p.x, y: p.y, dx: 0, dy: 0 }; try { cv.setPointerCapture(e.pointerId); } catch (x) {} e.preventDefault(); });
    cv.addEventListener('pointermove', function (e) { if (!drag) return; var p = at(e); drag.dx = drag.x - p.x; drag.dy = drag.y - p.y; });
    function up() {
      if (!drag) return; var d = drag, m = Math.hypot(d.dx, d.dy); drag = null;
      var k = cup(), dist = k.x - b.x;
      if (m < 8) { hit(Math.sqrt(2 * 210 * dist) * 1.06, 0); return; }        /* a simple tap plays a tidy putt */
      var pw = Math.min(1, m / Math.min(110, W * .22)); hit(d.dx / m * pw * Math.sqrt(2 * 210 * dist) * 1.45, d.dy / m * pw * 420);
    }
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', function () { drag = null; });
    function step(dt) {
      var k = cup(), v = Math.hypot(b.vx, b.vy), dx = k.x - b.x, dy = k.y - b.y, d = Math.hypot(dx, dy);
      if (state === 'roll') {
        if (d < k.r && v < 620) { state = 'in'; wait = 0; for (var i = 0; i < 70; i++) { var a = Math.random() * 6.3, q = 50 + Math.random() * 230; bits.push([k.x, k.y - 20, Math.cos(a) * q, Math.sin(a) * q - 130, Math.random() < .5 ? '#ffd873' : '#9fe3ff']); } hint.textContent = 'In the cup. Welcome to the course.'; return; }
        if (d < k.r * 2.4) { b.vx += dx / d * 520 * dt; b.vy += dy / d * 520 * dt; }
        var f = Math.max(0, v - 210 * dt) / (v || 1); b.vx *= f; b.vy *= f; b.x += b.vx * dt; b.y += b.vy * dt;
        if (b.x > W - R - 6) { b.x = W - R - 6; b.vx *= -.55; } if (b.x < R + 6) { b.x = R + 6; b.vx *= -.55; }
        if (b.y > H - R - 6) { b.y = H - R - 6; b.vy *= -.6; } if (b.y < R + 6) { b.y = R + 6; b.vy *= -.6; }
        if (v < 6) { state = 'miss'; wait = 0; tries++; hint.textContent = tries === 1 ? 'Close. The ball goes back to the tee. Try again.' : 'Try again. We made the cup a little bigger for you.'; }
      } else if (state === 'miss') { wait += dt; if (wait > .7) reset(); }
      else if (state === 'in') { wait += dt; b.x += (k.x - b.x) * .3; b.y += (k.y - b.y) * .3; b.s = Math.max(0, 1 - wait * 4); if (wait > 1.15 && wait < 90) { wait = 99; location.href = GAME; } }
      bits.forEach(function (p) { p[0] += p[2] * dt; p[1] += p[3] * dt; p[3] += 420 * dt; });
    }
    function draw() {
      var g = c.createLinearGradient(0, 0, 0, H), k = cup(), i; g.addColorStop(0, '#2a7a63'); g.addColorStop(1, '#1b5647'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      for (i = 0; i * 44 < W; i += 2) { c.fillStyle = 'rgba(255,255,255,.045)'; c.fillRect(i * 44, 0, 44, H); }
      c.fillStyle = '#04100f'; c.beginPath(); c.ellipse(k.x, k.y, k.r, k.r * .82, 0, 0, 7); c.fill(); c.strokeStyle = '#e8b84a'; c.lineWidth = 2.5; c.stroke();
      c.strokeStyle = '#f3e3b4'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(k.x, k.y); c.lineTo(k.x, k.y - H * .46); c.stroke();
      var w = Math.sin(t * 3) * 2; c.fillStyle = '#e8b84a'; c.beginPath(); c.moveTo(k.x, k.y - H * .46); c.lineTo(k.x - 34, k.y - H * .46 + 10 + w); c.lineTo(k.x, k.y - H * .46 + 21); c.fill();
      if (state === 'idle') {
        var p = tee(); c.strokeStyle = 'rgba(255,255,255,' + (reduce ? .5 : .3 + .25 * Math.sin(t * 4)) + ')'; c.lineWidth = 2; c.beginPath(); c.arc(p.x, p.y, R + 8, 0, 7); c.stroke();
        if (drag) {
          var m = Math.hypot(drag.dx, drag.dy) || 1, l = Math.min(1, m / Math.min(110, W * .22)) * W * .4;
          c.setLineDash([7, 7]); c.strokeStyle = '#ffe08a'; c.lineWidth = 3; c.beginPath(); c.moveTo(b.x, b.y); c.lineTo(b.x + drag.dx / m * l, b.y + drag.dy / m * l); c.stroke(); c.setLineDash([]);
        } else if (!reduce) {                                       /* ghost: shows the pull-back */
          var u = (t % 2.4) / 2.4; if (u < .7) { c.globalAlpha = .75 * (1 - u / .7); c.fillStyle = '#fff'; c.beginPath(); c.arc(b.x - 18 - u * 62, b.y, 7, 0, 7); c.fill(); c.globalAlpha = 1; }
          c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 2; c.beginPath(); c.moveTo(b.x - 26, b.y); c.lineTo(b.x - 66, b.y); c.moveTo(b.x - 58, b.y - 6); c.lineTo(b.x - 66, b.y); c.lineTo(b.x - 58, b.y + 6); c.stroke();
        }
      }
      if (b.s > 0) { c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(b.x + 3, b.y + 5, R * b.s, R * .8 * b.s, 0, 0, 7); c.fill(); g = c.createRadialGradient(b.x - 4, b.y - 4, 1, b.x, b.y, R); g.addColorStop(0, '#fff'); g.addColorStop(1, '#b8d2df'); c.fillStyle = g; c.beginPath(); c.arc(b.x, b.y, R * b.s, 0, 7); c.fill(); }
      bits.forEach(function (p) { c.fillStyle = p[4]; c.fillRect(p[0], p[1], 5, 5); });
    }
    function loop(ms) { if (!on) return; var dt = Math.min(.033, (ms - prev) / 1000 || 0); prev = ms; t += dt; step(dt / 2); step(dt / 2); draw(); raf = requestAnimationFrame(loop); }
    addEventListener('resize', function () { if (on) size(); });
    addEventListener('pageshow', function (e) { if (e.persisted) { bits = []; reset(); } });
    return { start: function () { if (on) return; on = true; size(); if (W < 700) hint.textContent = 'Drag the ball back and let go'; raf = requestAnimationFrame(loop); }, stop: function () { on = false; cancelAnimationFrame(raf); } };
  }

  /* ---------- boot ---------- */
  function boot() {
    band();
    if (qs === 'now') { setTimeout(open, 200); return; }
    if (!POPUP || seen) return;
    var fired = false, go = function () { if (fired) return; fired = true; setTimeout(open, DELAY); };
    if (window.cifIntroClosed) go(); else document.addEventListener('cif-intro-closed', go);
  }
  if (document.readyState === 'complete') boot(); else window.addEventListener('load', boot);
})();
