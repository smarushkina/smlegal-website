"""Началната страница (BG и EN) — синхронизирана с публикувания сайт на 26.12.2026.

STRIP е лентата „Актуално“ над <main>; MAIN е съдържанието на <main> до лентата за
консултация. На мястото на {LATEST_ITEMS} build.py слага сам петте най-нови
публикации от content_insights.py. Връзките са относителни спрямо началната
страница (корена за BG, en/ за EN)."""

HOME_LIVE = {
 "bg": {
  "strip": r"""
<div class="news-strip" aria-label="Актуално">
 <div class="wrap news-strip__in">
  <span class="news-strip__tag">Актуално</span>
  <div class="news-strip__items" aria-live="off">
   <a class="news-strip__item is-on" href="pravni-uslugi/venture-ready.html">Ново: Venture Ready — пакет за стартъпи при първа инвестиция</a>
   <a class="news-strip__item" href="publikatsii/promeni-erpr-zakon-za-chuzhdentsite-2026.html">Промени в единното разрешение за пребиваване и работа от декември 2026 г. <span>(ДВ бр. 108/2026)</span></a>
   <a class="news-strip__item" href="publikatsii/targovsko-predstavitelstvo-v-balgariya.html">Търговско представителство в България: регистрация и право на пребиваване</a>
  </div>
  <a class="news-strip__all" href="publikatsii.html">Всички публикации</a>
 </div>
</div>
""",
  "main": r"""
<!-- 1 · Първи екран с банери -->
<section class="hero hero--banners">
 <svg class="hero__lines" viewBox="0 0 600 600" aria-hidden="true">
  <g fill="none" stroke="currentColor" stroke-width=".8">
   <circle cx="300" cy="300" r="250"/><circle cx="300" cy="300" r="190"/><circle cx="300" cy="300" r="130" stroke-dasharray="2 7"/>
   <path d="M50 300h500M300 50v500" stroke-dasharray="1 9"/>
   <path d="M123 123l354 354M477 123L123 477" opacity=".5"/>
  </g>
 </svg>
 <div class="wrap hb">
  <div class="hb__copy reveal">
   <span class="eyebrow">Адвокатска кантора · София</span>
   <h1>Правна сигурност <em>на всеки етап</em> от развитието на вашия бизнес</h1>
   <p class="lead">Задълбочен анализ, прецизно изготвени документи и лична ангажираност — от първата консултация до приключването на всеки казус.</p>
   <div class="hero__cta"><a class="btn" href="kontakti.html">Заявете консултация</a><a class="btn btn--ghost" href="pravni-uslugi.html">Правни услуги</a></div>
  </div>

  <div class="bnr reveal" data-banner aria-roledescription="въртящ се банер" aria-label="Акценти">
   <div class="bnr__stage">
    <article class="bslide is-on" aria-roledescription="банер" aria-label="1 от 3">
     <svg class="bslide__icon" viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4c6 5 9 12 9 20l-4 8H19l-4-8c0-8 3-15 9-20z"/><circle cx="24" cy="19" r="4"/><path d="M19 32l-5 6 1 6 6-5M29 32l5 6-1 6-6-5M22 38h4"/></svg>
     <span class="bslide__tag">Ново · Venture Ready</span>
     <h2 class="bslide__h">Venture Ready — правна подкрепа за стартъпи при първа инвестиция</h2>
     <p>Учредяване, договор между съдружниците, преглед на инвестиционен договор и конвертируем заем, приемане на инвеститора за съдружник.</p>
     <a class="link-arrow" href="pravni-uslugi/venture-ready.html">Вижте пакета</a>
    </article>
    <article class="bslide" aria-roledescription="банер" aria-label="2 от 3">
     <svg class="bslide__icon" viewBox="0 0 48 48" aria-hidden="true"><path d="M10 6h20l8 8v28H10z"/><path d="M30 6v8h8"/><path d="M16 22h16M16 28h16M16 34h10"/></svg>
     <span class="bslide__tag">Новина · декември 2026</span>
     <h2 class="bslide__h">Промени в единното разрешение за пребиваване и работа</h2>
     <p>Нови срокове за решение, смяна на работодателя и правила при безработица след ДВ бр. 108/2026.</p>
     <a class="link-arrow" href="publikatsii/promeni-erpr-zakon-za-chuzhdentsite-2026.html">Прочетете новината</a>
    </article>
    <article class="bslide" aria-roledescription="банер" aria-label="3 от 3">
     <svg class="bslide__icon" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="19"/><path d="M24 5c-6 6-6 32 0 38M24 5c6 6 6 32 0 38M6 18h36M6 30h36"/><circle cx="36" cy="36" r="7" class="fill"/><path d="M33.5 36l2 2 3.5-4" /></svg>
     <span class="bslide__tag">Търговски марки</span>
     <h2 class="bslide__h">Регистрация на търговска марка — в България, ЕС и по света</h2>
     <p>Проучване, подаване и защита по национален, европейски и международен ред (Мадридска система).</p>
     <a class="link-arrow" href="pravni-uslugi/registratsiya-na-targovska-marka.html">Научете повече</a>
    </article>
   </div>
   <div class="bnr__nav">
    <div class="bnr__dots" role="group" aria-label="Избор на банер">
     <button type="button" aria-label="Банер 1" aria-current="true"></button><button type="button" aria-label="Банер 2"></button><button type="button" aria-label="Банер 3"></button>
    </div>
    <div class="bnr__progress" aria-hidden="true"><span></span></div>
   </div>
  </div>
 </div>
</section>

<section class="vr-promo"><div class="wrap vr-promo__in reveal">
 <div class="vr-promo__copy"><span class="eyebrow">Пакет за стартъпи</span><h2>Venture Ready</h2><p>Правна подкрепа за основатели при първа инвестиция — от учредяването на дружеството до вписването на инвеститора като съдружник. Фиксирано възнаграждение, договорено предварително.</p>
 <div class="hero__cta"><a class="btn" href="pravni-uslugi/venture-ready.html">Вижте пакета</a><a class="btn btn--ghost" href="kontakti.html">Заявете консултация</a></div></div>
 <ol class="vr-promo__steps"><li><span>1</span>Учредяване на дружеството</li><li><span>2</span>Договор между съдружниците</li><li><span>3</span>Инвестиционен договор или конвертируем заем</li><li><span>4</span>Приемане на инвеститора за съдружник</li></ol>
</div></section>

<section class="section section--slate"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Как работим</span><h2>Последователен процес — от първата консултация до приключването на възложената работа</h2></div>
 <ol class="steps"><li class="step reveal"><h3>Консултация</h3><p>Изслушваме ви, изясняваме целите и фактическата обстановка и очертаваме възможните варианти.</p></li><li class="step reveal"><h3>Анализ</h3><p>Проучваме документите и приложимото право и идентифицираме правните рискове.</p></li><li class="step reveal"><h3>Решение</h3><p>Предлагаме конкретен план за действие с ясни срокове и предварително договорено възнаграждение.</p></li><li class="step reveal"><h3>Подкрепа</h3><p>Изпълняваме възложената работа, представляваме ви пред трети лица и институции и оставаме на разположение и след приключването ѝ.</p></li></ol>
</div></section>

<!-- 9 · Последни публикации -->
<section class="section latest">
 <div class="wrap">
  <div class="sec-row reveal"><div><span class="eyebrow">Публикации</span><h2>Последни новини и статии</h2></div>
   <div class="latest__ctl"><button type="button" data-lp aria-label="Назад"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button><button type="button" data-ln aria-label="Напред"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button></div></div>
  <div class="latest__track" tabindex="0" aria-label="Последни публикации">
{LATEST_ITEMS}
  </div>
 </div>
</section>

""",
 },
 "en": {
  "strip": r"""
<div class="news-strip" aria-label="Latest">
 <div class="wrap news-strip__in">
  <span class="news-strip__tag">Latest</span>
  <div class="news-strip__items" aria-live="off">
   <a class="news-strip__item is-on" href="practice-areas/venture-ready.html">New: Venture Ready — a package for start-ups raising their first investment</a>
   <a class="news-strip__item" href="insights/single-permit-bulgaria-2026-amendments.html">Bulgaria’s Single Permit for residence and work: what changes from December 2026 <span>(State Gazette No. 108/2026)</span></a>
   <a class="news-strip__item" href="insights/trade-representative-office-bulgaria.html">Trade Representative Office in Bulgaria: registration and residence rights</a>
  </div>
  <a class="news-strip__all" href="insights.html">All insights</a>
 </div>
</div>
""",
  "main": r"""
<section class="hero hero--banners">
 <svg class="hero__lines" viewBox="0 0 600 600" aria-hidden="true">
  <g fill="none" stroke="currentColor" stroke-width=".8">
   <circle cx="300" cy="300" r="250"/><circle cx="300" cy="300" r="190"/><circle cx="300" cy="300" r="130" stroke-dasharray="2 7"/>
   <path d="M50 300h500M300 50v500" stroke-dasharray="1 9"/>
   <path d="M123 123l354 354M477 123L123 477" opacity=".5"/>
  </g>
 </svg>
 <div class="wrap hb">
  <div class="hb__copy reveal">
   <span class="eyebrow">Law firm · Sofia, Bulgaria</span>
   <h1>Legal solutions that keep your business <em>moving</em> forward</h1>
   <p class="lead">Thorough analysis, precisely drafted documentation and personal commitment — from the first consultation to the conclusion of every matter.</p>
   <div class="hero__cta"><a class="btn" href="contact.html">Request a consultation</a><a class="btn btn--ghost" href="practice-areas.html">Practice areas</a></div>
  </div>

  <div class="bnr reveal" data-banner aria-roledescription="carousel" aria-label="Highlights">
   <div class="bnr__stage">
    <article class="bslide is-on" aria-roledescription="slide" aria-label="1 of 3">
     <svg class="bslide__icon" viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4c6 5 9 12 9 20l-4 8H19l-4-8c0-8 3-15 9-20z"/><circle cx="24" cy="19" r="4"/><path d="M19 32l-5 6 1 6 6-5M29 32l5 6-1 6-6-5M22 38h4"/></svg>
     <span class="bslide__tag">New · Venture Ready</span>
     <h2 class="bslide__h">Venture Ready — legal support for start-ups raising their first investment</h2>
     <p>Incorporation, shareholders’ agreement, review of the investment or convertible loan agreement, and admission of the investor.</p>
     <a class="link-arrow" href="practice-areas/venture-ready.html">See the package</a>
    </article>
    <article class="bslide" aria-roledescription="slide" aria-label="2 of 3">
     <svg class="bslide__icon" viewBox="0 0 48 48" aria-hidden="true"><path d="M10 6h20l8 8v28H10z"/><path d="M30 6v8h8"/><path d="M16 22h16M16 28h16M16 34h10"/></svg>
     <span class="bslide__tag">News · December 2026</span>
     <h2 class="bslide__h">Changes to Bulgaria’s Single Permit for residence and work</h2>
     <p>New decision deadlines, change of employer and rules on unemployment following State Gazette No. 108/2026.</p>
     <a class="link-arrow" href="insights/single-permit-bulgaria-2026-amendments.html">Read the update</a>
    </article>
    <article class="bslide" aria-roledescription="slide" aria-label="3 of 3">
     <svg class="bslide__icon" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="19"/><path d="M24 5c-6 6-6 32 0 38M24 5c6 6 6 32 0 38M6 18h36M6 30h36"/><circle cx="36" cy="36" r="7" class="fill"/><path d="M33.5 36l2 2 3.5-4" /></svg>
     <span class="bslide__tag">Trade marks</span>
     <h2 class="bslide__h">Trade mark registration — in Bulgaria, the EU and worldwide</h2>
     <p>Searches, filing and protection at national, EU and international level (Madrid System).</p>
     <a class="link-arrow" href="practice-areas/trade-mark-registration-bulgaria.html">Learn more</a>
    </article>
   </div>
   <div class="bnr__nav">
    <div class="bnr__dots" role="group" aria-label="Choose a slide">
     <button type="button" aria-label="Slide 1" aria-current="true"></button><button type="button" aria-label="Slide 2"></button><button type="button" aria-label="Slide 3"></button>
    </div>
    <div class="bnr__progress" aria-hidden="true"><span></span></div>
   </div>
  </div>
 </div>
</section>

<section class="vr-promo"><div class="wrap vr-promo__in reveal">
 <div class="vr-promo__copy"><span class="eyebrow">Start-up package</span><h2>Venture Ready</h2><p>Legal support for founders raising their first investment, from incorporating the company to registering the investor as a shareholder. A fixed fee, agreed in advance.</p>
 <div class="hero__cta"><a class="btn" href="practice-areas/venture-ready.html">See the package</a><a class="btn btn--ghost" href="contact.html">Request a consultation</a></div></div>
 <ol class="vr-promo__steps"><li><span>1</span>Incorporation</li><li><span>2</span>Shareholders' agreement</li><li><span>3</span>Investment or convertible loan agreement</li><li><span>4</span>Admission of the investor as a shareholder</li></ol>
</div></section>

<section class="section section--slate"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">How we work</span><h2>A clear process from the first conversation to the result</h2></div>
 <ol class="steps"><li class="step reveal"><h3>Consultation</h3><p>We listen, clarify your goals and circumstances and outline the options.</p></li><li class="step reveal"><h3>Analysis</h3><p>We review the documents and applicable law and identify the risks.</p></li><li class="step reveal"><h3>Solution</h3><p>We propose a concrete plan with clear timelines and a fee agreed in advance.</p></li><li class="step reveal"><h3>Support</h3><p>We execute, represent you and remain available after completion.</p></li></ol>
</div></section>

<section class="section latest">
 <div class="wrap">
  <div class="sec-row reveal"><div><span class="eyebrow">Insights</span><h2>Latest news and articles</h2></div>
   <div class="latest__ctl"><button type="button" data-lp aria-label="Previous"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button><button type="button" data-ln aria-label="Next"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button></div></div>
  <div class="latest__track" tabindex="0" aria-label="Latest insights">
{LATEST_ITEMS}
  </div>
 </div>
</section>

""",
 },
}
