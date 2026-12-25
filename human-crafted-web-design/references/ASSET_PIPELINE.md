# Asset Pipeline and Creative Direction

## Asset strategy

Choose media that serves a job: explain, prove, orient, evoke, compare, or help configure. Avoid stock imagery added only to fill empty space.

## Selection workflow

1. Inventory user-provided assets and existing brand materials.
2. Identify missing image/illustration/icon/3D roles in the design brief.
3. Search or generate only for those defined roles.
4. Check crop, focal point, aspect ratio, visual consistency and responsive art direction.
5. Optimize size, format, dimensions and loading priority.
6. Record source, license/permission, attribution and any transformations.

## Images and video

- Prefer AVIF/WebP when supported by the existing pipeline, with appropriate fallback.
- Provide width/height or aspect-ratio to prevent layout shift.
- Use responsive srcset/sizes; lazy-load below-the-fold media.
- Do not lazy-load the primary hero image when it is the main LCP candidate.
- Write useful alt text for informative images; decorative images use empty alt.
- Use poster/fallback and captions/transcript where video communicates information.
- Never autoplay audio; honor reduced motion and data-saving needs where possible.

## Icons and illustrations

Use one coherent icon family. Prefer SVG or existing project components over emoji as interface controls. Icons need accessible names when they are the only label. Verify icon package license and tree-shaking behavior.

## 3D and advanced visuals

Use a 3D asset only when rotation, spatial understanding, simulation, or product inspection supports a user task. Load it on demand, cap device-pixel ratio, avoid unnecessary real-time effects, and provide a poster/static fallback. Keep semantic content outside the canvas.

## Provenance ledger

| Asset | Source URL / owner | License / permission | Modifications | Attribution required |
|---|---|---|---|---|
| | | | | |

Never assume an asset is free because it appears in a search result or a gallery.
