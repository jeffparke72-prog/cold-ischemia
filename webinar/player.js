/* The Cold Window: scheduled "live" webinar player.
   Sessions run on a fixed schedule (CW_CONFIG.sessions). During a session every viewer is synced to the same
   moment. Outside sessions the page shows registration and a countdown. ?preview=1 plays on demand. */
(function () {
  'use strict';
  var CFG = window.CW_CONFIG;
  var $ = function (id) { return document.getElementById(id); };
  var KEY = 'cifcw2_';
  var store = { get: function (k, d) { try { var v = localStorage.getItem(KEY + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(KEY + k, JSON.stringify(v)); } catch (e) {} } };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function fmt(t) { t = Math.max(0, Math.round(t)); var h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), s = t % 60; return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(s).padStart(2, '0'); }
  function when(iso, opt) { return new Date(iso).toLocaleString(undefined, opt || { weekday: 'long', month: 'long', day: 'numeric', hour: 'numeric', minute: '2-digit', timeZoneName: 'short' }); }

  var params = new URLSearchParams(location.search);
  var PREVIEW = params.get('preview') === '1';
  var S, M = {}, flat = [], plan = [], total = 0;
  /* Each scheduled session can have its own episode in webinar/episodes/<date>/. Pick the session in progress
     (or about to start), otherwise the next one; ?ep=YYYY-MM-DD forces one. Sessions without an episode play the default program. */
  var EP = (function () {
    var f = params.get('ep'); if (f && /^\d{4}-\d{2}-\d{2}$/.test(f)) return f;
    var now = Date.now(), L = CFG.sessions || [], pick = null;
    for (var i = 0; i < L.length; i++) { var t = Date.parse(L[i]); if (now < t + 90 * 60000) { pick = L[i]; break; } }
    var tp = pick && CFG.topics && CFG.topics[pick];
    return tp && tp.ep ? tp.date : '';
  })();
  var BASE = EP ? 'webinar/episodes/' + EP + '/' : 'webinar/';
  var SKEY = 'state' + (EP ? '_' + EP : '');
  var reg = store.get('reg', null), state = store.get(SKEY, { idx: 0, seen: {}, answers: {}, tips: {}, polls: {}, plan: {} });
  var mode = 'idle', idx = -1, playing = false, raf = 0, speed = 1, cc = true, vis = null, liveSession = null;
  var au = $('au');
  var pres = new CIFPresenter($('pv'), 'webinar/presenter.jpg');
  function save() { store.set(SKEY, state); }

  // Works with the site's existing forms backend (cif-forms-apps-script.gs) with no redeploy:
  // questions use the "question" form, everything else the contact form. The backend emails Jeff (reply-to the viewer)
  // and sends the viewer a thank-you that quotes their message, which is how the action plan reaches them.
  function pulses() {
    var out = flat.filter(function (sc) { return sc.poll && state.polls[sc.id] !== undefined; }).map(function (sc) { return '• ' + sc.poll.p + ' → ' + sc.poll.o[state.polls[sc.id]]; });
    return out.length ? '\n\nLive pulse answers:\n' + out.join('\n') : '';
  }
  function send(data) {
    var a = data.action, sessTxt = data.session ? when(data.session) : (data.action === 'register' && CFG.encoreEvery ? 'whenever suits me (a new session starts every ' + CFG.encoreEvery + ' minutes)' : 'on demand'), p = { name: data.name, email: data.email, page: 'webinar.html' };
    if (a === 'question') {
      p.formType = 'question';
      p.page = 'webinar.html, The Cold Window' + (data.scene ? ' (during "' + data.scene + '")' : '');
      p.message = data.question + (data.instant ? '\n\nInstant answer shown on screen:\n' + data.instant : '\n\n(No instant answer was available.)') + '\n\nSession: ' + sessTxt + pulses();
    } else if (a === 'register') {
      p.formType = 'contact'; p.category = data.volunteer ? 'volunteer' : 'general';
      p.subject = 'Registered for The Cold Window, ' + sessTxt;
      p.message = 'I registered for The Cold Window webinar.\nSession: ' + sessTxt + '\nJoin at: ' + CFG.url + '\nI am: ' + (data.role || 'not given') + '\nInterested in volunteering: ' + (data.volunteer ? 'yes' : 'no');
    } else if (a === 'plan') {
      p.formType = 'contact'; p.category = 'patient';
      p.subject = 'My Cold Window action plan';
      p.message = 'My action plan from The Cold Window:\n\n' + data.detail + pulses();
    } else if (a === 'volunteer') {
      p.formType = 'contact'; p.category = 'volunteer';
      p.subject = 'Volunteer interest from The Cold Window';
      p.message = data.detail + pulses();
    } else return Promise.resolve();
    if (window.cifSend) return window.cifSend(p);
    return Promise.reject(new Error('offline'));
  }

  /* ---------- timeline ---------- */
  function hold(sc) { return sc.q ? CFG.quizHold : sc.poll ? CFG.pollHold : CFG.gap; }
  function dur(sc) { return (M[sc.id] && M[sc.id].d) || Math.max(6, sc.say.split(/\s+/).length / 2.1); }
  function build() {
    var t = 0;
    S.chapters.forEach(function (c, ci) { c.scenes.forEach(function (sc) { sc.ci = ci; sc.ct = c.title; sc.t0 = t; sc.d = dur(sc); t += sc.d + hold(sc); flat.push(sc); }); });
    total = t;
  }
  function locate(t) { for (var i = flat.length - 1; i >= 0; i--) if (t >= flat[i].t0) return i; return 0; }
  function sessionWindow(iso) { var s = new Date(iso).getTime(); return [s, s + total * 1000 + 30000]; }
  /* Premieres (CFG.sessions) can be joined at any point while they run. Encores start every CFG.encoreEvery
     minutes between CFG.encoreFrom and CFG.encoreUntil; a viewer can join an encore up to CFG.joinMinutes
     after it starts, otherwise the page holds them in the lobby for the next one. */
  function isPremiere(iso) { return CFG.sessions.indexOf(iso) >= 0; }
  function encoreAt(t) { if (!CFG.encoreEvery) return null; var step = CFG.encoreEvery * 60000, a = Date.parse(CFG.encoreFrom), b = Date.parse(CFG.encoreUntil); if (t < a || t > b) return null; var e = a + Math.floor((t - a) / step) * step; return CFG.sessions.some(function (p) { var d = e - Date.parse(p); return d > -step && d < total * 1000; }) ? null : e; }
  function nextEncores(now, n) { var out = [], step = (CFG.encoreEvery || 0) * 60000; if (!step) return out; var a = Date.parse(CFG.encoreFrom), b = Date.parse(CFG.encoreUntil), t = now < a ? a : a + Math.ceil((now - a) / step) * step;
    while (out.length < n && t <= b) { var iso = new Date(t).toISOString().replace('.000', ''); var clash = CFG.sessions.some(function (p) { var d = t - Date.parse(p); return d > -step && d < total * 1000; }); if (!clash) out.push(iso); t += step; } return out; }
  function currentSession(now) {
    for (var i = 0; i < CFG.sessions.length; i++) { var w = sessionWindow(CFG.sessions[i]); if (now >= w[0] - CFG.lobbyMinutes * 60000 && now < w[1]) return CFG.sessions[i]; }
    var e = encoreAt(now); if (e != null && now - e < CFG.joinMinutes * 60000) return new Date(e).toISOString().replace('.000', '');
    var nx = nextEncores(now, 1)[0]; if (nx && Date.parse(nx) - now <= (CFG.encoreEvery - CFG.joinMinutes) * 60000) return nx;
    return null;
  }
  function topic(iso) { return (CFG.topics && iso && CFG.topics[iso]) || null; }
  function topicName(iso) { var t = topic(iso); return t ? t.title : ''; }
  function nextSession(now) { var c = [], p; for (var i = 0; i < CFG.sessions.length; i++) if (Date.parse(CFG.sessions[i]) > now) { c.push(CFG.sessions[i]); break; } var e = nextEncores(now, 1)[0]; if (e) c.push(e); c.sort(function (a, b) { return Date.parse(a) - Date.parse(b); }); return c[0] || null; }

  Promise.all([fetch(BASE + 'script.json').then(function (r) { return r.json(); }), fetch(BASE + 'audio/manifest.json').then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; })]).then(function (res) {
    S = res[0]; M = res[1]; build(); initPage();
  });

  /* ---------- landing ---------- */
  function initPage() {
    if (EP) { var pn = $('pname'); if (pn) pn.innerHTML = '<b>The Cold Window</b><span>Cold Ischemia Foundation</span>'; }
    if (EP && S.title) {
      var hk = document.querySelector('.hero .k'), h1 = document.querySelector('.hero h1'), le = document.querySelector('.hero .lede');
      var d = EP.split('-'), dl = new Date(Date.UTC(+d[0], +d[1] - 1, +d[2], 12)).toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', timeZone: 'UTC' });
      if (hk) hk.textContent = 'This session \u00b7 ' + dl + ' \u00b7 8 PM Eastern \u00b7 Free';
      if (h1) { var tt = S.title.split(':'); h1.innerHTML = esc(tt[0]) + (tt[1] ? ':<em>' + esc(tt.slice(1).join(':')) + '</em>' : ''); h1.classList.add('ep'); }
      if (le && S.subtitle) le.textContent = S.subtitle + '. Presented by Jeff A. Parke. Ask questions while it plays and get answers back.';
      var wy = document.querySelector('.whatyou');
      if (wy && S.learn) wy.innerHTML = S.learn.map(function (x) { return '<div><b>' + esc(x[0]) + '</b>' + esc(x[1]) + '</div>'; }).join('');
    }
    $('runtime').textContent = 'About ' + Math.round(total / 60) + ' minutes';
    renderSessions(); renderRegistered(); tickLanding(); setInterval(tickLanding, 1000);
    buildChips();
    if (PREVIEW) { $('previewBar').hidden = false; }
  }
  function renderSessions() {
    var now = Date.now(), first = true, prem = CFG.sessions.filter(function (iso) { return sessionWindow(iso)[1] >= now; }).slice(0, 6), enc = nextEncores(now, 3);
    function opt(iso, tag) { var chk = first && !(first = false); return '<label class="sess"><input type="radio" name="sess" value="' + iso + '"' + (chk ? ' checked' : '') + '><span><b>' + esc(when(iso, { weekday: 'short', month: 'short', day: 'numeric' })) + '</b>' + esc(when(iso, { hour: 'numeric', minute: '2-digit', timeZoneName: 'short' })) + (tag ? ' · ' + tag : '') + (topicName(iso) ? '<i class="stitle">' + (topic(iso).type !== 'Regular' ? '<em>' + esc(topic(iso).type) + '</em> ' : '') + esc(topicName(iso)) + '</i>' : '') + '</span></label>'; }
    var all = prem.map(function (iso) { return [iso, CFG.encoreEvery ? 'premiere' : '']; }).concat(enc.map(function (iso) { return [iso, 'encore']; })).sort(function (a, b) { return Date.parse(a[0]) - Date.parse(b[0]); });
    var h = all.map(function (x) { return opt(x[0], x[1]); }).join('');
    if (CFG.encoreEvery) h += '<label class="sess"><input type="radio" name="sess" value=""' + (first ? ' checked' : '') + '><span><b>Whenever suits me</b>A new session starts every ' + CFG.encoreEvery + ' minutes</span></label>';
    $('sessList').innerHTML = h;
  }
  function renderRegistered() {
    var on = !!reg; $('regForm').hidden = on; $('regDone').hidden = !on;
    if (on) {
      $('regName').textContent = reg.name.split(' ')[0];
      // A seat saved under an earlier schedule (an encore time, or "whenever") moves to the next live session.
      if (!reg.session || CFG.sessions.indexOf(reg.session) < 0 || sessionWindow(reg.session)[1] < Date.now()) { var nx = nextSession(Date.now()); if (nx) { reg.session = nx; store.set('reg', reg); } }
      $('regWhen').textContent = reg.session ? (topicName(reg.session) ? '“' + topicName(reg.session) + '”, ' : '') + when(reg.session) + (CFG.scheduleText ? ' (we go live ' + CFG.scheduleText.replace(' · ', ' at ') + ')' : '') : (CFG.scheduleText || 'the next session');
      $('gcal').href = gcal(reg.session || nextSession(Date.now()));
      ['qName', 'qEmail'].forEach(function (id, i) { if ($(id) && !$(id).value) $(id).value = i ? reg.email : reg.name; });
    }
  }
  function gcal(iso) {
    if (!iso) return '#';
    var s = new Date(iso), e = new Date(s.getTime() + 3600000); // calendar holds the full 8 to 9 PM hour
    var f = function (d) { return d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); };
    return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent((topicName(iso) ? topicName(iso) + ' · ' : '') + 'Cold Ischemia Foundation webinar') + '&dates=' + f(s) + '/' + f(e) + '&details=' + encodeURIComponent('Join at ' + CFG.url) + '&location=' + encodeURIComponent(CFG.url);
  }
  $('icsBtn').onclick = function () {
    var iso = (reg && reg.session) || nextSession(Date.now()); if (!iso) return;
    var s = new Date(iso), e = new Date(s.getTime() + 3600000), f = function (d) { return d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); };
    var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Cold Ischemia Foundation//Webinar//EN', 'BEGIN:VEVENT', 'UID:' + f(s) + '@coldischemia.foundation', 'DTSTAMP:' + f(new Date()), 'DTSTART:' + f(s), 'DTEND:' + f(e),
      'SUMMARY:' + (topicName(iso) ? topicName(iso).replace(/([,;])/g, '\\$1') + ' · ' : '') + 'Cold Ischemia Foundation webinar', 'DESCRIPTION:Join at ' + CFG.url, 'URL:' + CFG.url, 'BEGIN:VALARM', 'TRIGGER:-PT30M', 'ACTION:DISPLAY', 'DESCRIPTION:The Cold Ischemia Foundation webinar starts in 30 minutes', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' })); a.download = 'the-cold-window.ics'; document.body.appendChild(a); a.click(); a.remove();
  };
  $('regForm').onsubmit = function (e) {
    e.preventDefault();
    var f = $('regForm'), sess = (f.querySelector('input[name=sess]:checked') || {}).value || '';
    var d = { action: 'register', name: f.rname.value.trim(), email: f.remail.value.trim(), role: f.rrole.value, volunteer: f.rvol.checked, session: sess };
    if (!d.name || !/^\S+@\S+\.\S+$/.test(d.email)) { $('regMsg').textContent = 'Please enter your name and a valid email.'; return; }
    $('regBtn').disabled = true; $('regMsg').textContent = 'Saving your seat…';
        send(d).catch(function () {}).then(function () { reg = d; store.set('reg', reg); $('regMsg').textContent = ''; $('regBtn').disabled = false; renderRegistered(); });
  };
  $('changeReg').onclick = function () { reg = null; store.set('reg', null); renderRegistered(); };

  function tickLanding() {
    if (mode === 'live' || mode === 'demand') return;
    var now = Date.now(), cur = currentSession(now), nxt = nextSession(now);
    var live = cur && now >= new Date(cur).getTime();
    $('liveBanner').hidden = !cur;
    if (cur) {
      $('liveTitle').textContent = live ? 'Live now' : 'Next session starts at ' + when(cur, { hour: 'numeric', minute: '2-digit' });
      $('liveSub').textContent = (topicName(cur) ? topicName(cur) + ' · ' : '') + (live ? 'Session started ' + when(cur, { hour: 'numeric', minute: '2-digit', timeZoneName: 'short' }) + '. You\'ll join where it is right now.' : 'The doors are open. It begins at ' + when(cur, { hour: 'numeric', minute: '2-digit', timeZoneName: 'short' }) + '.');
      $('joinBtn').textContent = live ? '▶ Join live' : 'Enter the room';
    }
    var target = nxt && (!cur || nxt !== cur) ? nxt : null;
    if (!cur && target) {
      var ms = new Date(target).getTime() - now, d = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5), m = Math.floor(ms % 36e5 / 6e4), s = Math.floor(ms % 6e4 / 1e3);
      $('cdWhen').textContent = when(target) + (topicName(target) ? ' · ' + topicName(target) : '');
      $('cd').innerHTML = [[d, 'days'], [h, 'hours'], [m, 'min'], [s, 'sec']].map(function (x) { return '<div><b>' + String(x[0]).padStart(2, '0') + '</b><span>' + x[1] + '</span></div>'; }).join('');
      $('countdown').hidden = false;
    } else $('countdown').hidden = true;
    var over = !cur && !nxt;
    if ($('runtime2')) $('runtime2').textContent = CFG.encoreEvery ? 'A new session every ' + CFG.encoreEvery + ' minutes' : (CFG.scheduleText || CFG.sessions.length + ' sessions');
    $('endedNote').hidden = !over;
    if (over && CFG.replayAfter) { $('replayBtn').hidden = false; }
  }
  $('joinBtn').onclick = function () { var cur = currentSession(Date.now()); if (cur) startLive(cur); };
  $('replayBtn').onclick = function () { startDemand(0); };
  $('previewBtn').onclick = function () { startDemand(state.idx || 0); };

  /* ---------- modes ---------- */
  function enterPlayer() { document.body.classList.add('playing'); scrollTo(0, 0); sizePresenter(); }
  function startLive(iso) {
    mode = 'live'; liveSession = iso; enterPlayer(); document.body.classList.add('live');
    if (!reg) $('lateReg').hidden = false;
    // unlock audio on this user gesture
    try { au.src = BASE + 'audio/' + flat[0].id + '.mp3'; au.play().then(function () { au.pause(); }).catch(function () {}); } catch (e) {}
    playing = true; syncLive(true); tick();
    clearInterval(startLive.t); startLive.t = setInterval(function () { syncLive(false); }, 1000);
  }
  function startDemand(i) { document.body.classList.remove('finished'); mode = 'demand'; enterPlayer(); document.body.classList.add('demand'); go(i, true); tick(); }

  function liveT() { return (Date.now() - new Date(liveSession).getTime()) / 1000; }
  function syncLive(force) {
    if (mode !== 'live') return;
    var t = liveT();
    if (t < 0) { showLobby(-t); return; }
    $('lobby').hidden = true;
    if (t >= total) { finish(); clearInterval(startLive.t); return; }
    var i = locate(t), sc = flat[i], off = t - sc.t0;
    if (i !== idx) { load(i); }
    if (!playing) return;
    if (off < sc.d && M[sc.id]) {
      if (au.paused || force || Math.abs(au.currentTime - off) > 1.6) { try { au.currentTime = off; } catch (e) {} au.play().catch(function () { showTapToListen(); }); }
    } else if (!au.paused && off >= sc.d) { au.pause(); }
  }
  function showLobby(sec) {
    $('lobby').hidden = false; $('lobbyCd').textContent = fmt(sec);
    if (idx !== 0) load(0);
  }
  function showTapToListen() { $('tapSound').hidden = false; }
  $('tapSound').onclick = function () { $('tapSound').hidden = true; playing = true; syncLive(true); };

  /* ---------- scene rendering ---------- */
  var capPlan = [];
  function load(i) {
    idx = Math.max(0, Math.min(flat.length - 1, i)); var sc = flat[idx];
    if (mode === 'demand') { state.idx = idx; save(); }
    $('end').classList.remove('in'); $('slide').style.display = ''; $('cap').style.display = '';
    var h = '<div class="ch">Chapter ' + sc.ci + ' · ' + esc(sc.ct) + '</div><div class="k">' + esc(sc.kicker || '') + '</div>';
    vis = null;
    if (sc.q) {
      h += '<div class="quiz"><h2 class="qp">' + esc(sc.q.p) + '</h2><div class="opts">' + sc.q.o.map(function (o, i) { return '<button data-i="' + i + '">' + esc(o) + '</button>'; }).join('') + '</div><div class="why" id="why"></div></div>';
      $('slide').innerHTML = h;
      var btns = [].slice.call($('slide').querySelectorAll('.opts button'));
      var show = function (pick) {
        btns.forEach(function (b, i) { b.disabled = true; if (i === sc.q.a) b.classList.add('right'); else if (i === pick) b.classList.add('wrong'); });
        $('why').innerHTML = '<b>' + (pick === sc.q.a ? 'Right.' : 'Not quite.') + '</b> ' + esc(sc.q.why) + (mode === 'demand' ? '<div style="margin-top:12px"><button class="btn pri" id="qNext">Continue ▶</button></div>' : '<div class="hint">The session continues in a moment.</div>');
        $('why').classList.add('in'); if ($('qNext')) $('qNext').onclick = function () { go(idx + 1, true); };
      };
      btns.forEach(function (b) { b.onclick = function () { var p = +b.dataset.i; state.answers[sc.id] = p; save(); show(p); }; });
      if (state.answers[sc.id] !== undefined) show(state.answers[sc.id]);
    } else if (sc.poll) {
      h += '<div class="quiz poll"><h2 class="qp">' + esc(sc.poll.p) + '</h2><div class="opts">' + sc.poll.o.map(function (o, i) { return '<button data-i="' + i + '">' + esc(o) + '</button>'; }).join('') + '</div><div class="why" id="why"></div></div>';
      $('slide').innerHTML = h;
      var pb = [].slice.call($('slide').querySelectorAll('.opts button'));
      var done = function (pick) { pb.forEach(function (b, i) { b.disabled = true; if (i === pick) b.classList.add('right'); }); $('why').innerHTML = '<b>Thank you.</b> Your answer is saved with your action plan and reaches the Foundation when you send a question, your plan, or the volunteer form. Answers like yours show us where families are being left in the dark.' + (mode === 'demand' ? '<div style="margin-top:12px"><button class="btn pri" id="qNext">Continue ▶</button></div>' : ''); $('why').classList.add('in'); if ($('qNext')) $('qNext').onclick = function () { go(idx + 1, true); }; };
      pb.forEach(function (b) { b.onclick = function () { var p = +b.dataset.i; state.polls[sc.id] = p; save(); done(p);
        }; });
      if (state.polls[sc.id] !== undefined) done(state.polls[sc.id]);
    } else {
      h += '<h2>' + esc(sc.title) + '</h2><div class="vis" id="vis"></div>';
      if (sc.src) h += '<div class="srcl">Source: ' + esc(sc.src) + '</div>';
      if (sc.link) h += '<div class="go"><a class="btn" href="' + esc(sc.link.href) + '" target="_blank" rel="noopener">' + esc(sc.link.label) + ' ↗</a></div>';
      $('slide').innerHTML = h; vis = CIFVisual($('vis'), sc.v); vis.update(0);
    }
    var inPlan = state.plan[sc.id];
    var tipHtml = sc.tip ? '<button class="x" aria-label="Hide tip">×</button><div class="tk">Navigator Tip</div><b>' + esc(sc.tip.h) + '</b><p>' + esc(sc.tip.t) + '</p><button class="addplan' + (inPlan ? ' on' : '') + '" data-id="' + sc.id + '">' + (inPlan ? '✓ In my action plan' : '+ Add to my action plan') + '</button>' : '';
    $('tip').classList.remove('in'); delete $('tip').dataset.closed; $('tip').innerHTML = tipHtml;
    $('tipm').innerHTML = innerWidth <= 980 && sc.tip ? '<div class="tip" id="tip2">' + tipHtml + '</div>' : '';
    [].forEach.call(document.querySelectorAll('.tip .x'), function (x) { x.onclick = function () { x.parentElement.classList.remove('in'); x.parentElement.dataset.closed = 1; }; });
    [].forEach.call(document.querySelectorAll('.addplan'), function (b) { b.onclick = function () { togglePlan(sc.id); }; });
    var ss = sc.say.split(/(?<=[.?!])\s+/).filter(Boolean), tl = ss.reduce(function (a, s) { return a + s.length; }, 0), acc = 0.25;
    capPlan = ss.map(function (s) { var st = acc; acc += (s.length / tl) * (sc.d - 0.5); return { t: st, s: s }; });
    $('cap').textContent = ''; markChips();
    $('nowLabel').textContent = sc.ct;
    if (M[sc.id]) { au.src = BASE + 'audio/' + sc.id + '.mp3'; au.playbackRate = mode === 'live' ? 1 : speed; } else au.removeAttribute('src');
  }
  function togglePlan(id) {
    if (state.plan[id]) delete state.plan[id]; else state.plan[id] = 1; save();
    [].forEach.call(document.querySelectorAll('.addplan'), function (b) { var on = !!state.plan[b.dataset.id]; b.classList.toggle('on', on); b.textContent = on ? '✓ In my action plan' : '+ Add to my action plan'; });
    $('planCount').textContent = Object.keys(state.plan).length;
  }

  /* ---------- on-demand controls ---------- */
  var fbStart = 0, fbElapsed = 0, fbT = null;
  function go(i, auto) {
    stopFb(); if (i >= flat.length) { finish(); return; }
    fbElapsed = 0; load(i);
    var sc = flat[idx];
    if (M[sc.id]) { if (auto) au.play().then(function () { playing = true; updBtn(); }).catch(function () { playing = false; updBtn(); }); }
    else if (auto) { playing = true; startFb(); }
    updBtn();
  }
  function startFb() { stopFb(); fbStart = performance.now() - fbElapsed; fbT = setTimeout(ended, (flat[idx].d * 1000 - fbElapsed) / speed); }
  function stopFb() { if (fbT) { clearTimeout(fbT); fbT = null; fbElapsed = performance.now() - fbStart; } }
  function cur() {
    if (mode === 'live') { var t = liveT(); return Math.max(0, t - flat[idx].t0); }
    var sc = flat[idx]; if (M[sc.id]) return au.currentTime; return playing ? (performance.now() - fbStart) * speed / 1000 : fbElapsed / 1000;
  }
  au.onended = function () { if (mode === 'demand') ended(); };
  function ended() {
    var sc = flat[idx]; state.seen[sc.id] = 1; fbElapsed = 0; save();
    if ((sc.q && state.answers[sc.id] === undefined) || (sc.poll && state.polls[sc.id] === undefined)) { playing = false; updBtn(); return; }
    if (sc.offer) { finish(); return; }
    setTimeout(function () { if (flat[idx] === sc && mode === 'demand') go(idx + 1, true); }, 1100);
  }
  function updBtn() { $('playBtn').textContent = playing ? '❚❚' : '▶'; }
  $('playBtn').onclick = function () {
    if (mode === 'live') { if (playing) { playing = false; au.pause(); $('behind').hidden = false; } else { playing = true; $('behind').hidden = true; syncLive(true); } updBtn(); return; }
    var sc = flat[idx];
    if (playing) { playing = false; au.pause(); stopFb(); } else { playing = true; if (M[sc.id]) au.play().catch(function () {}); else startFb(); }
    updBtn();
  };
  $('behindBtn').onclick = function () { playing = true; $('behind').hidden = true; updBtn(); syncLive(true); };
  $('nextBtn').onclick = function () { if (mode === 'demand') go(idx + 1, true); };
  $('prevBtn').onclick = function () { if (mode === 'demand') go(idx - 1, true); };
  $('backBtn').onclick = function () { if (mode !== 'demand') return; var sc = flat[idx]; if (M[sc.id]) { if (au.currentTime < 3 && idx > 0) go(idx - 1, true); else au.currentTime = Math.max(0, au.currentTime - 10); } else go(idx, true); };
  $('spdBtn').onclick = function () { if (mode !== 'demand') return; speed = speed === 1 ? 1.15 : speed === 1.15 ? 1.3 : speed === 1.3 ? 0.9 : 1; au.playbackRate = speed; $('spdBtn').textContent = speed + '×'; };
  $('ccBtn').onclick = function () { cc = !cc; $('cap').classList.toggle('off', !cc); $('ccBtn').style.opacity = cc ? 1 : .5; };
  $('prog').onclick = function (e) { if (mode !== 'demand') return; var r = $('prog').getBoundingClientRect(); go(locate((e.clientX - r.left) / r.width * total), true); };
  document.addEventListener('keydown', function (e) { if (mode !== 'demand' || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return; if (e.code === 'Space') { e.preventDefault(); $('playBtn').click(); } if (e.code === 'ArrowRight') go(idx + 1, true); if (e.code === 'ArrowLeft') $('backBtn').click(); });

  function buildChips() {
    $('chips').innerHTML = S.chapters.map(function (c, ci) { return '<button data-ci="' + ci + '">' + ci + '. ' + esc(c.title) + '</button>'; }).join('');
    [].forEach.call($('chips').querySelectorAll('button'), function (b) { b.onclick = function () { if (mode === 'demand') go(flat.findIndex(function (x) { return x.ci === +b.dataset.ci; }), true); }; });
    var marks = S.chapters.slice(1).map(function (c) { return c.scenes[0].t0; });
    $('prog').insertAdjacentHTML('beforeend', marks.map(function (m) { return '<b style="left:' + (m / total * 100).toFixed(2) + '%"></b>'; }).join(''));
  }
  function markChips() { var ci = flat[idx] ? flat[idx].ci : -1; [].forEach.call($('chips').querySelectorAll('button'), function (b) { b.classList.toggle('on', +b.dataset.ci === ci); }); }

  /* ---------- frame loop ---------- */
  function tick() {
    cancelAnimationFrame(raf);
    var loop = function () {
      if (idx < 0) { raf = requestAnimationFrame(loop); return; }
      var sc = flat[idx], t = cur(), p = Math.min(1, t / sc.d);
      if (vis) vis.update(p);
      if (sc.tip && t > sc.d * 0.4) { [].forEach.call(document.querySelectorAll('.tip'), function (el) { if (!el.dataset.closed) el.classList.add('in'); }); if (!state.tips[sc.id]) { state.tips[sc.id] = 1; save(); } }
      var c = ''; if (t < sc.d) for (var k = 0; k < capPlan.length; k++) if (t >= capPlan[k].t) c = capPlan[k].s; $('cap').textContent = c;
      var m = M[sc.id] && M[sc.id].m, o = 0, speaking = playing && t < sc.d && !au.paused;
      if (m && speaking) o = +(m[Math.floor(au.currentTime * 25)] || 0) / 9;
      pres.setLevel(Math.pow(o, 0.85), speaking);
      if (EP) {
        var fem = (sc.voice || S.voice) === 'af_heart', sd = document.querySelector('.side');
        sd.classList.add('vc'); sd.classList.toggle('vm', !fem);
        var vl = fem ? 'Teaching voice' : 'Second voice'; if ($('vlab').textContent !== vl) $('vlab').textContent = vl;
        var bars = $('vbars').children, lv = speaking ? Math.pow(o, 0.8) : 0;
        for (var bi = 0; bi < bars.length; bi++) { var w = 0.35 + 0.65 * Math.abs(Math.sin(bi * 1.7 + performance.now() / 160)); bars[bi].style.height = (8 + 80 * lv * w) + 'px'; }
      }
      var pos = mode === 'live' ? Math.max(0, liveT()) : sc.t0 + Math.min(t, sc.d);
      $('progI').style.width = Math.min(100, pos / total * 100) + '%';
      $('time').textContent = fmt(pos) + ' / ' + fmt(total);
      raf = requestAnimationFrame(loop);
    };
    loop();
  }

  /* ---------- presenter sizing ---------- */
  function sizePresenter() { var c = $('pv'), P = c.parentElement, h = P.clientHeight * (innerWidth <= 980 ? 1.5 : 1.12); h = Math.max(h, P.clientWidth * 658 / 500 * 1.02); c.style.height = h + 'px'; c.style.width = (h * 500 / 658) + 'px'; c.style.marginLeft = (-(h * 500 / 658) / 2) + 'px'; }
  addEventListener('resize', sizePresenter);

  /* ---------- questions ---------- */
  $('askBtn').onclick = function () { $('askPanel').classList.toggle('in'); if ($('askPanel').classList.contains('in')) $('qText').focus(); };
  $('askClose').onclick = function () { $('askPanel').classList.remove('in'); };
  $('askForm').onsubmit = function (e) {
    e.preventDefault();
    var q = $('qText').value.trim(), name = $('qName').value.trim(), email = $('qEmail').value.trim();
    if (q.length < 6) { $('askOut').innerHTML = '<p class="warn">Type your question first.</p>'; return; }
    var hits = (window.CW_KB ? window.CW_KB.answer(q) : []);
    var instant = hits.map(function (h) { return h.a; }).join('\n\n');
    var html = hits.length ? hits.map(function (h) { return '<div class="ans"><div class="tk">Instant answer</div><p>' + esc(h.a) + '</p>' + (h.ref ? '<div class="ref">From the webinar: ' + esc(h.ref) + '</div>' : '') + '</div>'; }).join('') :
      '<div class="ans"><div class="tk">Sent to Jeff</div><p>I don\'t have a ready answer for that one, so it has gone straight to Jeff to answer personally.</p></div>';
    html += '<p class="sent">' + (/^\S+@\S+\.\S+$/.test(email) ? 'Your question was sent to Jeff A. Parke, who reads every one. He\'ll reply personally to ' + esc(email) + '.' : 'Your question was sent to the Foundation. Add your email next time if you\'d like a personal reply.') + '</p><p class="fine">This is general information, not medical or legal advice. For decisions about your care, talk with your care team.</p>';
    $('askOut').innerHTML = html;
    var sc = flat[idx] || {};
    send({ action: 'question', name: name || 'Webinar viewer', email: email, question: q, instant: instant, scene: sc.title || '', session: liveSession || '', subject: 'Webinar question from ' + (name || 'a viewer') }).catch(function () {});
    if (name && email && !reg) { reg = { name: name, email: email }; store.set('reg', reg); }
    $('qText').value = '';
  };

  /* ---------- plan & finish ---------- */
  function planText() {
    if (S && S.actionPlan) return S.actionPlan + (S.planUrl ? '\n\nPrintable version: ' + CFG.base + S.planUrl : '') + (S.sourcesUrl ? '\nSources: ' + CFG.base + S.sourcesUrl : '');
    var items = flat.filter(function (sc) { return sc.tip && state.plan[sc.id]; });
    if (!items.length) items = flat.filter(function (sc) { return sc.tip && state.tips[sc.id]; }).slice(0, 8);
    return items.map(function (sc, i) { return (i + 1) + '. ' + sc.tip.h + ': ' + sc.tip.t; }).join('\n\n');
  }
  $('notesBtn').onclick = function () { var d = $('drawer'); if (d.classList.contains('in')) { d.classList.remove('in'); return; } renderPlan(d); d.classList.add('in'); d.scrollIntoView({ behavior: 'smooth' }); };
  function renderPlan(el) {
    if (S.actionPlan) {
      el.innerHTML = '<h3>Tonight\'s action plan</h3><p class="mut">This is the plan that goes to your inbox at the end of the session.</p><pre class="aplan">' + esc(S.actionPlan) + '</pre>' +
        '<div class="planact"><button class="btn pri" id="mailPlan">Email me my plan</button>' + (S.planUrl ? '<a class="btn" href="' + esc(S.planUrl) + '" target="_blank" rel="noopener">Open printable plan</a>' : '') + (S.sourcesUrl ? '<a class="btn" href="' + esc(S.sourcesUrl) + '" target="_blank" rel="noopener">Sources</a>' : '') + '</div><div id="planMsg" class="mut"></div>';
      $('mailPlan').onclick = mailPlan; return;
    }
    var items = flat.filter(function (sc) { return sc.tip && (state.plan[sc.id] || state.tips[sc.id]); });
    el.innerHTML = '<h3>My action plan</h3><p class="mut">Tips you added are checked. Tap any tip to add or remove it.</p>' +
      (items.length ? items.map(function (sc) { return '<label class="nt"><input type="checkbox" data-id="' + sc.id + '"' + (state.plan[sc.id] ? ' checked' : '') + '> <span><b>' + esc(sc.tip.h) + '</b><br>' + esc(sc.tip.t) + '</span></label>'; }).join('') : '<div class="nt">Tips appear here as you watch.</div>') +
      '<div class="planact"><button class="btn pri" id="mailPlan">Email me my plan</button><button class="btn" id="copyPlan">Copy</button><button class="btn" onclick="window.print()">Print</button></div><div id="planMsg" class="mut"></div>';
    [].forEach.call(el.querySelectorAll('input[type=checkbox]'), function (c) { c.onchange = function () { togglePlan(c.dataset.id); }; });
    $('mailPlan').onclick = mailPlan; $('copyPlan').onclick = function () { navigator.clipboard && navigator.clipboard.writeText(planText()).then(function () { $('planMsg').textContent = 'Copied.'; }); };
  }
  function mailPlan() {
    if (!planText()) { var m0 = $('planMsg') || $('endPlanMsg'); if (m0) m0.textContent = 'Your plan is empty. Tap "Add to my action plan" on any Navigator Tip first.'; return; }
    var email = reg && reg.email; if (!email) { email = prompt('Your email address:'); if (!email) return; reg = { name: 'Friend', email: email }; store.set('reg', reg); }
    var msg = $('planMsg') || $('endPlanMsg');
    send({ action: 'plan', name: reg.name, email: email, detail: planText(), subject: 'Action plan for ' + reg.name }).then(function () { if (msg) msg.textContent = 'Sent. Check your inbox.'; }).catch(function () { if (msg) msg.textContent = 'Could not send right now. Use Copy instead.'; });
  }
  function finish() {
    playing = false; au.pause(); stopFb(); pres.setLevel(0, false); document.body.classList.remove('live'); document.body.classList.add('finished');
    var qs = flat.filter(function (sc) { return sc.q; }), right = qs.filter(function (sc) { return state.answers[sc.id] === sc.q.a; }).length;
    $('slide').style.display = 'none'; $('cap').style.display = 'none'; [].forEach.call(document.querySelectorAll('.tip'), function (t) { t.classList.remove('in'); });
    var nxt = nextSession(Date.now()), o = S.offer;
    $('end').innerHTML = '<div class="k">Thank you for being here</div><h2>Now you know what most families never hear.</h2>' +
      (S.actionPlan ? '<p class="mut big">Your action plan for tonight is ready. If you signed in, it is on its way to your inbox now.</p>' : '<p class="mut big">You answered ' + right + ' of ' + qs.length + ' checkpoints correctly and built an action plan with ' + Object.keys(state.plan).length + ' steps.</p>') +
      '<div class="cta"><button class="btn pri" id="endPlan">Email me my action plan</button>' + (S.planUrl ? '<a class="btn" href="' + esc(S.planUrl) + '" target="_blank" rel="noopener">Open the action plan</a>' : '') + (S.sourcesUrl ? '<a class="btn" href="' + esc(S.sourcesUrl) + '" target="_blank" rel="noopener">Sources</a>' : '') + '<button class="btn" id="endAsk">Ask Jeff a question</button><button class="btn" id="shareBtn">Share the webinar</button></div><div id="endPlanMsg" class="mut"></div>' +
      '<div class="kit"><div class="k">Keep going</div><h3>Your toolkit</h3><p class="mut" style="margin:0">Everything from tonight, in tools you can use tomorrow.</p><div class="kitg">' +
      '<a class="kitc" href="kidney-transplant-centers.html" target="_blank" rel="noopener"><span class="k">Free</span><b>Programs by state</b><p>Every kidney program in your state, with phone numbers, so you can compare evaluation times and list in more than one place.</p><span class="go">Open the directory →</span></a>' +
      '<a class="kitc" href="living-donor-guide.html" target="_blank" rel="noopener"><span class="k">Free</span><b>Living donor guide</b><p>What a donor goes through, what is covered, and how to share your need without asking anyone directly.</p><span class="go">Get the guide →</span></a>' +
      '<a class="kitc" href="opo-directory.html" target="_blank" rel="noopener"><span class="k">Free</span><b>Your procurement organization</b><p>Find the OPO that serves your area, its performance tier, and who to contact.</p><span class="go">Find your OPO →</span></a>' +
      (o && o.enabled ? '<a class="kitc" href="' + esc(o.href) + '" target="_blank" rel="noopener"><span class="k">' + esc(o.kicker || 'The tool behind tonight\'s method') + '</span><b>The Kidney Clock</b><p>' + esc(o.text || 'Does Maria\'s backward-plan math from your own labs every time new results arrive, and adds your risk score, ready-to-send letters and a waiting-time file.') + '</p><span class="go">See how it works →</span></a>' : '') +
      '</div></div>' +
      '<form class="volf" id="volForm"><h3>Stand with us</h3><p class="mut">The Foundation runs on people who refuse to look away. Tell us how you\'d like to help, and Jeff will reach out personally.</p>' +
      '<div class="row"><input id="vName" placeholder="Your name" value="' + esc(reg ? reg.name : '') + '" required><input id="vEmail" type="email" placeholder="Email" value="' + esc(reg ? reg.email : '') + '" required></div>' +
      '<div class="chk">' + ['Share my story', 'Host a viewing in my community', 'Help with research or writing', 'Support patients and care partners', 'Policy and outreach'].map(function (x) { return '<label><input type="checkbox" value="' + x + '"> ' + x + '</label>'; }).join('') + '</div>' +
      '<button class="btn pri">I want to help</button> <span id="volMsg" class="mut"></span></form>' +
      (nxt ? '<p class="mut">Know someone who should see this? ' + (CFG.encoreEvery ? 'A new session starts every ' + CFG.encoreEvery + ' minutes; the' : 'We go live ' + (CFG.scheduleText || '') + '. The') + ' next is ' + esc(when(nxt, { hour: 'numeric', minute: '2-digit', timeZoneName: 'short' })) + '.</p>' : '') +
      '';
    $('end').classList.add('in');
    if (S.actionPlan && reg && reg.email && !store.get('mailed_' + (EP || 'main'), false)) { store.set('mailed_' + (EP || 'main'), true); mailPlan(); }
    $('endPlan').onclick = mailPlan; $('endAsk').onclick = function () { $('askPanel').classList.add('in'); };
    $('shareBtn').onclick = function () { var url = CFG.url, t = 'The Cold Window, a free webinar from the Cold Ischemia Foundation'; if (navigator.share) navigator.share({ title: t, url: url }).catch(function () {}); else if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { $('shareBtn').textContent = 'Link copied'; }); };
    $('volForm').onsubmit = function (e) { e.preventDefault(); var picks = [].map.call($('volForm').querySelectorAll('input[type=checkbox]:checked'), function (c) { return c.value; });
      send({ action: 'volunteer', name: $('vName').value.trim(), email: $('vEmail').value.trim(), detail: 'Interested in: ' + (picks.join(', ') || 'anything'), subject: 'Webinar volunteer: ' + $('vName').value.trim() }).then(function () { $('volMsg').textContent = 'Thank you. Jeff will be in touch.'; }).catch(function () { $('volMsg').textContent = 'Thank you. Please also use the volunteer page.'; }); };
    $('progI').style.width = '100%';
  }
  $('lateRegForm').onsubmit = function (e) { e.preventDefault(); var n = $('lrName').value.trim(), m = $('lrEmail').value.trim(); if (!n || !/^\S+@\S+\.\S+$/.test(m)) return; reg = { name: n, email: m, session: liveSession }; store.set('reg', reg);
    send({ action: 'register', name: n, email: m, session: liveSession, role: 'joined during the live session' }).catch(function () {}); $('lateReg').hidden = true; ['qName', 'qEmail'].forEach(function (id, i) { $(id).value = i ? m : n; }); };
  $('lateSkip').onclick = function () { $('lateReg').hidden = true; };
  window.__cw = { go: function (i) { if (mode !== 'demand') startDemand(i); else go(i, false); }, n: function () { return flat.length; }, total: function () { return total; } };
})();
