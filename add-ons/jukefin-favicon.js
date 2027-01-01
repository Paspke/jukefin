// Jukefin add-on: a browser icon in the colour of the active accent ("JavaScript Injector" plugin)
// It follows when the accent or the theme changes. Without Jukefin, Jellyfin's own icon comes back.
(() => {
  if (window.__jukefinFavicon) return;
  window.__jukefinFavicon = true;
  const SELECTOR = 'link[rel~="icon"], link[rel="apple-touch-icon"]';
  const original = [...document.querySelectorAll(SELECTOR)];
  let current = '', timer = 0;

  // A probe reads the real colour, whatever the accent or the light/dark setting is
  const colour = name => {
    const probe = document.createElement('i');
    probe.style.cssText = `display:none;color:var(${name})`;
    document.documentElement.append(probe);
    const value = getComputedStyle(probe).color;
    probe.remove();
    return value;
  };

  function apply() {
    timer = 0;
    // Jellyfin loads no theme in the admin area, the icon stays as it is there
    if (/^#!?\/(dashboard|metadata|configurationpage|wizard)/.test(location.hash)) return;
    const shape = getComputedStyle(document.documentElement).getPropertyValue('--juk-icon-shape').trim().replace(/^["']|["']$/g, '');
    const fill = shape && colour('--juk-accent');
    const key = shape && fill;
    if (key === current) return;
    current = key;
    document.querySelectorAll(SELECTOR).forEach(l => l.remove());
    if (!shape) return document.head.append(...original);
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="24" fill="#121212"/><path fill="${fill}" d="${shape}"/></svg>`;
    document.head.append(Object.assign(document.createElement('link'), { rel: 'icon', type: 'image/svg+xml', href: 'data:image/svg+xml,' + encodeURIComponent(svg) }));
  }
  const later = () => { timer ||= setTimeout(apply, 150); };

  // A theme arrives as a stylesheet link or as a style element, an accent as an attribute of <html>
  const isStyle = n => n.nodeType === 1 && (n.matches('style, link[rel~="stylesheet"]') || n.querySelector('style'));
  new MutationObserver(list => {
    if (list.some(m => m.target.nodeName === 'STYLE' || [...m.addedNodes, ...m.removedNodes].some(isStyle))) later();
  }).observe(document.body, { childList: true, subtree: true });
  new MutationObserver(later).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', later);
  document.addEventListener('load', e => { if (['LINK', 'STYLE'].includes(e.target.nodeName)) later(); }, true);
  addEventListener('hashchange', later);
  apply();
})();
