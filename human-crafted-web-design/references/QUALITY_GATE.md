# Website Quality Gate 2.0

Score each dimension 0–5 and multiply by its weight. This is a structured review aid, not a scientific measurement. Target 90/100 for showcase-quality work and 85/100 for ordinary production work. Hard-stop defects block delivery regardless of score.

| Dimension | Weight | A strong result |
|---|---:|---|
| Product fit and clarity | 15 | Audience, value, task, and action are immediately clear |
| Art direction and distinction | 15 | Specific, explainable, recognizable, product-led |
| Hierarchy and content | 12 | Authentic, precise copy and clear reading rhythm |
| UX and interaction | 14 | Complete states, feedback, keyboard paths, error recovery |
| Responsive behavior | 10 | Content and interaction intentionally adapt across widths |
| Accessibility | 12 | WCAG-informed semantics, focus, contrast, labels, motion, RTL |
| Performance and resilience | 10 | Measured, optimized, progressive, graceful fallbacks |
| Asset craft and provenance | 5 | Appropriate assets, coherent treatment, valid license/credits |
| Maintainability and handoff | 7 | Clear structure, tokens, tests, setup, assumptions, limitations |

## Hard-stop defects

- Primary task or CTA is broken, misleading, or inaccessible.
- A visible control has no meaningful action and is not decorative/disabled.
- Mobile layout clips essential information or blocks a core task.
- Critical text/controls are unreadable or have severe contrast/focus barriers.
- A local prototype form pretends to submit or store data.
- Testimonials, logos, awards, metrics, credentials, or capabilities are fabricated.
- Assets are unlicensed or incorrectly attributed.
- 3D/video/animation blocks content or has no fallback.
- Critical runtime error or broken route remains.

## Evidence checklist

### Visual
- [ ] Desktop, tablet, and phone screenshots.
- [ ] Top, middle, and bottom of the page.
- [ ] Motion disabled and long content/data states.
- [ ] Empty and error states.
- [ ] Identity is not a recolored clone of another output.

### Interaction
- [ ] All links have valid destinations.
- [ ] Menus, dialogs, tabs, filters, sorting, pagination, and primary actions work.
- [ ] Forms validate and report honest states.
- [ ] Keyboard operation and focus restoration work.
- [ ] Essential behavior does not require hover.

### Accessibility
- [ ] Semantic landmarks and heading order.
- [ ] Accessible names and useful alt text.
- [ ] Visible focus and logical keyboard path.
- [ ] Contrast and target size reviewed against WCAG 2.2.
- [ ] Reduced motion tested.
- [ ] 200% zoom checked where practical.
- [ ] Screen-reader labels/live feedback reviewed.
- [ ] Arabic/RTL/mixed-direction text tested where relevant.

### Performance
- [ ] Image/font size and loading reviewed.
- [ ] No unnecessary libraries or huge client bundle.
- [ ] Heavy media is lazy and has static fallback.
- [ ] No obvious CLS or long main-thread work from decoration.
- [ ] Build/lint/static audit run where supported.
- [ ] Lighthouse/field metrics reported only if actually measured.

## Test record

| Check | Tool/command | Result | Notes |
|---|---|---|---|
| Build | | | |
| Static audit | | | |
| Desktop browser | | | |
| Mobile browser | | | |
| Keyboard | | | |
| Reduced motion | | | |
| Accessibility automation | | | |
| Performance | | | |

Do not claim tests that were not performed. If browser, axe, or Lighthouse is unavailable, disclose the limitation.
