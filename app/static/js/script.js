document.addEventListener('DOMContentLoaded', () => {
  const searchToggle = document.querySelector('[data-search-toggle]');
  const searchPanel = document.querySelector('[data-search-panel]');
  const searchInput = document.querySelector('[data-search-input]');

  if (searchToggle && searchPanel) {
    searchToggle.addEventListener('click', () => {
      const open = searchPanel.classList.toggle('open');
      searchToggle.setAttribute('aria-expanded', String(open));
      if (open && searchInput) searchInput.focus();
    });
  }

  document.querySelectorAll('[data-current-year]').forEach(el => {
    el.textContent = new Date().getFullYear();
  });

  const breakingTrack = document.querySelector('[data-breaking-track]');
  if (breakingTrack && window.matchMedia('(prefers-reduced-motion: no-preference)').matches) {
    let offset = 0;
    setInterval(() => {
      const max = Math.max(0, breakingTrack.scrollWidth - breakingTrack.parentElement.clientWidth);
      offset = offset >= max ? 0 : Math.min(max, offset + 220);
      breakingTrack.style.transform = `translateX(-${offset}px)`;
    }, 3800);
  }
});
