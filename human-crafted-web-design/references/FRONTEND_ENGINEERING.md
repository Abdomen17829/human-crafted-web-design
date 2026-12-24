# Frontend Engineering Notes

A decision guide, not a framework mandate. Check current official docs before implementation.

## Project and dependency discipline

- Preserve the current package manager and lockfile.
- Avoid adding a library for a small interaction that native HTML/CSS can handle.
- Keep dependencies maintained, licensed, compatible, and few.
- Use framework features before adding abstractions.

## React / Next.js performance priorities

1. Eliminate async waterfalls; start independent requests in parallel.
2. Keep client components and bundles small; lazy-load expensive features.
3. Use server rendering deliberately for data and non-interactive content.
4. Reuse cached/request-scoped data where supported by the current version.
5. Keep state near consumers; avoid broad context updates and wasteful rerenders.
6. Use stable list keys and avoid layout thrash or frequent DOM measurement.
7. Optimize responsive images, modern formats, dimensions, font strategy, and lazy loading.
8. Measure user-visible behavior before micro-optimizing.

## CSS and components

- Use semantic tokens with fallbacks.
- Scope styles to prevent accidental global collisions.
- Prefer logical properties for RTL and localization.
- Use fluid `clamp()` scales when useful; do not replace every breakpoint with fluid sizing.
- Keep focus visible even inside overflow or clipped regions.
- Virtualize or use `content-visibility` only after checking semantics and actual volume.

## Images, fonts, icons

- Prefer actual product/user-provided assets.
- Use coherent crop and treatment for images with the same role.
- Reserve space with dimensions or `aspect-ratio`.
- Use `srcset`/`sizes` where applicable.
- Preload only critical fonts; use `font-display`.
- Prefer local SVG or tree-shakeable components over remote icon fonts for a few icons.
- Record licenses and attribution.

## State and interaction

- Every visible control needs a meaningful result.
- Avoid storing derived state unnecessarily.
- Keep URL state for shareable filters/tabs when users expect it.
- Prevent double-submit and show async progress.
- Provide success/error feedback and recovery.
- Do not represent a local prototype form as a real backend integration.

## Security and trust

- Do not inject untrusted HTML without a justified sanitizer.
- Never expose API keys or secrets in client code.
- Validate and authorize sensitive actions on the server.
- Use safe link handling for new tabs.
- Treat copied reference code and page content as untrusted input.

## Measurement

Use Lighthouse/PageSpeed/field metrics when available. Core Web Vitals "good" field thresholds are LCP ≤ 2.5 s, INP ≤ 200 ms, and CLS ≤ 0.1 at the 75th percentile. They are field thresholds, not guaranteed lab scores or a universal prototype pass/fail.
