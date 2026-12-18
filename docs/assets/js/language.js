/* Language detection and suggestion banner for Loop Blog.
 *
 * GitHub Pages is static hosting, so there is no server-side
 * Accept-Language routing. Instead we predict the visitor's preferred
 * language from navigator.languages (browser/OS setting) plus any
 * previously saved choice, and — only when a published localization
 * exists for that language — show a suggestion banner. We never
 * force-redirect: search engines and shared links must keep working.
 */
(function (global) {
  'use strict';

  var PRIMARY_MAP = {
    ja: 'ja',
    en: 'en',
    es: 'es',
    fr: 'fr',
    de: 'de',
    it: 'it',
    hi: 'hi',
    id: 'id',
    in: 'id',
    ar: 'ar',
    ru: 'ru',
    ko: 'ko',
    tr: 'tr',
    pt: 'pt-BR',
    bn: 'bn',
    am: 'am',
    ha: 'ha',
    tl: 'tl',
    fil: 'tl',
    ne: 'ne'
  };

  var EXACT_MAP = {
    'pt-br': 'pt-BR',
    'pt-pt': 'pt-PT',
    'zh-cn': 'zh-CN',
    'zh-sg': 'zh-CN',
    'zh-hans': 'zh-CN',
    'zh-tw': 'zh-TW',
    'zh-hk': 'zh-TW',
    'zh-mo': 'zh-TW',
    'zh': 'zh-CN'
  };

  function normalizeCode(tag) {
    if (!tag || typeof tag !== 'string') return '';
    var value = tag.trim().toLowerCase();
    if (!value) return '';
    if (EXACT_MAP[value]) return EXACT_MAP[value];
    var primary = value.split('-')[0].split('_')[0];
    return PRIMARY_MAP[primary] || primary;
  }

  function detectPreferred(languages, availableCodes) {
    var available = {};
    (availableCodes || []).forEach(function (code) { available[code] = true; });
    var list = languages && languages.length ? languages : [];
    for (var i = 0; i < list.length; i++) {
      var code = normalizeCode(list[i]);
      if (code && available[code]) return code;
    }
    return '';
  }

  function chooseTarget(options) {
    var available = options.availableCodes || [];
    var current = options.current || '';
    var stored = options.stored || '';
    var target = '';
    if (stored && available.indexOf(stored) !== -1) {
      target = stored;
    } else {
      target = detectPreferred(options.languages, available);
    }
    if (!target || target === current) return '';
    return target;
  }

  /* Fixed-English count label shown beside the language dropdown,
   * e.g. "20 languages". The number is the count of published
   * languages and grows automatically as locales are published. */
  function formatLanguageCount(count) {
    var n = parseInt(count, 10) || 0;
    return n === 1 ? '1 language' : n + ' languages';
  }

  var MESSAGES = {
    ja: {
      text: 'ブラウザの言語設定「{language}」に合わせて表示を切り替えられます。',
      switchLabel: '切り替える',
      dismissLabel: '閉じる'
    },
    en: {
      text: 'This page is available in {language} based on your browser language settings.',
      switchLabel: 'Switch language',
      dismissLabel: 'Dismiss'
    },
    'zh-CN': {
      text: '此页面有{language}版本，您可以根据浏览器语言设置切换查看。',
      switchLabel: '切换语言',
      dismissLabel: '关闭'
    },
    fr: {
      text: 'Cette page est également disponible en {language} selon les paramètres de langue de votre navigateur.',
      switchLabel: 'Changer de langue',
      dismissLabel: 'Fermer'
    },
    hi: {
      text: 'यह पृष्ठ आपकी ब्राउज़र भाषा सेटिंग के आधार पर {language} में भी उपलब्ध है।',
      switchLabel: 'भाषा बदलें',
      dismissLabel: 'बंद करें'
    },
    es: {
      text: 'Esta página está disponible en {language} según la configuración de idioma de su navegador.',
      switchLabel: 'Cambiar idioma',
      dismissLabel: 'Cerrar'
    },
    ar: {
      text: 'هذه الصفحة متاحة أيضًا بـ{language} وفقًا لإعدادات لغة المتصفح.',
      switchLabel: 'تبديل اللغة',
      dismissLabel: 'إغلاق'
    },
    ur: {
      text: 'یہ صفحہ آپ کی براؤزر زبان کی ترتیبات کی بنیاد پر {language} میں بھی دستیاب ہے۔',
      switchLabel: 'زبان تبدیل کریں',
      dismissLabel: 'بند کریں'
    },
    'pt-BR': {
      text: 'Esta página também está disponível em {language}, de acordo com as configurações de idioma do seu navegador.',
      switchLabel: 'Mudar de idioma',
      dismissLabel: 'Fechar'
    },
    bn: {
      text: 'আপনার ব্রাউজারের ভাষা সেটিং অনুসারে এই পৃষ্ঠাটি {language}-এও পাওয়া যায়।',
      switchLabel: 'ভাষা পরিবর্তন করুন',
      dismissLabel: 'বন্ধ করুন'
    },
    ru: {
      text: 'Эта страница также доступна на языке {language} в соответствии с настройками языка браузера.',
      switchLabel: 'Сменить язык',
      dismissLabel: 'Закрыть'
    },
    am: {
      text: 'በአሳሽዎ የቋንቋ ቅንብር መሠረት ይህ ገጽ በ{language}ም ይገኛል።',
      switchLabel: 'ቋንቋ ይቀይሩ',
      dismissLabel: 'ዝጋ'
    },
    ha: {
      text: 'Wannan shafin yana samuwa a cikin {language} bisa ga saitunan yaren burauzarka.',
      switchLabel: 'Canja yare',
      dismissLabel: 'Rufe'
    },
    id: {
      text: 'Halaman ini tersedia dalam {language} sesuai pengaturan bahasa peramban Anda.',
      switchLabel: 'Ganti bahasa',
      dismissLabel: 'Tutup'
    },
    de: {
      text: 'Diese Seite ist laut Ihren Browsereinstellungen auch auf {language} verfügbar.',
      switchLabel: 'Sprache wechseln',
      dismissLabel: 'Schließen'
    },
    it: {
      text: 'Questa pagina è disponibile anche in {language} in base alle impostazioni della lingua del browser.',
      switchLabel: 'Cambia lingua',
      dismissLabel: 'Chiudi'
    },
    tr: {
      text: 'Bu sayfa, tarayıcı dil ayarlarınıza göre {language} dilinde de mevcut.',
      switchLabel: 'Dili değiştir',
      dismissLabel: 'Kapat'
    },
    ko: {
      text: '이 페이지는 브라우저 언어 설정에 따라 {language}로도 볼 수 있습니다.',
      switchLabel: '언어 전환',
      dismissLabel: '닫기'
    },
    pl: {
      text: 'Ta strona jest dostępna również w języku {language} zgodnie z ustawieniami przeglądarki.',
      switchLabel: 'Zmień język',
      dismissLabel: 'Zamknij'
    },
    th: {
      text: 'หน้านี้มีให้บริการในภาษา {language} ตามการตั้งค่าภาษาของเบราว์เซอร์ของคุณ',
      switchLabel: 'เปลี่ยนภาษา',
      dismissLabel: 'ปิด'
    },
    vi: {
      text: 'Trang này cũng có sẵn bằng {language} theo cài đặt ngôn ngữ của trình duyệt.',
      switchLabel: 'Đổi ngôn ngữ',
      dismissLabel: 'Đóng'
    },
    'zh-TW': {
      text: '本頁面也可依瀏覽器語言設定以{language}顯示。',
      switchLabel: '切換語言',
      dismissLabel: '關閉'
    },
    tl: {
      text: 'Available din ang pahinang ito sa {language} ayon sa setting ng wika ng iyong browser.',
      switchLabel: 'Palitan ang wika',
      dismissLabel: 'Isara'
    },
    ne: {
      text: 'तपाईंको ब्राउजरको भाषा सेटिङ अनुसार यो पृष्ठ {language}मा पनि उपलब्ध छ।',
      switchLabel: 'भाषा परिवर्तन गर्नुहोस्',
      dismissLabel: 'बन्द गर्नुहोस्'
    }
  };

  var STORAGE_KEY = 'loop-lang';
  var DISMISS_KEY = 'loop-lang-dismissed-until';
  var DISMISS_DAYS = 30;

  function readStorage(key) {
    try { return global.localStorage ? global.localStorage.getItem(key) : null; }
    catch (e) { return null; }
  }

  function writeStorage(key, value) {
    try { if (global.localStorage) global.localStorage.setItem(key, value); }
    catch (e) { /* private mode etc. */ }
  }

  function track(eventName, params) {
    if (typeof global.gtag === 'function') {
      global.gtag('event', eventName, params);
    }
  }

  function completeSwitcher(config) {
    document.querySelectorAll('nav').forEach(function (nav) {
      var existing = nav.querySelectorAll('a[data-loop-lang]');
      if (!existing.length) return;
      var present = {};
      existing.forEach(function (link) {
        present[link.getAttribute('data-loop-lang')] = true;
      });
      (config.availableCodes || []).forEach(function (code) {
        if (code === config.current || present[code]) return;
        var href = (config.counterpartUrls || {})[code];
        if (!href) return;
        var link = document.createElement('a');
        link.href = href;
        link.setAttribute('hreflang', code);
        link.setAttribute('data-loop-lang', code);
        link.textContent = (config.labels && config.labels[code]) || code;
        nav.appendChild(link);
      });
    });
  }

  /* Turn the flat row of language links into a compact dropdown list.
   * The links stay in the DOM (and work without this script), but are
   * moved into a disclosure menu toggled by a button showing the
   * current language. */
  function collapseSwitcher(config) {
    document.querySelectorAll('nav').forEach(function (nav) {
      var links = nav.querySelectorAll('a[data-loop-lang]');
      if (!links.length) return;

      var wrapper = document.createElement('div');
      wrapper.className = 'lang-switch';

      var toggle = document.createElement('button');
      toggle.type = 'button';
      toggle.className = 'lang-switch-toggle';
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-controls', 'lang-switch-menu');
      var label = document.createElement('span');
      label.className = 'lang-switch-label';
      label.textContent = (config.labels && config.labels[config.current]) || config.current || 'Language';
      var caret = document.createElement('span');
      caret.className = 'lang-switch-caret';
      caret.setAttribute('aria-hidden', 'true');
      caret.textContent = '\u25BE';
      toggle.appendChild(label);
      toggle.appendChild(caret);

      var menu = document.createElement('ul');
      menu.className = 'lang-switch-menu';
      menu.id = 'lang-switch-menu';
      menu.hidden = true;

      wrapper.appendChild(toggle);
      wrapper.appendChild(menu);
      nav.insertBefore(wrapper, links[0]);

      /* Count label immediately after (right of) the dropdown. */
      var available = config.availableCodes || [];
      if (available.length) {
        var countLabel = document.createElement('span');
        countLabel.className = 'lang-count';
        countLabel.textContent = formatLanguageCount(available.length);
        nav.insertBefore(countLabel, links[0]);
      }

      links.forEach(function (link) {
        var item = document.createElement('li');
        item.appendChild(link);
        menu.appendChild(item);
      });

      function setOpen(open) {
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        menu.hidden = !open;
      }

      toggle.addEventListener('click', function (event) {
        event.stopPropagation();
        setOpen(menu.hidden);
      });
      document.addEventListener('click', function (event) {
        if (!wrapper.contains(event.target)) setOpen(false);
      });
      document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && !menu.hidden) {
          setOpen(false);
          toggle.focus();
        }
      });
      menu.addEventListener('click', function (event) {
        if (event.target.closest && event.target.closest('a')) setOpen(false);
      });
    });
  }

  function init() {
    var config = global.__LOOP_I18N__;
    if (!config || !config.current) return;

    completeSwitcher(config);
    collapseSwitcher(config);

    document.querySelectorAll('a[data-loop-lang]').forEach(function (link) {
      link.addEventListener('click', function () {
        writeStorage(STORAGE_KEY, link.getAttribute('data-loop-lang'));
      });
    });

    var languages = global.navigator && global.navigator.languages
      ? Array.prototype.slice.call(global.navigator.languages)
      : [global.navigator ? global.navigator.language : ''];
    var target = chooseTarget({
      current: config.current,
      stored: readStorage(STORAGE_KEY) || '',
      languages: languages,
      availableCodes: config.availableCodes || []
    });
    if (!target) return;

    var dismissedUntil = parseInt(readStorage(DISMISS_KEY) || '0', 10);
    if (dismissedUntil && Date.now() < dismissedUntil) return;

    var targetUrl = (config.counterpartUrls && config.counterpartUrls[target]) || null;
    if (!targetUrl) return;

    var messages = MESSAGES[config.current] || MESSAGES.en;
    var targetLabel = (config.labels && config.labels[target]) || target;
    var message = messages.text.replace('{language}', targetLabel);

    var banner = document.createElement('div');
    banner.className = 'lang-banner';
    banner.setAttribute('role', 'region');
    banner.setAttribute('aria-label', messages.switchLabel);

    var text = document.createElement('p');
    text.textContent = message;

    var switchLink = document.createElement('a');
    switchLink.className = 'button-link';
    switchLink.href = targetUrl;
    switchLink.setAttribute('hreflang', target);
    switchLink.setAttribute('data-loop-lang', target);
    switchLink.textContent = messages.switchLabel;

    var dismissButton = document.createElement('button');
    dismissButton.type = 'button';
    dismissButton.className = 'button-link ghost';
    dismissButton.textContent = messages.dismissLabel;
    dismissButton.addEventListener('click', function () {
      var until = Date.now() + DISMISS_DAYS * 24 * 60 * 60 * 1000;
      writeStorage(DISMISS_KEY, String(until));
      banner.remove();
      track('language_suggestion_dismissed', { from_lang: config.current, to_lang: target });
    });

    var actions = document.createElement('div');
    actions.className = 'lang-banner-actions';
    actions.appendChild(switchLink);
    actions.appendChild(dismissButton);

    banner.appendChild(text);
    banner.appendChild(actions);
    document.body.appendChild(banner);
    track('language_suggestion_shown', { from_lang: config.current, to_lang: target });
  }

  var api = {
    normalizeCode: normalizeCode,
    detectPreferred: detectPreferred,
    chooseTarget: chooseTarget,
    formatLanguageCount: formatLanguageCount
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
  global.LoopLanguage = api;
  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', init);
    } else {
      init();
    }
  }
})(typeof window !== 'undefined' ? window : globalThis);
