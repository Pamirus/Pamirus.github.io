// Light or dark: the system's, until the button in the menu is used. Runs in <head>, before anything is drawn.
{
  const KEY = 'pamirus.theme', root = document.documentElement, system = matchMedia('(prefers-color-scheme: dark)');
  const kept = () => { try { const t = localStorage.getItem(KEY); return t === 'light' || t === 'dark' ? t : null; } catch { return null; } };
  const keep = theme => { try { if (theme) localStorage.setItem(KEY, theme); else localStorage.removeItem(KEY); } catch { /* This page only. */ } };
  const paint = () => { const it = document.querySelector('meta[name=theme-color]'); if (it) it.content = it.dataset[root.dataset.theme ?? (system.matches ? 'dark' : 'light')]; };
  const apply = theme => {
    if (theme) root.dataset.theme = theme; else delete root.dataset.theme;
    // A picture with a dark version follows the choice as well.
    for (const s of document.querySelectorAll('source[data-dark]')) s.media = theme ? (theme === 'dark' ? 'all' : 'not all') : '(prefers-color-scheme: dark)';
    paint();
  };
  apply(kept());
  system.addEventListener('change', paint);
  document.addEventListener('DOMContentLoaded', () => apply(root.dataset.theme));
  addEventListener('pageshow', e => { if (e.persisted) apply(kept()); });
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) apply(kept()); });
  document.addEventListener('click', e => {
    if (!e.target.closest?.('.theme')) return;
    const now = root.dataset.theme ?? (system.matches ? 'dark' : 'light'), next = now === 'dark' ? 'light' : 'dark';
    // Back to what the system says: nothing to remember.
    const choice = next === (system.matches ? 'dark' : 'light') ? null : next;
    keep(choice); apply(choice);
  });
}
