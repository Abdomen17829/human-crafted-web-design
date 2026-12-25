---
name: browser-qa-review
description: Test real website behavior across browsers, viewports, keyboard, motion preferences, localization, visual quality and failure states.
---
# Browser QA and Review

1. Confirm build/dev command and enumerate real routes and major flows.
2. Test desktop, tablet and phone layouts at realistic viewport widths.
3. Exercise all visible links, forms, buttons, menus, tabs, filters and primary tasks.
4. Check keyboard operation, focus order/visibility, dialogs, zoom and touch behavior.
5. Test reduced motion, loading/empty/error/offline states, RTL where relevant, broken media and navigation.
6. Inspect console/runtime errors and run relevant lint/build/test/audit commands.
7. Record reproducible evidence: route, viewport, steps, expected vs actual and severity.
8. Separate passed, failed, not tested and blocked. Do not claim browser tests or Lighthouse numbers that were not run.