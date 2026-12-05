// Keep every translation readable through ordinary fragment links when scripting is off.
(() => {
    const articles = Array.from(document.querySelectorAll('main > article[lang]'));
    const links = Array.from(document.querySelectorAll('[data-language-list] a'));
    const picker = document.querySelector('[data-language-list]');
    const page = document.body.dataset.document;
    const peer = page === 'support' ? 'privacy' : 'support';

    function browserLanguage() {
        for (const tag of navigator.languages || [navigator.language]) {
            const locale = new Intl.Locale(tag);
            let lang = locale.language;
            if (lang === 'zh') lang = locale.maximize().script === 'Hant' ? 'zh-Hant' : 'zh-Hans';
            if (lang === 'pt') lang = 'pt-BR';
            if (articles.some(article => article.lang === lang)) return lang;
        }
        return 'en';
    }

    function selectLanguage() {
        const target = document.getElementById(location.hash.slice(1));
        const language = target?.closest('article[lang]')?.lang || browserLanguage();
        const selected = articles.find(article => article.lang === language) || articles[0];
        for (const article of articles) article.hidden = article !== selected;
        document.documentElement.lang = selected.lang;
        document.documentElement.dir = selected.dir || 'ltr';
        const current = links.find(link => link.lang === selected.lang);
        for (const link of links) {
            if (link === current) link.setAttribute('aria-current', 'true');
            else link.removeAttribute('aria-current');
        }
        document.querySelector('[data-current-language]').textContent = current.textContent;
        for (const link of document.querySelectorAll('[data-peer]')) {
            link.textContent = current.dataset.peerLabel;
            link.href = peer + '.html#' + peer + '-' + current.dataset.peerLanguage;
        }
        picker.open = false;
    }

    picker.addEventListener('click', event => {
        const link = event.target.closest('a[lang]');
        if (link && link.hash === location.hash) picker.open = false;
    });
    selectLanguage();
    window.addEventListener('hashchange', () => {
        selectLanguage();
        window.scrollTo(0, 0);
    });
})();
