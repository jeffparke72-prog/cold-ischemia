/* Cold Ischemia Foundation — "18 Holes" night-course scene.
   One animated canvas used in three places: the game's title screen, the homepage invitation and the homepage feature band.
   Usage: CIFCourse(canvas, {horizon:.44, shift:0}) -> {start, stop}. It pauses itself when off screen and draws one still
   frame when the visitor's device asks for reduced motion. */
(function () {
  'use strict';
  if (window.CIFCourse) return;
  window.CIFCourse = function (cv, opt) {
    opt = opt || {};
    var c = cv.getContext('2d'), W = 0, H = 0, raf = 0, on = false, vis = true, t0 = 0;
    var HZ = opt.horizon || .44, reduce = false, i;
    try { reduce = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
    var stars = [], ice = [], burst = [];
    for (i = 0; i < 110; i++) stars.push([Math.random(), Math.random(), Math.random() * 1.4 + .3, Math.random() * 6.3]);
    for (i = 0; i < 34; i++) ice.push([Math.random(), Math.random(), Math.random() * .8 + .3, Math.random() * 6.3]);
    function size() {
      var r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 1.75);
      if (!r.width) return;
      W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0);
    }
    /* s: 0 = at your feet, 1 = the far green */
    function P(s) {
      var z = 1 / (1 + s * 7), k = (z - .125) / .875;
      var shift = typeof opt.shift === 'function' ? opt.shift(W, H) : (opt.shift || 0);
      return { x: W * (.5 + shift) + Math.sin(s * 8.4 + .5) * W * .3 * (z + .05) * (1 - s * .3) , y: H * HZ + (H * 1.08 - H * HZ) * k + H * .035, z: z };
    }
    function ridge(base, amp, f, ph, col, line) {
      c.beginPath(); c.moveTo(0, H);
      for (var x = 0; x <= W + 8; x += 8) {
        var u = x / Math.max(W, 700), y = H * base - (Math.abs(Math.sin(u * f + ph)) * .65 + Math.abs(Math.sin(u * f * 2.3 + ph * 2)) * .35) * H * amp;
        c.lineTo(x, y);
      }
      c.lineTo(W, H); c.closePath(); c.fillStyle = col; c.fill();
      if (line) { c.strokeStyle = line; c.lineWidth = 1.2; c.stroke(); }
    }
    function lane(half, col) {
      var a = [], b = [], s, p;
      for (s = 0; s <= 1.001; s += .02) { p = P(s); a.push([p.x - half * W * p.z, p.y]); b.push([p.x + half * W * p.z, p.y]); }
      c.beginPath(); a.forEach(function (q, n) { n ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); });
      b.reverse().forEach(function (q) { c.lineTo(q[0], q[1]); }); c.closePath(); c.fillStyle = col; c.fill();
      return [a, b];
    }
    function draw(ms) {
      if (!W) return;
      var t = ms / 1000, s, p, n, g = c.createLinearGradient(0, 0, 0, H);
      g.addColorStop(0, '#040a18'); g.addColorStop(HZ * .7, '#0a2140'); g.addColorStop(HZ, '#17466a'); g.addColorStop(HZ + .001, '#0b2a2a'); g.addColorStop(1, '#061312');
      c.fillStyle = g; c.fillRect(0, 0, W, H);
      stars.forEach(function (q) { c.globalAlpha = .35 + .45 * Math.abs(Math.sin(t * .8 + q[3])); c.fillStyle = '#dff1ff'; c.fillRect(q[0] * W, q[1] * H * HZ * .9, q[2], q[2]); });
      c.globalAlpha = 1;
      /* aurora */
      c.save(); c.globalCompositeOperation = 'lighter';
      for (n = 0; n < 3; n++) {
        c.beginPath();
        var top = H * HZ * (.22 + n * .13), x;
        for (x = 0; x <= W + 20; x += 20) { var y = top + Math.sin(x / W * 5 + t * .25 + n * 1.7) * H * .05; x ? c.lineTo(x, y) : c.moveTo(x, y); }
        for (x = W + 20; x >= 0; x -= 20) c.lineTo(x, top + H * .2 + Math.sin(x / W * 4 + t * .2 + n) * H * .06);
        var ag = c.createLinearGradient(0, top - H * .05, 0, top + H * .24);
        ag.addColorStop(0, 'rgba(90,220,200,0)'); ag.addColorStop(.35, n === 1 ? 'rgba(110,190,255,.13)' : 'rgba(70,220,180,.11)'); ag.addColorStop(1, 'rgba(60,140,255,0)');
        c.fillStyle = ag; c.fill();
      }
      c.restore();
      ridge(HZ + .015, .15, 7, 1.1, '#0c2440', 'rgba(150,215,255,.32)');
      ridge(HZ + .03, .075, 12, 2.4, '#0a1c2e', 'rgba(150,215,255,.16)');
      g = c.createLinearGradient(0, H * HZ, 0, H); g.addColorStop(0, '#123c38'); g.addColorStop(1, '#071a19');
      c.fillStyle = g; c.fillRect(0, H * (HZ + .025), W, H);
      /* fairway */
      lane(.40, 'rgba(6,24,22,.65)'); lane(.345, '#c9a44c'); lane(.33, '#1d5b4c');
      for (n = 0; n < 26; n++) {
        var a = P(1 - n / 26), b = P(1 - (n + 1) / 26); if (n % 2) continue;
        c.beginPath(); c.moveTo(a.x - .33 * W * a.z, a.y); c.lineTo(a.x + .33 * W * a.z, a.y); c.lineTo(b.x + .33 * W * b.z, b.y); c.lineTo(b.x - .33 * W * b.z, b.y); c.closePath(); c.fillStyle = 'rgba(120,235,195,.1)'; c.fill();
      }
      /* final green glow */
      p = P(1); var gl = c.createRadialGradient(p.x, p.y, 0, p.x, p.y, Math.max(W, H) * .24);
      gl.addColorStop(0, 'rgba(255,220,130,' + (.62 + .12 * Math.sin(t * 2)) + ')'); gl.addColorStop(1, 'rgba(255,210,110,0)');
      c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = gl; c.fillRect(0, 0, W, H); c.restore();
      /* ball clock: 11 s down the course, 1.6 s celebration */
      var cyc = 12.6, u = reduce ? .30 : ((t - t0) % cyc) / 11, bs = Math.min(1, u);
      /* flags, far to near */
      for (n = 17; n >= 0; n--) {
        s = (n + .75) / 18.2; p = P(s); var side = n % 2 ? 1 : -1, fh = Math.min(H * .34, 330 * p.z * Math.min(1.25, H / 620)), fx = p.x + side * .235 * W * p.z, passed = bs > s;
        c.fillStyle = 'rgba(2,10,10,.5)'; c.beginPath(); c.ellipse(fx, p.y, fh * .11, fh * .032, 0, 0, 7); c.fill();
        c.strokeStyle = passed ? '#ffe9b0' : '#cbb98a'; c.lineWidth = Math.max(1, fh * .016); c.beginPath(); c.moveTo(fx, p.y); c.lineTo(fx, p.y - fh); c.stroke();
        var fw = fh * .42, wv = Math.sin(t * 3 + n) * fh * .035;
        c.beginPath(); c.moveTo(fx, p.y - fh); c.quadraticCurveTo(fx + fw * .5, p.y - fh + wv, fx + fw, p.y - fh * .84 + wv); c.lineTo(fx, p.y - fh * .68); c.closePath();
        c.fillStyle = passed ? '#f0b93a' : (n === 17 ? '#fff0c2' : '#b93446'); c.fill();
        if (fh > 46) { c.fillStyle = passed ? '#0b182c' : '#fff'; c.font = '700 ' + Math.round(fh * .15) + 'px "CIF Anton","Bebas Neue",Impact,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(n + 1, fx + fw * .32, p.y - fh * .835 + wv * .5); }
      }
      /* ball with trail */
      if (u <= 1) {
        for (n = 14; n >= 0; n--) {
          s = Math.max(0, bs - n * .007); p = P(s); var hop = Math.abs(Math.sin(s * Math.PI * 9)) * 74 * p.z, r = Math.max(1.6, 25 * p.z * Math.min(1.1, W / 700 + .35));
          if (n === 0) {
            c.fillStyle = 'rgba(0,8,8,.45)'; c.beginPath(); c.ellipse(p.x, p.y, r, r * .34, 0, 0, 7); c.fill();
            var bg = c.createRadialGradient(p.x - r * .35, p.y - hop - r * 1.35, r * .1, p.x, p.y - hop - r, r); bg.addColorStop(0, '#fff'); bg.addColorStop(.72, '#e9f4fb'); bg.addColorStop(1, '#8fb6cc');
            c.fillStyle = bg; c.beginPath(); c.arc(p.x, p.y - hop - r, r, 0, 7); c.fill();
          } else { c.fillStyle = 'rgba(160,225,255,' + (.24 * (1 - n / 15)) + ')'; c.beginPath(); c.arc(p.x, p.y - hop - r, r * (1 - n / 20), 0, 7); c.fill(); }
        }
        burst = [];
      } else if (!reduce) {
        if (!burst.length) for (n = 0; n < 60; n++) { var an = Math.random() * 6.3, v = 40 + Math.random() * 190; burst.push([Math.cos(an) * v, Math.sin(an) * v - 70, Math.random() < .5 ? '#ffe08a' : '#a8e6ff']); }
        var k = (u - 1) * 11; p = P(1);
        burst.forEach(function (q) { c.globalAlpha = Math.max(0, 1 - k / 1.5); c.fillStyle = q[2]; c.beginPath(); c.arc(p.x + q[0] * k, p.y + q[1] * k + 90 * k * k, 2.6, 0, 7); c.fill(); });
        c.globalAlpha = 1;
      }
      ice.forEach(function (q) { var y = ((q[1] + t * .02 * q[2]) % 1) * H, x = q[0] * W + Math.sin(t * .5 + q[3]) * 14, z = 2 + q[2] * 3; c.save(); c.translate(x, y); c.rotate(q[3] + t * .4 * q[2]); c.fillStyle = 'rgba(190,232,255,' + (.22 + q[2] * .3) + ')'; c.beginPath(); c.moveTo(0, -z * 1.6); c.lineTo(z * .7, 0); c.lineTo(0, z * 1.6); c.lineTo(-z * .7, 0); c.fill(); c.restore(); });
    }
    function loop(ms) { if (!on) return; if (!t0) t0 = ms / 1000; if (vis && !document.hidden) draw(ms); if (!reduce) raf = requestAnimationFrame(loop); }
    var ro = window.ResizeObserver ? new ResizeObserver(function () { size(); if (on && reduce) draw(900); }) : null;
    if (ro) ro.observe(cv); else addEventListener('resize', size);
    if (window.IntersectionObserver) new IntersectionObserver(function (e) { vis = e[e.length - 1].isIntersecting; }).observe(cv);
    return {
      start: function () { if (on) return; on = true; size(); draw(900); raf = requestAnimationFrame(loop); },
      stop: function () { on = false; cancelAnimationFrame(raf); }
    };
  };
})();
