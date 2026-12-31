(function () {
  'use strict';
  var TOTAL = 40;
  var LABELS = ["", "표지", "이 책 쓰는 법", "통합 목차", "강 오프닝 · 직관 그림", "오늘의 틀 다섯 개 · 실생활 예문 여덟 개", "팝송 코너 1", "팝송 코너 2 · 줍는 표현", "티키타카 상황극 1-1 · 카페 카운터에서", "티키타카 상황극 1-2 · 친구와 약속 잡기", "워크북 연습", "실전 말하기 체크", "강 오프닝 · 직관 그림", "오늘의 틀 다섯 개 · 실생활 예문 여덟 개", "팝송 코너 1", "팝송 코너 2 · 줍는 표현", "티키타카 상황극 2-1 · 전화가 안 될 때", "티키타카 상황극 2-2 · 감기에서 나은 뒤", "워크북 연습", "실전 말하기 체크", "강 오프닝 · 직관 그림", "오늘의 틀 다섯 개 · 실생활 예문 여덟 개", "팝송 코너 1", "팝송 코너 2 · 줍는 표현", "티키타카 상황극 3-1 · 친구 집 현관에서", "티키타카 상황극 3-2 · 하루 쉬어야 할 때", "워크북 연습", "실전 말하기 체크", "강 오프닝 · 직관 그림", "오늘의 틀 다섯 개 · 실생활 예문 여덟 개", "팝송 코너 1", "팝송 코너 2 · 줍는 표현", "티키타카 상황극 4-1 · 금요일 마감 보고서", "티키타카 상황극 4-2 · 집들이 시작 30분 전", "워크북 연습", "실전 말하기 체크", "① 팝송 빈칸", "② 워크북 연습 (01·02강)", "② 워크북 연습 (03·04강)", "③ 실전 말하기 체크 예시답안", "전체 음악 링크 모아보기 (16곡)"];
  var BOOK_TITLE = "쉬운 동사구로 살아남기 · 1~4강 실전 합본";
  var pages = Array.prototype.slice.call(document.querySelectorAll('#book section.page'));
  var cur = 1;
  var audio = document.getElementById('wbAudio');
  audio.preload = 'auto';
  var curAudioBtn = null;
  var toastTimer = null;

  function $(id) { return document.getElementById(id); }
  function toast(msg) {
    var t = $('wbToast'); if (!t) return;
    t.textContent = msg; t.classList.add('show');
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { t.classList.remove('show'); }, 2000);
  }
  function mmss(s) { var m = Math.floor(s / 60), r = s % 60; return m + ':' + (r < 10 ? '0' : '') + r; }

  function stopAudio() {
    if (curAudioBtn) { curAudioBtn.classList.remove('playing'); curAudioBtn.setAttribute('aria-pressed', 'false'); }
    curAudioBtn = null;
    try { audio.pause(); } catch (e) {}
  }
  function playAudio(btn) {
    if (curAudioBtn === btn) { stopAudio(); return; }
    stopAudio();
    closeAllYt();
    var src = btn.getAttribute('data-audio');
    if (!src) return;
    curAudioBtn = btn;
    btn.classList.add('playing'); btn.setAttribute('aria-pressed', 'true');
    try {
      audio.pause();
      audio.setAttribute('src', src);
      var p = audio.play();
      if (p && p.catch) { p.catch(function () { if (curAudioBtn === btn) { stopAudio(); toast('소리를 재생하지 못했어요'); } }); }
    } catch (e) { stopAudio(); }
  }
  audio.addEventListener('ended', stopAudio);
  audio.addEventListener('error', function () { if (curAudioBtn) { stopAudio(); toast('소리 파일을 불러오지 못했어요'); } });

  function closeAllYt() {
    Array.prototype.forEach.call(document.querySelectorAll('.ytbox'), function (b) { if (b.parentNode) b.parentNode.removeChild(b); });
    Array.prototype.forEach.call(document.querySelectorAll('.ytbtn[aria-expanded="true"]'), function (b) { b.setAttribute('aria-expanded', 'false'); });
  }
  function openYt(btn) {
    var id = btn.getAttribute('data-yt');
    var start = parseInt(btn.getAttribute('data-start') || '0', 10) || 0;
    var card = btn.closest ? (btn.closest('.song') || btn.closest('.trow')) : null;
    if (!card) return;
    var existing = card.querySelector('.ytbox');
    var same = !!existing && existing.getAttribute('data-yt') === id;
    closeAllYt();
    if (same) return;
    stopAudio();
    var box = document.createElement('div');
    box.className = 'ytbox';
    box.setAttribute('data-yt', id);
    var frame = document.createElement('div');
    frame.className = 'ytframe';
    var ifr = document.createElement('iframe');
    var src = 'https://www.youtube.com/embed/' + id + '?start=' + start + '&autoplay=1&rel=0&playsinline=1';
    if (location.protocol === 'http:' || location.protocol === 'https:') {
      src += '&origin=' + encodeURIComponent(location.origin);
    }
    ifr.setAttribute('src', src);
    ifr.setAttribute('title', btn.getAttribute('data-title') || 'YouTube 재생');
    ifr.setAttribute('allow', 'autoplay; encrypted-media; picture-in-picture; fullscreen');
    ifr.setAttribute('allowfullscreen', '');
    ifr.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
    frame.appendChild(ifr);
    box.appendChild(frame);
    var meta = document.createElement('div');
    meta.className = 'ytmeta';
    var now = document.createElement('span'); now.className = 'ytnow'; now.textContent = '▶ 책 안에서 재생 중';
    var ext = document.createElement('a');
    ext.href = 'https://www.youtube.com/watch?v=' + id + (start > 0 ? '&t=' + start + 's' : '');
    ext.target = '_blank'; ext.rel = 'noopener'; ext.textContent = 'YouTube에서 열기 ↗';
    var close = document.createElement('button');
    close.type = 'button'; close.className = 'ytclose'; close.textContent = '✕ 닫기';
    close.addEventListener('click', function () { closeAllYt(); });
    meta.appendChild(now); meta.appendChild(ext); meta.appendChild(close);
    box.appendChild(meta);
    var head = card.classList.contains('song') ? card.querySelector('.shead') : null;
    if (head) { head.parentNode.insertBefore(box, head.nextSibling); } else { card.appendChild(box); }
    btn.setAttribute('aria-expanded', 'true');
    if (box.scrollIntoView) { try { box.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); } catch (e) {} }
    toast(start > 0 ? (mmss(start) + '부터 재생해요') : '처음부터 재생해요');
  }

  function openToc() {
    $('tocDrawer').classList.add('open'); $('tocDrawer').setAttribute('aria-hidden', 'false');
    $('tocScrim').classList.add('open');
  }
  function closeToc() {
    $('tocDrawer').classList.remove('open'); $('tocDrawer').setAttribute('aria-hidden', 'true');
    $('tocScrim').classList.remove('open');
  }

  function go(n) {
    n = Math.max(1, Math.min(TOTAL, n));
    cur = n;
    pages.forEach(function (p) { p.classList.toggle('active', parseInt(p.getAttribute('data-page'), 10) === n); });
    $('pgNow').textContent = n;
    $('pgWhere').textContent = LABELS[n] || '';
    $('prevBtn').disabled = (n <= 1);
    $('nextBtn').disabled = (n >= TOTAL);
    Array.prototype.forEach.call(document.querySelectorAll('#tocList a'), function (a) {
      a.classList.toggle('current', parseInt(a.getAttribute('data-page'), 10) === n);
    });
    closeAllYt(); stopAudio(); closeToc();
    window.scrollTo(0, 0);
    try { localStorage.setItem('easyverbs_page', String(n)); } catch (e) {}
    try { history.replaceState(null, '', '#p' + n); } catch (e) {}
    document.title = (n > 1 ? n + '쪽 · ' + LABELS[n] + ' · ' : '') + BOOK_TITLE;
  }

  // ── 클릭 위임
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    var spk = t.closest('.spk-btn');
    if (spk) { e.preventDefault(); e.stopPropagation(); playAudio(spk); return; }
    var yt = t.closest('.ytbtn[data-yt]');
    if (yt) { e.preventDefault(); openYt(yt); return; }
    var lnk = t.closest('a[data-page]');
    if (lnk) { e.preventDefault(); go(parseInt(lnk.getAttribute('data-page'), 10)); return; }
  }, false);

  $('prevBtn').addEventListener('click', function () { go(cur - 1); });
  $('nextBtn').addEventListener('click', function () { go(cur + 1); });
  $('tocBtn').addEventListener('click', openToc);
  $('tocClose').addEventListener('click', closeToc);
  $('tocScrim').addEventListener('click', closeToc);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { closeToc(); return; }
    var tag = (e.target && e.target.tagName || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea' || tag === 'select') return;
    if (e.key === 'ArrowRight' && cur < TOTAL) go(cur + 1);
    if (e.key === 'ArrowLeft' && cur > 1) go(cur - 1);
  });

  // ── 좌우로 밀어 쪽 넘기기 (터치)
  var tsx = 0, tsy = 0, tracking = false;
  var bookEl = $('book');
  bookEl.addEventListener('touchstart', function (e) {
    if (e.touches.length !== 1) { tracking = false; return; }
    var t = e.target;
    if (t && t.closest && t.closest('button, a, input, textarea, select, iframe, .ytbox')) { tracking = false; return; }
    tracking = true; tsx = e.touches[0].clientX; tsy = e.touches[0].clientY;
  }, { passive: true });
  bookEl.addEventListener('touchend', function (e) {
    if (!tracking) return; tracking = false;
    var t = e.changedTouches[0], dx = t.clientX - tsx, dy = t.clientY - tsy;
    if (Math.abs(dx) > 70 && Math.abs(dx) > Math.abs(dy) * 1.6) { if (dx < 0) go(cur + 1); else go(cur - 1); }
  }, { passive: true });

  window.addEventListener('hashchange', function () {
    var m = /^#p(\d+)$/.exec(location.hash || '');
    if (m) { var n = parseInt(m[1], 10); if (n !== cur) go(n); }
  });

  // ── 시작 쪽: 주소의 #pN > 마지막으로 보던 쪽 > 표지
  var start = 1;
  var hm = /^#p(\d+)$/.exec(location.hash || '');
  if (hm) start = parseInt(hm[1], 10);
  else {
    try { var saved = parseInt(localStorage.getItem('easyverbs_page') || '0', 10); if (saved >= 1 && saved <= TOTAL) start = saved; } catch (e) {}
  }
  go(start);
  // 해시(#p5)로 열었을 때 브라우저가 책을 위쪽 바 밑으로 스크롤해 버리는 것 방지
  window.addEventListener('load', function () { setTimeout(function () { window.scrollTo(0, 0); }, 0); });
})();
