# Quality audit

Run from the repository root:

```bash
python human-crafted-web-design/scripts/quality_audit.py showcase
python human-crafted-web-design/scripts/quality_audit.py showcase --json
```

The script checks static HTML basics such as duplicate IDs, missing image alt attributes, unlabeled form controls, empty links/buttons, and broken local references. It intentionally uses only the Python standard library. It does not execute JavaScript or replace browser, accessibility, or human design review.
