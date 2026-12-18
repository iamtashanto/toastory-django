import { ui } from './toastory.js';

for (const payload of document.querySelectorAll('[data-toastory-feedback], #toastory-django-feedback')) {
  const items = JSON.parse(payload.textContent || '[]');
  for (const item of items) {
    if (item.kind === 'toast') {
      ui.toast(item.title, item.options);
    } else if (['alert', 'confirm', 'prompt'].includes(item.kind)) {
      void ui[item.kind](item.options).then((value) => {
        document.dispatchEvent(new CustomEvent('toastory:result', { detail: { kind: item.kind, value } }));
      });
    }
  }
  payload.remove();
}
window.toastory = ui;
document.dispatchEvent(new CustomEvent('toastory:ready', { detail: ui }));
