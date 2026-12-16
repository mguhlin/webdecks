(() => {
  'use strict';
  document.querySelectorAll('.demo-player').forEach(player => {
    const video = player.querySelector('video');
    const buttons = [...player.querySelectorAll('[data-demo-time]')];
    if (!video) return;
    buttons.forEach(button => {
      button.addEventListener('keydown', event => {
        if ([' ', 'ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Home', 'End', 'PageUp', 'PageDown'].includes(event.key)) event.stopPropagation();
      });
      button.addEventListener('click', event => {
        event.stopPropagation();
        const time = Number(button.dataset.demoTime);
        const seek = () => { video.currentTime = Math.min(time, Math.max(0, video.duration - 0.1)); };
        if (video.readyState >= 1) seek();
        else video.addEventListener('loadedmetadata', seek, { once: true });
        video.play().catch(() => { /* Native controls remain available if playback is blocked. */ });
      });
    });
    video.addEventListener('timeupdate', () => {
      const current = buttons.filter(button => Number(button.dataset.demoTime) <= video.currentTime).at(-1);
      buttons.forEach(button => {
        if (button === current) button.setAttribute('aria-current', 'step');
        else button.removeAttribute('aria-current');
      });
    });
  });
})();
