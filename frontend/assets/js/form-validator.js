export function validateRequired(value) {
  return Boolean(value && String(value).trim().length > 0);
}
