# UX Pattern Library

Select patterns by user intent. Do not use every pattern on every project.

## Screen architecture

| Product type | Primary information architecture | Critical states |
|---|---|---|
| Marketing / landing | value → evidence → how it works → offer → action | CTA, pricing, FAQ |
| SaaS dashboard | overview → workspace nav → filters → data/detail → action | loading, empty, error, stale, permission |
| E-commerce | search/category → list → product → variant → cart → checkout | stock, variant, cart empty, validation, payment |
| Portfolio / studio | selected work → case study → process → contact | not found, image loading, external link |
| Editorial / archive | index/taxonomy → story → related → subscribe/save | search empty, filter empty |
| Event / festival | identity/date → program → venue/access → ticket | sold out, schedule change, time zone |
| Booking | service → availability → details → confirmation | no slots, invalid date, payment, cancel |
| Data-heavy tool | stable nav → query/filter → table/chart → record → action | loading, partial data, failure, undo |

## Navigation

- Keep navigation small and tied to real destinations.
- Use anchors for navigation and buttons for actions.
- Mobile menus need an accessible name, expanded state, keyboard support, and Escape behavior.
- Preserve back behavior and deep-link state when expected.
- Do not hide essential navigation behind an unlabeled icon.

## Forms

- Every field needs a visible label; placeholders are examples, not labels.
- Use appropriate input type, autocomplete, constraints, and help.
- Validate on submit and provide field-level correction.
- Preserve valid input after errors.
- Announce results with a live region when appropriate.
- Clearly label a local prototype as non-production.

## Search and filtering

- Show active filters and a clear/reset option.
- Show a result count or useful empty state.
- Debounce remote search only when needed.
- Keep filter state shareable in the URL when users expect it.
- All filters must work by keyboard.

## Tables and charts

- Give charts a question and takeaway, not just a decorative line.
- Include labels, units, period, and comparison context.
- Do not encode meaning only by color.
- Provide table/text equivalents for important data.
- Define sorting, pagination/virtualization, empty, error, and responsive behavior.

## Commerce

- Clarify total cost, variant, availability, delivery, returns, and next action.
- Cart feedback must not rely only on color or a tiny count badge.
- Keep cart state coherent across variants/navigation.
- Avoid fake reviews and countdowns.

## Dialogs and drawers

- Prefer native `<dialog>` when support allows.
- Move focus inside, contain it, support Escape, and restore focus on close.
- Avoid modals for nonessential information.

## Touch and responsive behavior

- Design narrow layouts for their actual reading/action sequence.
- Aim for 44×44 CSS px touch controls where practical.
- Never rely on hover for essential actions.
- Keep sticky elements from covering focus/content.
- Use container queries when component width matters more than viewport width.

## Localization and RTL

- Prefer logical properties such as `margin-inline`, `padding-inline`, and `text-align: start`.
- Set document language and direction correctly.
- Isolate Latin strings, IDs, URLs, and numbers using `<bdi>` or `dir="ltr"`.
- Test Arabic shaping, mixed punctuation, dates, currency, and numerals in a browser.
- Do not assume mirroring alone is cultural adaptation; review hierarchy and reading order.
