export function onEscape(handler) {
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') handler(e); });
}
