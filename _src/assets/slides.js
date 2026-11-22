/* Слайды: стрелки, свайп, номер в адресе (#3), режим «смотреть как видео» — автопереход с подписями
   и, если в браузере есть голос для языка, озвучка (Web Speech). */
(function () {
  var slides, n = 0, cur = 0, playing = false, timer = null, t0 = 0, dur = 0, raf = 0, voice = false;
  var $ = function (s) { return document.querySelector(s); };
  function lang() { return window.erpgLang ? window.erpgLang() : 'ru'; }
  function cap(i) { var s = slides[i]; return (s && s.getAttribute('data-cap-' + lang())) || ''; }
  function words(t) { return (t.match(/\S+/g) || []).length; }
  function durOf(i) { return Math.max(6500, Math.min(30000, 2200 + words(cap(i)) * 430)); }
  // субтитры: по одному предложению, время — пропорционально числу слов
  function sents(i) { return (cap(i).match(/[^.!?…]+[.!?…]*[»"]?\s*/g) || [cap(i)]).map(function (x) { return x.trim(); }).filter(Boolean); }
  var plan = [], shown = -1;
  function makePlan(i) {
    var ss = sents(i), tot = 0, acc = 0; ss.forEach(function (x) { tot += words(x) || 1; });
    plan = ss.map(function (x) { acc += (words(x) || 1); return { t: x, end: acc / tot }; }); shown = -1;
  }
  function showSent(k) { if (k === shown || !plan[k]) return; shown = k; $('.cap').textContent = plan[k].t; }

  function pickVoice() {
    if (!('speechSynthesis' in window)) return null;
    var want = lang() === 'ru' ? 'ru' : 'uz';
    var vs = speechSynthesis.getVoices();
    return vs.filter(function (v) { return (v.lang || '').toLowerCase().indexOf(want) === 0; })[0] || null;
  }
  function paintVoice() {
    var b = $('.voice'); if (!b) return;
    var has = !!pickVoice();
    b.style.display = has ? '' : 'none';
    b.classList.toggle('on', voice && has);
  }
  function speak(i) {
    if (!voice || !('speechSynthesis' in window)) return false;
    var v = pickVoice(); if (!v) return false;
    speechSynthesis.cancel();
    plan.forEach(function (x, k) {
      var u = new SpeechSynthesisUtterance(x.t); u.voice = v; u.lang = v.lang; u.rate = 1.02;
      u.onstart = function () { if (cur === i) showSent(k); };
      if (k === plan.length - 1) u.onend = function () { if (playing && cur === i) next(true); };
      speechSynthesis.speak(u);
    });
    return true;
  }

  function paint() {
    slides.forEach(function (s, i) { s.classList.toggle('on', i === cur); s.classList.toggle('prev', i < cur); s.setAttribute('aria-hidden', i === cur ? 'false' : 'true'); });
    document.querySelectorAll('.prog button').forEach(function (b, i) { b.classList.toggle('done', i < cur); var f = b.querySelector('i'); if (f && i >= cur) f.style.width = i < cur ? '100%' : '0'; });
    $('.cnt').textContent = (cur + 1) + ' / ' + n;
    if (!playing) $('.cap').textContent = '';
    if (history.replaceState) history.replaceState(null, '', '#' + (cur + 1));
  }
  function tick() {
    if (!playing) return;
    var p = Math.min(1, (performance.now() - t0) / dur);
    var f = document.querySelectorAll('.prog button i')[cur]; if (f) f.style.width = (p * 100) + '%';
    if (!(voice && pickVoice())) { var k = 0; while (k < plan.length - 1 && p > plan[k].end) k++; showSent(k); }
    if (p >= 1 && !(voice && 'speechSynthesis' in window && speechSynthesis.speaking)) { next(true); return; }
    raf = requestAnimationFrame(tick);
  }
  function startTimer() {
    cancelAnimationFrame(raf); clearTimeout(timer);
    if (!playing) return;
    dur = durOf(cur); t0 = performance.now();
    makePlan(cur); showSent(0);
    speak(cur);
    raf = requestAnimationFrame(tick);
  }
  function go(i) { cur = Math.max(0, Math.min(n - 1, i)); paint(); startTimer(); }
  function next(auto) { if (cur >= n - 1) { if (auto) setPlay(false); return; } go(cur + 1); }
  function prev() { go(cur - 1); }
  function setPlay(on) {
    playing = on;
    var b = $('.play');
    b.innerHTML = on ? '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>'
      : '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>';
    b.setAttribute('aria-label', on ? (lang() === 'ru' ? 'Пауза' : 'Pauza') : (lang() === 'ru' ? 'Смотреть как видео' : "Video kabi ko'rish"));
    if (!on) { cancelAnimationFrame(raf); if ('speechSynthesis' in window) speechSynthesis.cancel(); }
    if (on && cur >= n - 1) cur = 0;
    paint(); startTimer();
  }

  document.addEventListener('DOMContentLoaded', function () {
    slides = [].slice.call(document.querySelectorAll('.slide')); n = slides.length;
    var prog = $('.prog');
    slides.forEach(function (s, i) { var b = document.createElement('button'); b.innerHTML = '<i></i>'; b.setAttribute('aria-label', String(i + 1)); b.onclick = function () { go(i); }; prog.appendChild(b); });
    var h = parseInt((location.hash || '').slice(1), 10); cur = h >= 1 && h <= n ? h - 1 : 0;
    $('.play').onclick = function () { setPlay(!playing); };
    $('.nx').onclick = function () { next(false); };
    $('.pv').onclick = prev;
    var vb = $('.voice');
    if (vb) vb.onclick = function () { voice = !voice; paintVoice(); if (!voice && 'speechSynthesis' in window) speechSynthesis.cancel(); else if (playing) startTimer(); };
    if ('speechSynthesis' in window) speechSynthesis.onvoiceschanged = paintVoice;
    document.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'PageDown') { next(false); e.preventDefault(); }
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { prev(); e.preventDefault(); }
      else if (e.key === ' ') { setPlay(!playing); e.preventDefault(); }
    });
    var sx = null, sy = null;
    $('.stage').addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    $('.stage').addEventListener('touchend', function (e) {
      if (sx === null) return; var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.4) { if (dx < 0) next(false); else prev(); }
    }, { passive: true });
    document.addEventListener('erpg-lang', function () { paintVoice(); setPlay(playing); });
    paintVoice(); setPlay(new URLSearchParams(location.search).get('play') === '1');
  });
})();
