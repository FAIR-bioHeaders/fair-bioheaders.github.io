// The Dimensions widget's count-only label omits its always-visible legend.
document.querySelectorAll('.__dimensions_badge_embed__').forEach(function (badge) {
  const labels = new WeakMap();
  function updateLabels() {
    badge.querySelectorAll('a.__dimensions_Link[aria-label]').forEach(function (link) {
      const current = link.getAttribute('aria-label');
      const previous = labels.get(link);
      const original = previous && current === previous.corrected ? previous.original : current;
      const text = link.textContent.replace(/\s+/g, ' ').trim();
      const corrected = text && !original.toLowerCase().includes(text.toLowerCase())
        ? text + ' ' + original : original;
      labels.set(link, { original, corrected });
      if (current !== corrected) link.setAttribute('aria-label', corrected);
    });
  }
  new MutationObserver(updateLabels).observe(badge, {
    subtree: true, childList: true, characterData: true,
    attributes: true, attributeFilter: ['aria-label']
  });
  updateLabels();
});
