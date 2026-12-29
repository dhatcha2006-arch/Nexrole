export function createToastElement(message, type = 'info') {
  const el = document.createElement('div');
  el.setAttribute('role', 'status');
  el.className = `toast toast-${type}`;
  el.textContent = message;
  return el;
}
