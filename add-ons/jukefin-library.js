// Jukefin add-on: a button that folds "Your Library" into a narrow strip and back ("JavaScript Injector" plugin)
// The choice is kept in this browser. Without Jukefin, on phones and on TVs the button does not show.
(() => {
  if (window.__jukefinLibrary) return;
  window.__jukefinLibrary = true;
  const KEY = 'jukefin-library', root = document.documentElement;
  const button = Object.assign(document.createElement('button'), { type: 'button', className: 'juk-fold', hidden: true });
  const isSmall = () => parseFloat(getComputedStyle(root).getPropertyValue('--juk-library')) < 150;
  const word = () => getComputedStyle(root).getPropertyValue('--juk-w-library').trim().replace(/^["']|["']$/g, '') || 'Library';

  const set = value => { value ? root.setAttribute('data-juk-library', value) : root.removeAttribute('data-juk-library'); };
  const update = () => {
    const open = String(!isSmall()), name = word();
    if (button.getAttribute('aria-expanded') !== open) button.setAttribute('aria-expanded', open);
    if (button.title !== name) { button.title = name; button.setAttribute('aria-label', name); }
  };
  const save = value => { try { value ? localStorage.setItem(KEY, value) : localStorage.removeItem(KEY); } catch { /* private window */ } };

  function toggle() {
    const small = !isSmall();
    // Nothing is stored when the window has this width on its own
    set('');
    const value = isSmall() === small ? '' : small ? 'small' : 'large';
    set(value);
    save(value);
    update();
    dispatchEvent(new Event('resize'));   // rows and banners measure their width again
  }
  button.addEventListener('click', () => {
    if (document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.startViewTransition(toggle);
    else toggle();
  });

  try { set(localStorage.getItem(KEY) || ''); } catch { /* private window */ }
  document.body.append(button);
  update();
  // The theme can arrive later, or change
  let timer = 0;
  const later = () => { timer ||= setTimeout(() => { timer = 0; update(); }, 150); };
  addEventListener('resize', later);
  addEventListener('hashchange', later);
  document.addEventListener('load', e => { if (['LINK', 'STYLE'].includes(e.target.nodeName)) later(); }, true);
  new MutationObserver(later).observe(document.head, { childList: true });
  button.addEventListener('pointerenter', update);
})();
