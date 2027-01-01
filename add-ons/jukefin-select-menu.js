// Jukefin add-on: themed select menus for Firefox and other non-Chromium browsers ("JavaScript Injector" plugin)
// Chrome, Edge and other Chromium browsers do not need this, jukefin.css does it on its own there.
(() => {
  if (window.__jukefinMenu || CSS.supports('appearance', 'base-select') || !HTMLElement.prototype.showPopover) return;
  window.__jukefinMenu = true;
  let menu = null, select = null, typed = '', typedAt = 0;

  // Only plain select fields with mouse/keyboard. Phones and TVs keep their own picker.
  // Only while Jukefin is loaded, because users of the Theme Switcher plugin may have picked another theme.
  const active = () => getComputedStyle(document.documentElement).getPropertyValue('--juk-font') !== '';
  const usable = el => el instanceof HTMLSelectElement && !el.disabled && !el.multiple && el.size <= 1
    && matchMedia('(pointer: fine)').matches && !document.documentElement.classList.contains('layout-tv') && active();
  const rows = () => [...menu.querySelectorAll('button:not(:disabled)')];

  function close(refocus) {
    if (!menu) return;
    const s = select;
    menu.remove(); menu = select = null;
    if (refocus && s.isConnected) s.focus({ preventScroll: true });
  }

  function pick(index) {
    const s = select, changed = s.selectedIndex !== index;
    s.selectedIndex = index;
    close(true);
    if (changed) for (const type of ['input', 'change']) s.dispatchEvent(new Event(type, { bubbles: true }));
  }

  function open(s) {
    close(); select = s;
    menu = document.createElement('div');
    menu.className = 'juk-menu'; menu.popover = 'manual'; menu.setAttribute('role', 'listbox');
    let group = null;
    [...s.options].forEach((o, i) => {
      const g = o.parentElement instanceof HTMLOptGroupElement ? o.parentElement : null;
      if (g !== group && (group = g)) menu.append(Object.assign(document.createElement('div'), { className: 'juk-menu-group', textContent: g.label }));
      if (o.hidden) return;
      const b = Object.assign(document.createElement('button'), { type: 'button', textContent: o.label || o.text, disabled: o.disabled || !!g?.disabled });
      b.setAttribute('role', 'option'); b.setAttribute('aria-selected', i === s.selectedIndex);
      b.addEventListener('click', () => pick(i));
      b.addEventListener('pointermove', () => b.focus({ preventScroll: true }));
      menu.append(b);
    });
    document.body.append(menu); menu.showPopover();

    // Below the field, or above it if there is not enough room
    const r = s.getBoundingClientRect(), gap = 4, below = innerHeight - r.bottom - 2 * gap, above = r.top - 2 * gap;
    const up = menu.offsetHeight > below && above > below;
    menu.style.minWidth = Math.max(r.width, 220) + 'px';
    menu.style.maxHeight = Math.min(440, up ? above : below) + 'px';
    menu.style.left = Math.max(gap, Math.min(r.left, innerWidth - menu.offsetWidth - gap)) + 'px';
    menu.style.top = (up ? r.top - gap - menu.offsetHeight : r.bottom + gap) + 'px';
    const current = menu.querySelector('[aria-selected="true"]') || rows()[0];
    current?.focus({ preventScroll: true }); current?.scrollIntoView({ block: 'nearest' });
  }

  const stop = e => { e.preventDefault(); e.stopImmediatePropagation(); };

  addEventListener('mousedown', e => {
    if (menu && !menu.contains(e.target)) {
      const same = e.target === select;
      close(same);
      if (same) return stop(e);
    }
    if (e.button === 0 && usable(e.target)) { stop(e); open(e.target); }
  }, true);

  addEventListener('keydown', e => {
    if (!menu) {
      if (usable(e.target) && !e.ctrlKey && !e.metaKey && [' ', 'Enter', 'ArrowDown', 'ArrowUp'].includes(e.key)) { stop(e); open(e.target); }
      return;
    }
    const list = rows(), at = list.indexOf(document.activeElement);
    const go = i => list[Math.max(0, Math.min(list.length - 1, i))]?.focus();
    if (e.key === 'ArrowDown') go(at + 1);
    else if (e.key === 'ArrowUp') go(at - 1);
    else if (e.key === 'PageDown') go(at + 8);
    else if (e.key === 'PageUp') go(at - 8);
    else if (e.key === 'Home') go(0);
    else if (e.key === 'End') go(list.length - 1);
    else if (e.key === 'Enter' || e.key === ' ') list[at]?.click();
    else if (e.key === 'Escape' || e.key === 'Tab') close(true);
    else if (e.key.length === 1 && !e.ctrlKey && !e.metaKey) {
      typed = (Date.now() - typedAt < 700 ? typed : '') + e.key.toLowerCase(); typedAt = Date.now();
      list.find(b => b.textContent.trim().toLowerCase().startsWith(typed))?.focus();
    } else return;
    stop(e);
  }, true);

  addEventListener('scroll', e => { if (menu && !menu.contains(e.target)) close(); }, true);
  addEventListener('resize', () => close());
  addEventListener('blur', e => { if (e.target === window) close(); });
  addEventListener('hashchange', () => close());
})();
