# SM Legal — smlegal.bg

Двуезичен (BG / EN) уебсайт на SM Legal — Адвокатска кантора Марушкина, София.

## Структура
- Коренът на хранилището е готовият сайт — публикува се чрез GitHub Pages (клон `main`, папка `/`) на домейна smlegal.bg (файл `CNAME`).
- `index.html` и останалите `.html` в корена — българска версия; `en/` — английска версия.
- `pravni-uslugi/`, `en/practice-areas/` — 11 страници за правни услуги.
- `publikatsii/`, `en/insights/` — статии и новини.
- `assets/` — стилове, скриптове, лого (`assets/img/brand/`), иконки.
- Контакти: бутон за имейл (mailto) вместо форма — GitHub Pages не изпълнява PHP.
- Бисквитки: банер за съгласие (`assets/js/main.js`); Google Analytics се зарежда само след изрично съгласие и само ако в `_source/build.py` е зададен `GA_ID` (в HTML: атрибут `data-ga` на `#cookie`).
- Шрифтовете са в `assets/fonts/` (без заявки към Google Fonts).
- `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`, `404.html` — файлове за GitHub Pages и SEO. `ekip.html` и `en/team.html` пренасочват към „За нас“.
- `_source/` — генератор на сайта (Python): `python3 build.py --publish` сглобява сайта и го копира в корена.
  Всички текстове и промени по страниците са пренесени в `content_*.py` / `build.py` — генераторът създава сайта точно във вида, в който е публикуван. При бъдещи промени редактирайте източниците в `_source/` и стартирайте `python3 build.py --publish`.
  - `content_practice1.py`, `content_practice2.py` — 11-те области на практика; `content_services.py` — конкретните услуги (учредяване на ЕООД/ООД, синя карта, регистрация на търговска марка);
  - `content_insights.py` — статии и новини (вкл. `modified` за актуализирани статии и `related` за избраните свързани публикации);
  - `content_seo.py` — заглавия (`<title>`) и мета описания по страници;
  - `static/` — файлове, които се копират без промяна (напр. `llms.txt`); `REDIRECTS` в `build.py` — пренасочвания от стари адреси.
  Важно: не редактирайте директно HTML в корена — следващото `--publish` ще презапише промяната. Синхронизирано с публикувания сайт на 26.12.2026 (началната страница е в `content_home.py`; „Последни публикации“ се попълва сама от `content_insights.py`).

## Преди публикуване
1. Добавете снимката `assets/img/Sylvia-Marushkina-3.jpg` и логата на партньорите от стария сайт в `assets/img/`.
2. Подайте `https://smlegal.bg/sitemap.xml` в Google Search Console.
