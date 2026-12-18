// Small helpers. The site works without JavaScript; this only adds extras.

// 1. Sermon player. On page load, ask YouTube which video is newest and show its
//    thumbnail and title right away. YouTube's own player is swapped in just before
//    the player scrolls into view, so one tap on Play starts the sermon in every
//    browser (Safari will not start sound in a player that appears after a tap).
document.querySelectorAll('.video-play').forEach(function (btn) {
  var playlist = btn.dataset.playlist;
  var videoId = null, lookedUp = false, near = false, done = false;
  var oembed = 'https://www.youtube.com/oembed?format=json&url=';

  function embed(autoplay) {
    if (done) return;
    done = true;
    var f = document.createElement('iframe');
    var opts = 'rel=0&playsinline=1' + (autoplay ? '&autoplay=1' : '');
    f.src = videoId
      ? 'https://www.youtube-nocookie.com/embed/' + videoId + '?' + opts
      : 'https://www.youtube-nocookie.com/embed/videoseries?list=' + playlist + '&' + opts;
    f.title = btn.getAttribute('aria-label') || 'Latest sermon';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    btn.replaceWith(f);
  }
  function maybeEmbed() { if (near && lookedUp) embed(false); }

  function showThumb() {
    // Try the sharpest thumbnail first; YouTube sends a tiny gray image when a size doesn't exist.
    var img = btn.querySelector('.video-thumb');
    var sizes = ['maxresdefault', 'sddefault', 'hqdefault'];
    function next() { var n = sizes.shift(); if (n) img.src = 'https://i.ytimg.com/vi/' + videoId + '/' + n + '.jpg'; }
    img.onerror = next;
    img.onload = function () {
      if (img.naturalWidth <= 120) return next();
      img.hidden = false; btn.classList.add('has-thumb');
    };
    next();
  }

  // A chosen sermon (data-video): no need to ask YouTube which video is newest.
  if (btn.dataset.video) {
    videoId = btn.dataset.video; lookedUp = true; showThumb();
  } else
  fetch(oembed + encodeURIComponent('https://www.youtube.com/playlist?list=' + playlist), { credentials: 'omit' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (d) {
      var m = d && d.thumbnail_url && d.thumbnail_url.match(/\/vi\/([\w-]{11})\//);
      if (!m) return;
      videoId = m[1];
      showThumb();
      return fetch(oembed + encodeURIComponent('https://www.youtube.com/watch?v=' + videoId), { credentials: 'omit' })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (v) {
          if (!v || !v.title) return;
          btn.setAttribute('aria-label', 'Play the latest sermon: ' + v.title);
          var t = btn.parentNode.nextElementSibling;
          if (t && t.classList.contains('video-title')) { t.textContent = v.title; t.hidden = false; }
        });
    })
    .catch(function () { /* keep the plain Play button */ })
    .then(function () { lookedUp = true; maybeEmbed(); });

  // Load YouTube's player when the visitor scrolls near it.
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (e) { return e.isIntersecting; })) { near = true; io.disconnect(); maybeEmbed(); }
    }, { rootMargin: '600px 0px' });
    io.observe(btn);
  } else { near = true; }

  // A tap before YouTube's player has arrived loads it and starts playing.
  btn.addEventListener('click', function () { embed(true); });
});

// 2. Dates: between site rebuilds, hide events whose date has passed, and the
//    announcement banner once its "until" date has passed.
(function () {
  var today = new Date(); today.setHours(0, 0, 0, 0);
  function past(iso) { return new Date(iso + 'T23:59:59') < today; }
  document.querySelectorAll('[data-upcoming] [data-date]').forEach(function (ev) {
    if (past(ev.dataset.date)) ev.remove();
  });
  var banner = document.querySelector('.banner[data-until]');
  if (banner && past(banner.dataset.until)) banner.remove();
})();

// 3. Gentle motion, skipped for visitors who ask their device to reduce motion.
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('in-view'); });
    return;
  }
  // Fade sections up as they scroll into view.
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in-view'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  reveals.forEach(function (el) { io.observe(el); });

  // Parallax: background photos drift slightly slower than the page.
  var imgs = Array.prototype.slice.call(document.querySelectorAll('[data-parallax]'));
  if (!imgs.length) return;
  var ticking = false;
  function update() {
    var vh = window.innerHeight;
    imgs.forEach(function (img) {
      var r = img.parentNode.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var progress = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2); // -1 … 1
      img.style.transform = 'translate3d(0,' + (-progress * 5).toFixed(2) + '%,0)';
    });
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  window.addEventListener('resize', update);
  update();
})();

// 4. Pop-ups: short notes such as the Five Solas (button[data-pop]).
//    Scripture references are handled by Blue Letter Bible's ScriptTagger.
//    Hover with a mouse, or tap / press Enter. Esc or a tap elsewhere closes.
(function () {
  var triggers = document.querySelectorAll('button[data-pop]');
  if (!triggers.length) return;
  var pop = document.createElement('div');
  pop.className = 'pop';
  pop.id = 'pop';
  pop.setAttribute('role', 'dialog');
  pop.hidden = true;
  document.body.appendChild(pop);
  var current = null, pinned = false, showTimer, hideTimer;

  function place(btn) {
    var r = btn.getBoundingClientRect(), w = Math.min(380, document.documentElement.clientWidth - 24);
    pop.style.width = w + 'px';
    var left = Math.max(12, Math.min(r.left + r.width / 2 - w / 2, document.documentElement.clientWidth - w - 12));
    pop.style.left = (left + window.scrollX) + 'px';
    var h = pop.offsetHeight, below = window.innerHeight - r.bottom;
    var top = (below < h + 16 && r.top > h + 16) ? r.top - h - 10 : r.bottom + 10;
    pop.style.top = (top + window.scrollY) + 'px';
  }

  function show(btn) {
    clearTimeout(hideTimer);
    if (current && current !== btn) current.setAttribute('aria-expanded', 'false');
    current = btn;
    btn.setAttribute('aria-expanded', 'true');
    btn.setAttribute('aria-controls', 'pop');
    pop.setAttribute('aria-label', btn.textContent);
    var src = document.getElementById(btn.getAttribute('data-pop'));
    pop.innerHTML = src ? src.innerHTML : '';
    pop.hidden = false; place(btn);
  }
  function hide() {
    if (current) current.setAttribute('aria-expanded', 'false');
    current = null; pinned = false; pop.hidden = true;
  }
  function hideSoon() { clearTimeout(showTimer); if (!pinned) hideTimer = setTimeout(hide, 250); }

  Array.prototype.forEach.call(triggers, function (btn) {
    btn.setAttribute('aria-expanded', 'false');
    btn.addEventListener('pointerenter', function (e) {
      if (e.pointerType !== 'mouse' || pinned) return;
      clearTimeout(hideTimer); clearTimeout(showTimer);
      showTimer = setTimeout(function () { show(btn); }, 120);
    });
    btn.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') hideSoon(); });
    btn.addEventListener('click', function (e) {
      e.stopPropagation(); clearTimeout(showTimer);
      if (current === btn && pinned) { hide(); return; }
      show(btn); pinned = true;
    });
  });
  pop.addEventListener('pointerenter', function () { clearTimeout(hideTimer); });
  pop.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') hideSoon(); });
  pop.addEventListener('click', function (e) { e.stopPropagation(); });
  document.addEventListener('click', function () { if (current) hide(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && current) { var b = current; hide(); b.focus(); }
  });
  window.addEventListener('resize', function () { if (current) place(current); });
})();

// 5. Catechism question menu: highlight the question being read, and open/close
//    the menu as a panel on phones.
(function () {
  var nav = document.getElementById('qnav');
  if (!nav) return;
  var openBtn = document.querySelector('.qnav-open');
  var closeBtn = nav.querySelector('.qnav-close');
  var links = {};
  nav.querySelectorAll('a[href^="#q"]').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  var current = null;

  function setCurrent(id) {
    if (current === id || !links[id]) return;
    if (current && links[current]) links[current].removeAttribute('aria-current');
    current = id;
    var a = links[id];
    a.setAttribute('aria-current', 'true');
    // keep the highlighted number visible inside the menu
    var top = a.offsetTop - nav.offsetTop, h = nav.clientHeight;
    if (top < nav.scrollTop + 40 || top > nav.scrollTop + h - 60) nav.scrollTop = top - h / 2;
  }

  // The question whose top has most recently passed the upper part of the screen is "current".
  var items = Array.prototype.slice.call(document.querySelectorAll('.qa'));
  var ticking = false;
  function update() {
    ticking = false;
    var line = window.innerHeight * 0.3, id = items.length ? items[0].id : null;
    for (var i = 0; i < items.length; i++) {
      if (items[i].getBoundingClientRect().top <= line) id = items[i].id; else break;
    }
    if (id) setCurrent(id);
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  update();

  function open() { nav.classList.add('open'); openBtn.setAttribute('aria-expanded', 'true'); (links[current] || closeBtn).focus({ preventScroll: true }); }
  function close() { nav.classList.remove('open'); openBtn.setAttribute('aria-expanded', 'false'); }
  if (openBtn) openBtn.addEventListener('click', function () { nav.classList.contains('open') ? close() : open(); });
  if (closeBtn) closeBtn.addEventListener('click', function () { close(); openBtn.focus(); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { close(); openBtn.focus(); } });
  document.addEventListener('click', function (e) {
    if (nav.classList.contains('open') && !nav.contains(e.target) && e.target !== openBtn) close();
  });
})();

// 6. Phone menu: the Menu button opens and closes the list of pages.
(function () {
  var header = document.querySelector('.site-header');
  var btn = header && header.querySelector('.menu-btn');
  var nav = header && header.querySelector('nav');
  if (!btn || !nav) return;
  var label = btn.querySelector('.menu-label');

  function setOpen(open, returnFocus) {
    header.classList.toggle('open', open);
    document.documentElement.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (label) label.textContent = open ? 'Close' : 'Menu';
    if (open) { var first = nav.querySelector('a'); if (first) first.focus({ preventScroll: true }); }
    else if (returnFocus) btn.focus();
  }
  btn.addEventListener('click', function () { setOpen(!header.classList.contains('open'), false); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false, false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && header.classList.contains('open')) setOpen(false, true);
  });
  document.addEventListener('click', function (e) {
    if (header.classList.contains('open') && !header.contains(e.target)) setOpen(false, false);
  });
  // Close if the screen becomes wide enough for the full menu.
  var wide = window.matchMedia('(min-width: 800px)');
  (wide.addEventListener ? wide.addEventListener.bind(wide, 'change') : wide.addListener.bind(wide))(function (m) { if (m.matches) setOpen(false, false); });
})();

// 7. Sermon library: search, filter by book, and play a sermon in the player at the top.
(function () {
  var list = document.getElementById('sermon-list');
  if (!list) return;
  var q = document.getElementById('sermon-q');
  var book = document.getElementById('sermon-book');
  var none = document.getElementById('sermon-none');
  var items = Array.prototype.slice.call(list.children);

  function filter() {
    var phrase = q.value.toLowerCase().replace(/[–—]/g, '-').replace(/\s+/g, ' ').trim();
    // Words match anywhere; a number must follow its book ("john 5" finds John 5, not John 6:15).
    var words = phrase.split(' ').filter(function (w) { return w && !/^\d/.test(w); });
    var b = book.value, shown = 0;
    items.forEach(function (li) {
      var text = li.dataset.text.replace(/[–—]/g, '-');
      var hasNumber = /(^|\s)\d/.test(phrase);
      var match = !phrase || (hasNumber
        ? new RegExp('(^|[^\\w])' + phrase.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!\\d)').test(text)
        : words.every(function (w) { return text.indexOf(w) !== -1; }));
      var ok = (!b || li.dataset.book === b) && match;
      li.hidden = !ok; if (ok) shown++;
    });
    none.hidden = shown > 0;
  }
  q.addEventListener('input', filter);
  book.addEventListener('change', filter);
  document.querySelectorAll('[data-book]').forEach(function (el) {
    if (el.tagName !== 'BUTTON') return;
    el.addEventListener('click', function () { book.value = el.dataset.book; q.value = ''; filter(); list.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
  });

  // Play in the page rather than leaving for YouTube.
  list.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-video]');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
    var player = document.getElementById('player');
    if (!player) return;
    e.preventDefault();
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.video + '?rel=0&playsinline=1&autoplay=1';
    f.title = a.dataset.title;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    player.innerHTML = ''; player.appendChild(f);
    var t = player.nextElementSibling;
    if (t && t.classList.contains('video-title')) { t.textContent = a.dataset.title; t.hidden = false; }
    list.querySelectorAll('a[aria-current]').forEach(function (x) { x.removeAttribute('aria-current'); });
    a.setAttribute('aria-current', 'true');
    player.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
})();

// 8. Visit and contact forms. With a form service set up, send in the background and
//    say thank you. Without one, open the visitor's email app with the message filled in.
(function () {
  var forms = document.querySelectorAll('form[data-form]');
  if (!forms.length) return;
  var topic = new URLSearchParams(location.search).get('topic');

  forms.forEach(function (form) {
    var sel = form.querySelector('select[name="topic"]');
    if (sel && topic) { sel.value = topic; }
    if (topic && form.closest('section')) {
      var msg = form.querySelector('textarea');
      if (topic === 'elder' || topic === 'gospel') setTimeout(function () { msg && msg.focus({ preventScroll: false }); }, 300);
    }

    form.addEventListener('submit', function (e) {
      if (form.querySelector('[name="_gotcha"]').value) { e.preventDefault(); return; }
      var data = new FormData(form);
      var done = form.querySelector('.form-done');

      if (form.dataset.mailto) {
        e.preventDefault();
        var labels = { name: 'Name', email: 'Email', phone: 'Phone', sunday: 'Which Sunday', party: 'Who is coming', topic: 'About', message: 'Message' };
        var body = [];
        data.forEach(function (v, k) {
          if (k.charAt(0) === '_' || !v) return;
          if (k === 'topic' && sel) v = sel.options[sel.selectedIndex].text;
          body.push((labels[k] || k) + ': ' + v);
        });
        location.href = 'mailto:' + form.dataset.mailto +
          '?subject=' + encodeURIComponent(data.get('_subject') || 'Website message') +
          '&body=' + encodeURIComponent(body.join('\n\n'));
        return;
      }

      if (!window.fetch) return; // older browsers post the form normally
      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]');
      btn.disabled = true; btn.textContent = 'Sending…';
      fetch(form.action, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(); form.classList.add('sent'); done.hidden = false; done.focus && done.setAttribute('tabindex', '-1'); done.focus(); })
        .catch(function () { btn.disabled = false; btn.textContent = 'Try Again'; alert('Sorry, the message did not send. Please call or email us instead.'); });
    });
  });
})();
