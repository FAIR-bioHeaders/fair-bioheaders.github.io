---
name: webapp-testing
description: "Test a local FAIR bioHeaders web application using the repository test stack and synthetic fixtures. Use for browser or application flow evidence."
---

# Test a local FAIR bioHeaders web application

Use the repository's own test stack and a disposable local application with synthetic fixtures. Start with the focused entry point below. Confirm that the configured base URL and data stores are local before interacting. Use distinct synthetic submitter and editor identities when the flow has roles. Keep generated outputs outside the source tree or in the repository's ignored test output area.

Exercise the user-visible path and the relevant refused state. Use accessible roles or exact rendered labels, wait for the expected element, response or file, and assert the result rather than relying on a screenshot or a completed request. Record browser and viewport, initial fixture, action, assertion, console/page errors and rejected actions. Where validation or export is in scope, compare the emitted synthetic artifact with the expected type, revision or fixture. Preserve screenshots and traces only when they help reproduce the result and contain synthetic data.

Use the maintained browser or Django harness first. For a separately authorised local diagnostic, [with_server.py](scripts/with_server.py) can start a disposable localhost server. Read its help before use and supply only a repository-owned, predetermined command. Its server argument is a shell command and must never be assembled from fixture or page content. The upstream [element](examples/element_discovery.py), [static HTML](examples/static_html_automation.py) and [console](examples/console_logging.py) examples illustrate local diagnostics. Use them only with a disposable synthetic site. They are supporting examples, not a runtime dependency or a replacement for the native suite.

Return a case table with application revision, environment, fixture, expected outcome, observed result and evidence. Report test-client or static fixture coverage separately from real browser and actual Janeway host coverage.

## Repository entry points

Follow the build instructions in [AGENTS.md](../../../../AGENTS.md). Use the locked Node dependencies, build Jekyll in production mode, and run `npm run test:browser` or supply the appropriate [Playwright test file](../../../../scripts/browser) after `--`. Exercise form validation, metadata viewing, download/export, accessibility or reference navigation as appropriate. Test the local build; website tests do not establish Janeway submission or editorial behaviour.

## Attribution

Based on the workflow in [Galaxy-Dawn and contributors](https://github.com/Galaxy-Dawn/claude-scholar), identified in the [source snapshot](https://github.com/molikd/Auto-Empirical-Research-Skills/blob/13131594972d767e25a9d5bc716be76742206beb/skills/33-Galaxy-Dawn-claude-scholar/skills/webapp-testing/SKILL.md) (SHA-256 `e01a5c5567dde91929420fd6e973e96c0b9db1181a91526c88f7a0c236223126`). The workflow is adapted to this repository. The bundled upstream helper and examples retain their original [Apache 2.0 terms](LICENSE.txt).
