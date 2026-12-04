# Third-party notices and asset origins

## Huly landing-page baseline

The initial rendered HTML and browser assets were captured from https://huly.io/ on 2026-12-03. Original images, videos, fonts, compiled JavaScript, styles, Rive animations, and WebAssembly are retained as a frozen snapshot for the current UI. Their original bytes and source URLs are recorded in `public-assets-manifest.json`.

The marketing page and its branding are attributed to Huly / Huly Labs. Capturing publicly delivered files does not establish an open-source licence or transfer ownership. Several original logos, product illustrations, and demonstration sections remain while customization proceeds.

The separate `hcengineering/platform` application repository is not running here. Its licence must not be assumed to cover the huly.io marketing site.

## Ghost-Nime

The particle character, model, shaders, and sampling logic originate from the user-supplied repository https://github.com/ezekielrego/Ghost-Nime at commit `daf77c8b6e9b58cfb15adf705829aab2d867e2c7`. The integration source is in `ghost-integration/`, with served outputs in `ghost/`.

Local changes provide transparent rendering, layout-relative pointer coordinates, precomputed geometry, visibility-aware rendering, a frame cap, reduced-motion handling, and integration with the existing hero.

## Three.js

The character bundle includes Three.js 0.170.0, used under its MIT licence. A copy of the package's licence is in `THIRD_PARTY_LICENSES/three-LICENSE.txt`. Its source repository is https://github.com/mrdoob/three.js.

## User-supplied Techinn artwork

- Previous supplied logo: https://files.catbox.moe/x9m06y.webp — preserved as `brand/logo.webp`.
- Active supplied icon: https://files.catbox.moe/exsu4z.webp — preserved as `brand/logo-new.webp`.

The SVG header and favicon wrappers embed the active image without editing its pixels. Artwork ownership and reuse rights remain with their respective owners; no new licence is assigned by this repository.
