# Huly landing page review copy

Local review of https://huly.io/ captured 2026-12-03. This contains the public rendered HTML and cached browser assets, including original compiled JavaScript, fonts, media, Rive animations, and WebAssembly. This is not Huly's original editable marketing source repository. The `hcengineering/platform` application stack is not running.

The current copy preserves Huly branding and content for comparison. Huly copyright and branding remain attributed to Huly. This directory does not assign an open-source licence to their marketing assets. Assets must be replaced or reuse rights confirmed before shipping the Techinn-branded derivative.

`server.py` serves on localhost:3109. Public assets are downloaded on their first request and then served from `cache/`; cached files do not require upstream access. Uncached assets require huly.io to remain available. `warm.py` preloads initial HTML/CSS/JavaScript/image assets. The original source HTML is `index.html`. The browser retains original client-side interactions. The CSP blocks external analytics and frames. Noindex headers prevent search indexing of the review copy.

The existing Nginx vhost proxies applications.co.zw to this server. systemd unit: `/etc/systemd/system/huly-landing.service`. Previous config: `/etc/nginx/backups/applications.co.zw.pre-huly.20261203.conf`. The previous Techinn template remains running on port 3108 and can be restored by changing the proxy target back to 3108.

Only the landing page is hosted here. Other page paths redirect to huly.io; Huly's product, account flows, and external services are not hosted locally.

Run: `python3 server.py`. Preload: `python3 warm.py` (requires beautifulsoup4).

## Ghost-Nime hero character

`ghost-nime/` is a separate, unmodified clone of https://github.com/ezekielrego/Ghost-Nime at `daf77c8b6e9b58cfb15adf705829aab2d867e2c7`. The integration copies only its model and particle renderer, shaders, and sampling logic into `ghost-integration/`. The source app's UI, React framework, and optional AI dependencies are not needed to render this layer.

The character is mounted after the existing page initializes, on the dark left side of the mirrored hero, alongside the headline. Its canvas is transparent, masked at the edges, and placed below the readable hero copy and product preview. Pointer lighting and head movement are retained; reduced motion uses a static pose. Rendering pauses outside the viewport or while the document is hidden, caps hardware rendering near 30 fps, and limits pixel density.

The sampling step is done once ahead of time; browsers load `ghost/particles.bin` rather than rebuilding the 66,000-point cloud. To rebuild with Node 22: `cd ghost-integration && npm ci && npm run build`. To regenerate particle data while the local landing service is running: `./node_modules/.bin/esbuild src/prepare.ts --bundle --platform=node --format=cjs --outfile=prepare.cjs && node prepare.cjs`. Placement and blending are in `ghost/ghost.css`; only `/ghost/` static assets are added to the server.

Minimal hero loaders are in `ghost/loaders.js` and `ghost/ghost.css`: a short blue light pulse for the beam video and a 24px particle ring (18px on mobile) for the hacker. They use independent readiness states and fade out without moving the layout. The beam stays ready across loop/pause events to avoid flicker; failed assets do not leave a permanent spinner. The ghost renderer signals readiness after it begins drawing. Reduced motion disables loader animation.

Header logo: the user-supplied https://files.catbox.moe/x9m06y.webp is stored unchanged in `brand/logo.webp`. `brand/logo.svg` embeds that image in a tighter viewport for header fitting; `brand/logo.css` sizes it for desktop and mobile, and `brand/logo.js` replaces only the header logo after hydration. The remaining navigation labels and hero text are unchanged pending the user's next edit.

Approved header/hero copy is in `brand/content.js`. It renames the desktop and mobile navigation, changes the hero headline/description/CTA, and replaces both scrolling category lists while preserving their animation. Primary actions scroll to existing app, community/video, and support sections; GitHub points to the `ezekielrego` profile associated with the repositories supplied in this session. Later page sections retain their original content for the user's subsequent edits.

The active icon now uses the user-supplied https://files.catbox.moe/exsu4z.webp, preserved unchanged in `brand/logo-new.webp`. The header wrapper and square favicon embed that image without editing its pixels. The previous logo source remains archived in `brand/logo.webp`.

`python3 export-assets.py` copies the cached public files and current local browser assets into `downloads/techinn-assets-2026-12-03/`, generates a numbered HTML preview and CSV/JSON manifest (dimensions, source URL, sizes, SHA-256), and builds full and images-only ZIPs. Exported asset bytes are preserved. Downloads are public under `/downloads/`, and ZIP responses use attachment headers. Generated packs are excluded from Git to avoid committing duplicated media; keep the directory when backing up this deployment.
