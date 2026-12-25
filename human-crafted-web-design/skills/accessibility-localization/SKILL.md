---
name: accessibility-localization
description: Review and implement inclusive semantics, keyboard operation, screen-reader labels, WCAG-informed contrast, reduced motion, zoom and localization/RTL.
---
# Accessibility and Localization

1. Use native semantic HTML before custom ARIA widgets.
2. Check landmarks, headings, labels, names, errors, announcements, keyboard paths, focus visibility/order/restoration and dialog behavior.
3. Review contrast, touch targets, zoom/reflow, non-hover alternatives and meaningful alt text.
4. Respect `prefers-reduced-motion` and provide equivalent content when motion is off.
5. Set correct language and direction; use logical CSS properties.
6. Test Arabic shaping, bidi text, Latin IDs/URLs, punctuation, numerals, currency, dates and long translated strings when relevant.
7. Use WCAG 2.2 and WAI-ARIA APG as references; report severity, evidence and remediation.
8. Distinguish automated scans from manual keyboard and assistive-technology testing.