import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const theme of ['light', 'dark']) test(`the diagrams load, fit and are described in the ${theme} theme`, async ({ page }) => {
  await page.addInitScript(theme => localStorage.setItem('fhr-theme', theme), theme);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/how-it-works/'); await page.evaluate(() => document.fonts.ready);
  const images = page.locator('#main img[src^="/images/architecture/"]');
  await expect(images).toHaveCount(4);
  for (const image of await images.all()) {
    await image.scrollIntoViewIfNeeded();
    await expect.poll(() => image.evaluate(i => i.complete && i.naturalWidth)).toBe(1568);
    // The declared size is the real one, and the image keeps its shape.
    const shape = await image.evaluate(i => ({ declared: [i.getAttribute('width'), i.getAttribute('height')].join('x'), real: [i.naturalWidth, i.naturalHeight].join('x'), drawn: i.clientWidth / i.clientHeight, wanted: i.naturalWidth / i.naturalHeight, alt: i.alt.length }));
    expect(shape.declared).toBe(shape.real);
    expect(Math.abs(shape.drawn / shape.wanted - 1)).toBeLessThan(0.02);
    expect(shape.alt).toBeGreaterThan(80);
  }
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)).toBe(true);
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
});
