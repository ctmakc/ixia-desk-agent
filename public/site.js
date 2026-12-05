// Sticky "Try the demo" button on phones: shown once the reader is past the first screen.
(() => {
  const b = document.querySelector('.sticky-cta'); if (!b) return;
  const on = () => b.classList.toggle('on', scrollY > innerHeight * 0.6);
  addEventListener('scroll', on, { passive: true }); on();
})();
