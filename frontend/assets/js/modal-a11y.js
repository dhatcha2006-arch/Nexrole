export function openAccessibleModal(el) {
  if (!el) return;
  el.setAttribute('aria-hidden', 'false');
}
