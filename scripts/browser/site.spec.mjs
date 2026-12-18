import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import { focusFirstLink, prepareClipboard, copiedText } from './engine-helpers.mjs';

// Representative pages: home (h-cards, theme), publications (cite controls),
// resources (repo references + citations).
const PAGES = ['/', '/publications/', '/guide/', '/resources/', '/table-builder/', '/metadata-viewer/',
  '/specifications/', '/specifications/fhr/', '/specifications/fht/', '/specifications/fhp/',
  '/specifications/fhgff3/', '/specifications/fhgm/', '/mappings/',
  '/tools/', '/tools/r/', '/tools/javascript/', '/tools/java/', '/tools/julia/'];

// Inspect settled layouts, not the intro animation or a fallback-font frame.
test.beforeEach(async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
});

async function openPage(page, path) {
  await page.goto(path);
  await page.evaluate(async () => {
    await document.fonts.load('400 16px "Public Sans"');
    await document.fonts.ready;
  });
}


// Emulate the color scheme before navigation so theme.js picks it up, and
// reduce motion so transitions are not sampled mid-animation.
async function withTheme(page, value) {
  await page.emulateMedia({ colorScheme: value, reducedMotion: 'reduce' });
}

test.describe('layout and motion', () => {
  for (const path of PAGES) {
    test(`no horizontal overflow on ${path}`, async ({ page }) => {
      await openPage(page, path);
      const overflow = await page.evaluate(() =>
        document.documentElement.scrollWidth - document.documentElement.clientWidth);
      expect(overflow).toBeLessThanOrEqual(1);
    });

    test(`article clears the fixed masthead on ${path}`, async ({ page }) => {
      await openPage(page, path);
      const clears = await page.evaluate(() => {
        const masthead = document.querySelector('.masthead');
        const main = document.querySelector('#main');
        if (!masthead || !main) return false;
        return main.getBoundingClientRect().top >= masthead.getBoundingClientRect().bottom - 1;
      });
      expect(clears).toBe(true);
    });
  }

  test('reduced motion disables the intro animation', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await openPage(page, '/');
    const duration = await page.evaluate(() => getComputedStyle(document.querySelector('#main')).animationDuration);
    expect(duration === '0.001ms' || parseFloat(duration) < 0.01).toBe(true);
  });
});

test.describe('keyboard and theme', () => {
  test('skip link focuses the main landmark', async ({ page, browserName }) => {
    await openPage(page, '/');
    // WebKit's platform default keeps links out of the sequential Tab order
    // entirely (engine-helpers.mjs), so the keyboard path is asserted where
    // Tab reaches links and the activation contract is asserted everywhere.
    await focusFirstLink(page, browserName, '.skip-link');
    await expect(page.locator('.skip-link')).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page.locator('#main')).toBeFocused();
  });

  test('overflow menu opens, closes on Escape, and reports aria-expanded', async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 800 });
    await openPage(page, '/');
    const toggle = page.locator('.nav-toggle');
    await toggle.click();
    await expect(toggle).toHaveAttribute('aria-expanded', 'true');
    await page.keyboard.press('Escape');
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');
  });

  test('theme toggle persists across reloads', async ({ page }) => {
    await withTheme(page, 'light');
    await openPage(page, '/');
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
    await page.locator('#theme-toggle').click();
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
    await page.reload();
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  });

  test('no console errors on load', async ({ page }) => {
    test.setTimeout(60000);
    const errors = [];
    // WebKit has emitted the scheme with variable spacing/slashes (for example
    // "https: /metrics-api..."), so tolerate that exact known message form.
    const ignoredDimensionsCors = (text) =>
      /^XMLHttpRequest cannot load https:\s*\/{0,2}metrics-api\.dimensions\.ai\/doi\/10\.1093\/bib\/bbae122 due to access control checks\.$/.test(text) ||
      /^XMLHttpRequest cannot load http:\s*\/{0,2}127\.0\.0\.1:4000\/doi\/10\.1093\/bib\/bbae122 due to access control checks\.$/.test(text);
    page.on('console', (message) => {
      if (message.type() === 'error') {
        const text = message.text();
        if (!ignoredDimensionsCors(text)) errors.push(text);
      }
    });
    page.on('pageerror', (error) => {
      const text = String(error);
      if (!ignoredDimensionsCors(text)) errors.push(text);
    });
    for (const path of PAGES) {
      await openPage(page, path);
    }
    expect(errors).toEqual([]);
  });

  test('Dimensions console CORS allowlist stays narrow', async ({ page }) => {
    const errors = [];
    const pageerrors = [];
    const ignoredDimensionsConsoleCors = (text) =>
      /^XMLHttpRequest cannot load https:\s*\/{0,2}metrics-api\.dimensions\.ai\/doi\/10\.1093\/bib\/bbae122 due to access control checks\.$/.test(text) ||
      /^XMLHttpRequest cannot load http:\s*\/{0,2}127\.0\.0\.1:4000\/doi\/10\.1093\/bib\/bbae122 due to access control checks\.$/.test(text);
    page.on('console', (message) => {
      if (message.type() === 'error') {
        const text = message.text();
        if (!ignoredDimensionsConsoleCors(text)) errors.push(text);
      }
    });
    page.on('pageerror', (error) => pageerrors.push(String(error)));

    await openPage(page, '/');
    await page.evaluate(() => {
      console.error('TypeError rendering https://metrics-api.dimensions.ai/doi/10.1093/bib/bbae122');
      console.error('XMLHttpRequest cannot load http://evil.example/doi/10.1093/bib/bbae122 due to access control checks.');
      console.error('XMLHttpRequest cannot load https://metrics-api.dimensions.ai/doi/10.1093/bib/bbae122 due to access control checks.');
      console.error('XMLHttpRequest cannot load http://127.0.0.1:4000/doi/10.1093/bib/bbae122 due to access control checks.');
      setTimeout(() => { throw new Error('TypeError rendering https://metrics-api.dimensions.ai/doi/10.1093/bib/bbae122'); }, 0);
    });
    await page.waitForTimeout(200);

    expect(errors).toEqual([
      'TypeError rendering https://metrics-api.dimensions.ai/doi/10.1093/bib/bbae122',
      'XMLHttpRequest cannot load http://evil.example/doi/10.1093/bib/bbae122 due to access control checks.',
    ]);
    expect(pageerrors.some((text) => text.includes('TypeError rendering https://metrics-api.dimensions.ai/doi/10.1093/bib/bbae122'))).toBe(true);
  });
});

test.describe('citation controls', () => {
  test('Cite reveals BibTeX and Copy updates the button', async ({ page, context, browserName }) => {
    await prepareClipboard(page, context, browserName);
    await openPage(page, '/resources/');
    const reference = page.locator('#Wright2024');
    await reference.locator('.cite-button').click();
    const output = reference.locator('.cite-output');
    await expect(output).toBeVisible();
    await expect(output).toContainText('@article{Wright2024,');
    await reference.locator('.cite-copy').click();
    await expect(reference.locator('.cite-copy')).toHaveText('Copied');
    expect(await copiedText(page, browserName)).toContain('@article{Wright2024,');
  });

  test('Copy falls back when the Clipboard API rejects', async ({ page }) => {
    await page.addInitScript(() => {
      Object.defineProperty(navigator, 'clipboard', {
        configurable: true,
        value: { writeText: () => Promise.reject(new Error('clipboard unavailable')) }
      });
      document.execCommand = () => true;
    });
    await openPage(page, '/resources/');
    const reference = page.locator('#Wright2024');
    await reference.locator('.cite-button').click();
    await reference.locator('.cite-copy').click();
    await expect(reference.locator('.cite-copy')).toHaveText('Copied');
  });

  test('Copy reports failure when the Clipboard API and fallback fail', async ({ page }) => {
    await page.addInitScript(() => {
      Object.defineProperty(navigator, 'clipboard', {
        configurable: true,
        value: undefined
      });
      document.execCommand = () => false;
    });
    await openPage(page, '/resources/');
    const reference = page.locator('#Wright2024');
    await reference.locator('.cite-button').click();
    await reference.locator('.cite-copy').click();
    await expect(reference.locator('.cite-copy')).toHaveText('Copy failed');
  });
});

test.describe('accessibility', () => {
  // axe-core's in-page analysis is the slowest step of the suite on Firefox
  // (the 2026-11-19 final matrix had three /specifications/ scans exceed the
  // 30 s default under four-worker contention — timeouts, not violations:
  // every scan that completed reported zero violations on all engines).
  for (const path of PAGES) {
    for (const value of ['light', 'dark']) {
      test(`axe passes on ${path} (${value})`, async ({ page }) => {
        test.setTimeout(120000);
        await withTheme(page, value);
        await openPage(page, path);
        // The existing ready handler makes code scrollers keyboard reachable.
        await page.waitForFunction(() => [...document.querySelectorAll(".highlight pre")]
          .every(pre => pre.tabIndex >= 0));
        await page.waitForFunction(() => {
          function visibleText(node) {
            if (!node) return '';
            if (node.nodeType === 3) return node.textContent || '';
            if (node.nodeType !== 1) return '';
            const style = window.getComputedStyle(node);
            if (style.display === 'none' || style.visibility === 'hidden' || node.getAttribute('aria-hidden') === 'true') return '';
            let text = '';
            for (const child of node.childNodes) text += visibleText(child);
            return text;
          }
          const links = document.querySelectorAll('a.__dimensions_Link');
          if (!links.length) return !document.querySelector('.__dimensions_badge_embed__');
          // The vendor reveals the link only once its own stylesheet applies;
          // wait for the rendered (visible) state, not a hidden placeholder,
          // so axe never scans the un-normalized vendor accessible name.
          return Array.from(links).every((link) => {
            const visible = visibleText(link).replace(/\s+/g, ' ').trim();
            const label = link.getAttribute('aria-label') || '';
            return visible.length > 0 && label === visible;
          });
        }, undefined, { timeout: 15000 });
        const results = await new AxeBuilder({ page }).analyze();
        expect(results.violations).toEqual([]);
      });
    }
  }
});

// These source-build guides must not silently become registry/released-type claims.
for (const [language, { revision, boundary }] of Object.entries({
  r: {
    revision: 'e458dd660bed6cfbbba6080df95b4bd5f3cfc6a3',
    boundary: 'not support for the subsequently published'
  },
  javascript: {
    revision: 'e5b52cb6ff78720d6c5b743d266c5a9ad4720468',
    boundary: 'Native FHGM is not implemented at this revision'
  },
  java: {
    revision: '379facafef1356e42d6a1e567453db648a1287ab',
    boundary: 'not support for the subsequently published'
  },
  julia: {
    revision: 'd5aa9a5f82d744178dfa1ddeb6ede2bc0925a606',
    boundary: 'not support for the subsequently published'
  }
})) {
  test(`source support boundaries on /tools/${language}/`, async ({ page }) => {
    await openPage(page, `/tools/${language}/`);
    const content = page.locator('.page__content');
    await expect(content).toContainText(revision);
    await expect(content).toContainText(boundary);
    await expect(content.locator('a[href="/tools/"]')).toBeVisible();
    await expect(content.locator('a[href="/metadata-viewer/"]')).toBeVisible();
  });
}

test('the Java guide documents active development, archival lineage, and unpublished Maven artifacts', async ({ page }) => {
  await openPage(page, '/tools/java/');
  const content = page.locator('.page__content');
  await expect(content).toContainText('Active development');
  await expect(content).toContainText('reactivated');
  await expect(content).toContainText('archival-2026-11');
  await expect(content).toContainText('10.5281/zenodo.24943920');
  await expect(content).toContainText('Maven Central');
  await expect(content).toContainText('enableSharedEngine(true)');
  await expect(content).toContainText('--shared-engine');
  await expect(content).not.toContainText('no longer actively developed or supported');
});

test.describe('Dimensions citation badge', () => {
  const BADGE_PAGES = [
    '/publications/',
    '/publication/2024-05-31-FAIR-Header-Reference-genome--a-TRUSTworthy-standard-number1',
    '/resources/',
  ];

  for (const path of BADGE_PAGES) {
    test(`renders one accessible badge and one loader on ${path}`, async ({ page }) => {
      await openPage(page, path);
      await expect(page.locator('script[src="https://badge.dimensions.ai/static/ai/badge.js"]')).toHaveCount(1);
      await expect(page.locator('.__dimensions_badge_embed__')).toHaveCount(1);
      const link = page.locator('a.__dimensions_Link').first();
      await expect(link).toBeVisible({ timeout: 15000 });
      await page.waitForFunction(() => {
        function visibleText(node) {
          if (!node) return '';
          if (node.nodeType === 3) return node.textContent || '';
          if (node.nodeType !== 1) return '';
          const style = window.getComputedStyle(node);
          if (style.display === 'none' || style.visibility === 'hidden' || node.getAttribute('aria-hidden') === 'true') return '';
          let text = '';
          for (const child of node.childNodes) text += visibleText(child);
          return text;
        }
        const link = document.querySelector('a.__dimensions_Link');
        if (!link) return false;
        const visible = visibleText(link).replace(/\s+/g, ' ').trim();
        const label = link.getAttribute('aria-label') || '';
        return visible.length > 0 && label === visible;
      }, undefined, { timeout: 15000 });
      const accessible = await link.evaluate((el) => {
        function visibleText(node) {
          if (!node) return '';
          if (node.nodeType === 3) return node.textContent || '';
          if (node.nodeType !== 1) return '';
          const style = window.getComputedStyle(node);
          if (style.display === 'none' || style.visibility === 'hidden' || node.getAttribute('aria-hidden') === 'true') return '';
          let text = '';
          for (const child of node.childNodes) text += visibleText(child);
          return text;
        }
        return {
          visible: visibleText(el).replace(/\s+/g, ' ').trim(),
          label: el.getAttribute('aria-label') || '',
        };
      });
      expect(accessible.visible.length).toBeGreaterThan(0);
      expect(accessible.label).toBe(accessible.visible);
    });
  }

  test('normalizes vendor badge accessible name after async widget installation', async ({ page }) => {
    await page.route('https://badge.dimensions.ai/**', async (route) => {
      const url = route.request().url();
      if (url.endsWith('/static/ai/badge.js')) {
        return route.fulfill({
          contentType: 'application/javascript',
          body: `(() => {
            const host = document.querySelector('.__dimensions_badge_embed__');
            if (!host) return;
            const a = document.createElement('a');
            a.className = '__dimensions_Link';
            a.href = 'https://badge.dimensions.ai/details/doi/10.1093/bib/bbae122';
            a.setAttribute('aria-label', '5 total citations on Dimensions.');
            a.textContent = '5 Total citations 5 Recent citations n/a Field Citation Ratio n/a Relative Citation Ratio';
            host.appendChild(a);
            setTimeout(() => {
              a.setAttribute('aria-label', '5 total citations on Dimensions.');
              a.dataset.vendorReset = 'done';
            }, 50);
          })();`,
        });
      }
      if (url.endsWith('/config.json')) return route.fulfill({ contentType: 'application/json', body: '{}' });
      if (url.endsWith('/badge.css')) return route.fulfill({ contentType: 'text/css', body: '' });
      return route.fulfill({ status: 204, body: '' });
    });
    await page.route('https://metrics-api.dimensions.ai/**', async (route) => {
      await route.fulfill({ contentType: 'application/json', body: '{"total":5}' });
    });

    await openPage(page, '/publications/');
    await expect(page.locator('a.__dimensions_Link')).toHaveAttribute('data-vendor-reset', 'done');
    await page.waitForFunction(() => {
      function visibleText(node) {
        if (!node) return '';
        if (node.nodeType === 3) return node.textContent || '';
        if (node.nodeType !== 1) return '';
        const style = window.getComputedStyle(node);
        if (style.display === 'none' || style.visibility === 'hidden' || node.getAttribute('aria-hidden') === 'true') return '';
        let text = '';
        for (const child of node.childNodes) text += visibleText(child);
        return text;
      }
      const link = document.querySelector('a.__dimensions_Link');
      if (!link) return false;
      const visible = visibleText(link).replace(/\s+/g, ' ').trim();
      const label = link.getAttribute('aria-label') || '';
      return visible.length > 0 && label === visible;
    }, undefined, { timeout: 5000 });
    const accessible = await page.locator('a.__dimensions_Link').first().evaluate((el) => {
      function visibleText(node) {
        if (!node) return '';
        if (node.nodeType === 3) return node.textContent || '';
        if (node.nodeType !== 1) return '';
        const style = window.getComputedStyle(node);
        if (style.display === 'none' || style.visibility === 'hidden' || node.getAttribute('aria-hidden') === 'true') return '';
        let text = '';
        for (const child of node.childNodes) text += visibleText(child);
        return text;
      }
      return {
        visible: visibleText(el).replace(/\s+/g, ' ').trim(),
        label: el.getAttribute('aria-label') || '',
      };
    });
    expect(accessible.label).toBe(accessible.visible);
  });

  // Regression for the Firefox axe failure on main (issue #93): the vendor
  // reveals `a.__dimensions_Link` only when its own stylesheet applies, and its
  // `aria-label` does not contain the rendered visible text. When that
  // stylesheet is slow, every fixed rAF/timeout normalization pass can run while
  // the link is still hidden, so the name must be re-normalized on stylesheet
  // load. The delayed route reproduces that window deterministically.
  test('normalizes the accessible name after a slow vendor stylesheet loads', async ({ page }) => {
    await page.route('**/badge.css', async (route) => {
      await new Promise((resolve) => setTimeout(resolve, 3500));
      await route.continue();
    });
    await openPage(page, '/publications/');
    await page.waitForFunction(() => {
      function visibleText(node) {
        if (!node) return '';
        if (node.nodeType === 3) return node.textContent || '';
        if (node.nodeType !== 1) return '';
        const style = window.getComputedStyle(node);
        if (style.display === 'none' || style.visibility === 'hidden' || node.getAttribute('aria-hidden') === 'true') return '';
        let text = '';
        for (const child of node.childNodes) text += visibleText(child);
        return text;
      }
      const link = document.querySelector('a.__dimensions_Link');
      if (!link) return false;
      const visible = visibleText(link).replace(/\s+/g, ' ').trim();
      const label = link.getAttribute('aria-label') || '';
      return visible.length > 0 && label === visible;
    }, undefined, { timeout: 15000 });
    const accessible = await page.locator('a.__dimensions_Link').first().evaluate((el) => {
      function visibleText(node) {
        if (!node) return '';
        if (node.nodeType === 3) return node.textContent || '';
        if (node.nodeType !== 1) return '';
        const style = window.getComputedStyle(node);
        if (style.display === 'none' || style.visibility === 'hidden' || node.getAttribute('aria-hidden') === 'true') return '';
        let text = '';
        for (const child of node.childNodes) text += visibleText(child);
        return text;
      }
      return {
        visible: visibleText(el).replace(/\s+/g, ' ').trim(),
        label: el.getAttribute('aria-label') || ''
      };
    });
    expect(accessible.visible.length).toBeGreaterThan(0);
    expect(accessible.label).toBe(accessible.visible);
    expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
  });
});
