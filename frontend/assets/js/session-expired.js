export function handleUnauthorized(status) {
  if (status === 401) window.location.href = '/frontend/public/login.html';
}
