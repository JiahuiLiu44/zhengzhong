/* Move the existing links only on phones; desktop keeps its original navigation. */
(() => {
  const root = document.documentElement;
  const nav = document.getElementById('nav');
  const wrap = nav?.querySelector('.nav-wrap');
  const quote = nav?.querySelector('.quote-nav');
  const language = nav?.querySelector('.zz-language-switch');
  const footerBottom = document.querySelector('footer .footer-bot');
  if (!wrap || !quote || !language || !footerBottom) return;

  const english = language.querySelector('[data-language-link="en"] .zz-language-text');
  const shortLabel = english?.textContent;
  const media = matchMedia('(max-width:767px)');
  let homes;
  function measure() {
    if (homes) root.style.setProperty('--zz-mobile-nav-height', Math.ceil(nav.getBoundingClientRect().height) + 'px');
  }
  function update() {
    if (media.matches && !homes) {
      homes = [quote, language].map(link => {
        const marker = document.createComment('mobile-nav');
        link.before(marker);
        return {link, marker};
      });
      wrap.append(quote);
      footerBottom.before(language);
      if (english) english.textContent = 'English';
      root.classList.add('zz-mobile-nav-ready');
      measure();
    } else if (!media.matches && homes) {
      for (const {link, marker} of homes) marker.replaceWith(link);
      if (english) english.textContent = shortLabel;
      homes = null;
      root.classList.remove('zz-mobile-nav-ready');
      root.style.removeProperty('--zz-mobile-nav-height');
    }
  }
  if (media.addEventListener) media.addEventListener('change', update);
  else media.addListener(update);
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(wrap);
  else window.addEventListener('resize', measure, {passive:true});
  update();
})();
