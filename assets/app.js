/* Язык (RU/UZ), тема и оглавление. Выбор хранится в браузере; без хранилища всё работает по умолчанию. */
(function () {
  var root = document.documentElement;
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* приватный режим */ } }

  var q = new URLSearchParams(location.search).get('lang');
  var lang = q === 'ru' || q === 'uz' ? q : get('erpg-lang') || ((navigator.language || '').toLowerCase().indexOf('ru') === 0 ? 'ru' : 'uz');
  function setLang(l) {
    lang = l; root.lang = l; set('erpg-lang', l);
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-set-lang') === l); });
    var t = root.getAttribute('data-title-' + l); if (t) document.title = t;
    document.dispatchEvent(new CustomEvent('erpg-lang', { detail: l }));
  }
  window.erpgLang = function () { return lang; };
  root.lang = lang;   // сразу, до отрисовки — без мигания второго языка

  var theme = get('erpg-theme');
  if (theme === 'light' || theme === 'dark') root.setAttribute('data-theme', theme);
  function isDark() { var t = root.getAttribute('data-theme'); return t ? t === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches; }
  function paintThemeBtn() {
    document.querySelectorAll('[data-theme-btn]').forEach(function (b) {
      b.innerHTML = isDark()
        ? '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
        : '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
      b.setAttribute('aria-label', isDark() ? (lang === 'ru' ? 'Светлая тема' : "Yorug' mavzu") : (lang === 'ru' ? 'Тёмная тема' : "Qorong'i mavzu"));
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    setLang(lang);
    paintThemeBtn();
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.addEventListener('click', function () { setLang(b.getAttribute('data-set-lang')); paintThemeBtn(); }); });
    document.querySelectorAll('[data-theme-btn]').forEach(function (b) {
      b.addEventListener('click', function () { var d = !isDark(); root.setAttribute('data-theme', d ? 'dark' : 'light'); set('erpg-theme', d ? 'dark' : 'light'); paintThemeBtn(); });
    });

    // оглавление: подсветка текущего раздела и выбор на телефоне
    var links = [].slice.call(document.querySelectorAll('.toc a[href^="#"]'));
    var sel = document.querySelector('.mob-toc select');
    if (sel) sel.addEventListener('change', function () { var el = document.getElementById(sel.value); if (el) el.scrollIntoView({ behavior: 'smooth' }); });
    if (links.length && 'IntersectionObserver' in window) {
      var map = {};
      links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (!e.isIntersecting) return;
          links.forEach(function (a) { a.classList.remove('on'); });
          var a = map[e.target.id]; if (a) { a.classList.add('on'); if (a.scrollIntoView && a.offsetParent) a.scrollIntoView({ block: 'nearest' }); }
          if (sel && sel.querySelector('option[value="' + e.target.id + '"]')) sel.value = e.target.id;
        });
      }, { rootMargin: '-80px 0px -70% 0px' });
      Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
    }
  });
})();
