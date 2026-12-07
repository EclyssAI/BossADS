// Entradas suaves no scroll. O estado final é o conteúdo completo:
// sem JS, sem IntersectionObserver ou com movimento reduzido, nada fica escondido.
(() => {
  if (!('IntersectionObserver' in window) || !window.matchMedia) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const els = document.querySelectorAll('.timeline, .photo, .ba-card, .sheets details');
  document.documentElement.classList.add('js-motion');
  const io = new IntersectionObserver(entries => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      e.target.classList.add('in');
      io.unobserve(e.target);
    }
  }, {threshold: 0.12, rootMargin: '0px 0px -5% 0px'});
  els.forEach(x => { x.classList.add('will'); io.observe(x); });
  window.addEventListener('beforeprint', () => els.forEach(x => x.classList.add('in')));
})();
