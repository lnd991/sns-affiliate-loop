/* 言語トップページのページ送り（軽量化版）。
 * 先頭12件だけサーバー側で HTML 出力し、残りは search.json（全記事メタ）から
 * 取得してクライアント側でカードを描画する。search.json が無い環境では
 * 何もしない（先頭12件のみ表示）。URL は ?page=N を history.pushState で管理。
 */
(function () {
  'use strict';
  var list = document.getElementById('topic-posts');
  var nav = document.getElementById('lang-pagination');
  if (!list || !nav) return;
  if (list.dataset.loopHome) return; // 二重初期化ガード
  list.dataset.loopHome = '1';

  var perPage = parseInt(list.dataset.perPage || '12', 10);
  var totalCount = parseInt(list.dataset.total || '0', 10);
  var totalPages = Math.max(1, Math.ceil(totalCount / perPage));
  if (totalPages <= 1) return;

  var pageBase = list.dataset.pageBase || window.location.pathname;
  var pageFromUrl = function () {
    var v = parseInt(new URLSearchParams(window.location.search).get('page'), 10);
    if (isNaN(v) || v < 1) v = 1;
    return Math.min(v, totalPages);
  };
  var urlFor = function (p) { return p <= 1 ? pageBase : pageBase + '?page=' + p; };

  var prevEl = document.getElementById('lang-page-prev');
  var nextEl = document.getElementById('lang-page-next');
  var numbersEl = document.getElementById('lang-page-numbers');
  var statusEl = document.getElementById('lang-page-status');

  // JSON からカードを描画するための最小テンプレ
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function cardHtml(item, labels) {
    var img = item.image
      ? '<img class="thumb" src="' + esc(item.image) + '" alt="" loading="lazy" width="720" height="405">'
      : '';
    var minutes = item.minutes || Math.max(1, Math.round((item.content || item.excerpt || '').length / 500));
    return '<li class="post-card category-' + esc(item.category) + '">' +
      '<a href="' + esc(item.url) + '">' + img +
      '<div class="body"><span class="card-cat">' + esc(item.category_label) + '</span>' +
      '<h2>' + esc(item.title) + '</h2>' +
      '<div class="card-meta"><time datetime="' + esc(item.date) + '">' + esc(item.date) + '</time>' +
      '<span aria-hidden="true">·</span><span>' + minutes + ' ' + esc(labels.minutes) + '</span>' +
      '</div></div></a></li>';
  }

  function setNavState(el, page, isPrev) {
    if (!el) return;
    var disabled = isPrev ? page <= 1 : page >= totalPages;
    var target = isPrev ? page - 1 : page + 1;
    el.classList.toggle('pagination-disabled', disabled);
    if (disabled) {
      el.setAttribute('aria-disabled', 'true');
      el.setAttribute('tabindex', '-1');
      el.removeAttribute('href');
    } else {
      el.removeAttribute('aria-disabled');
      el.removeAttribute('tabindex');
      el.href = urlFor(target);
    }
  }

  function renderNumbers(page) {
    if (!numbersEl) return;
    while (numbersEl.firstChild) numbersEl.removeChild(numbersEl.firstChild);
    var wStart = Math.max(1, page - 2);
    var wEnd = Math.min(totalPages, page + 2);
    function addLink(num) {
      var a = document.createElement('a');
      a.className = 'page-num';
      a.href = urlFor(num);
      a.textContent = num;
      a.dataset.page = num;
      numbersEl.appendChild(a);
    }
    function addCurrent(num) {
      var s = document.createElement('span');
      s.className = 'page-num current';
      s.setAttribute('aria-current', 'page');
      s.textContent = num;
      numbersEl.appendChild(s);
    }
    function addEllipsis() {
      var s = document.createElement('span');
      s.className = 'page-ellipsis';
      s.setAttribute('aria-hidden', 'true');
      s.textContent = '…';
      numbersEl.appendChild(s);
    }
    if (wStart > 1) {
      addLink(1);
      if (wStart > 2) addEllipsis();
    }
    for (var n = wStart; n <= wEnd; n++) {
      if (n === page) addCurrent(n); else addLink(n);
    }
    if (wEnd < totalPages) {
      if (wEnd < totalPages - 1) addEllipsis();
      addLink(totalPages);
    }
  }

  var jsonCache = null;
  function fetchJson() {
    if (jsonCache) return jsonCache;
    var url = list.dataset.searchJson;
    if (!url) return null;
    jsonCache = fetch(url).then(function (r) { return r.json(); });
    return jsonCache;
  }

  var labels = {
    minutes: list.dataset.minutesLabel || 'min read',
    status: list.dataset.statusLabel || 'Page {page} / {total} ({count} articles)'
  };

  function renderStatus(page) {
    if (!statusEl) return;
    statusEl.textContent = labels.status
      .replace('{page}', page).replace('{total}', totalPages).replace('{count}', totalCount);
  }

  function renderPage(page) {
    var start = (page - 1) * perPage;
    var end = start + perPage;
    setNavState(prevEl, page, true);
    setNavState(nextEl, page, false);
    renderNumbers(page);
    renderStatus(page);
    if (page === 1) return; // 先頭ページはサーバー出力済み
    fetchJson().then(function (items) {
      if (!items) return;
      var slice = items.slice(start, end);
      var html = slice.map(function (it) { return cardHtml(it, labels); }).join('');
      list.innerHTML = html;
      list.setAttribute('data-page', page);
    }).catch(function () { /* JSON 取得失敗時は先頭12件のまま */ });
  }

  function go(page, push) {
    page = Math.min(Math.max(page, 1), totalPages);
    renderPage(page);
    if (push && window.location.pathname + window.location.search !== urlFor(page)) {
      window.history.pushState({ langPage: page }, '', urlFor(page));
    }
    list.setAttribute('tabindex', '-1');
    list.focus({ preventScroll: true });
    list.scrollIntoView({ block: 'start' });
  }

  nav.addEventListener('click', function (event) {
    var target = event.target;
    var anchor = null;
    while (target && target !== nav) {
      if (target.tagName === 'A') { anchor = target; break; }
      target = target.parentNode;
    }
    if (!anchor) return;
    if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    if (anchor.getAttribute('aria-disabled') === 'true') { event.preventDefault(); return; }
    var page;
    if (anchor === prevEl) page = pageFromUrl() - 1;
    else if (anchor === nextEl) page = pageFromUrl() + 1;
    else if (anchor.dataset && anchor.dataset.page) page = parseInt(anchor.dataset.page, 10);
    else return;
    event.preventDefault();
    go(page, true);
  });

  window.addEventListener('popstate', function () { go(pageFromUrl(), false); });

  // 初期表示: ?page=N があればそのページへ（JSON が取れ次第描画）
  var initial = pageFromUrl();
  setNavState(prevEl, initial, true);
  setNavState(nextEl, initial, false);
  renderNumbers(initial);
  renderStatus(initial);
})();
