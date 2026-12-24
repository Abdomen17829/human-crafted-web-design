# FORM / 01 — Showcase QA Report

**Release:** 2.0.0  
**Scope:** showcase index plus five standalone concept sites.

## Static audit

The repository quality workflow runs:

```bash
python human-crafted-web-design/scripts/quality_audit.py showcase --json
```

The audit checks duplicate IDs, document language, viewport metadata, title presence, image alternative text, button accessible names, form labels, broken in-page anchors, and missing local link targets.

## Browser verification

Browser rendering, keyboard, and interaction checks should be repeated against the committed version after deployment. Do not treat the static audit as a browser or accessibility test. The pages are deliberately self-contained HTML/CSS/JS and use no third-party runtime dependency.

## Known prototype behavior

- MIZAN cart is an in-page demonstration. It does not store or submit an order.
- STRATA metrics are illustrative sample data; no analytics API is connected.
- CIRCA ticket request is local-only and does not reserve or sell tickets.
- KŌRA product interaction changes a CSS illustration; this is not a physical product configurator.
- ARCA is an architectural studio concept and does not represent a real practice.

## Not claimed

No axe, Lighthouse, screen-reader, human user study, backend, payment, ticket booking, analytics, privacy, or production security results are claimed in this report. Run those checks for any deployment beyond the static demonstration.
