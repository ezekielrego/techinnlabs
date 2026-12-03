# Huly landing page review copy

Local review of https://huly.io/ captured 2026-12-03. This contains the public rendered HTML and cached browser assets, including original compiled JavaScript, fonts, media, Rive animations, and WebAssembly. This is not Huly's original editable marketing source repository. The `hcengineering/platform` application stack is not running.

The current copy preserves Huly branding and content for comparison. Huly copyright and branding remain attributed to Huly. This directory does not assign an open-source licence to their marketing assets. Assets must be replaced or reuse rights confirmed before shipping the Techinn-branded derivative.

`server.py` serves on localhost:3109. Public assets are downloaded on their first request and then served from `cache/`; cached files do not require upstream access. Uncached assets require huly.io to remain available. `warm.py` preloads initial HTML/CSS/JavaScript/image assets. The original source HTML is `index.html`. The browser retains original client-side interactions. The CSP blocks external analytics and frames. Noindex headers prevent search indexing of the review copy.

The existing Nginx vhost proxies applications.co.zw to this server. systemd unit: `/etc/systemd/system/huly-landing.service`. Previous config: `/etc/nginx/backups/applications.co.zw.pre-huly.20261203.conf`. The previous Techinn template remains running on port 3108 and can be restored by changing the proxy target back to 3108.

Only the landing page is hosted here. Other page paths redirect to huly.io; Huly's product, account flows, and external services are not hosted locally.

Run: `python3 server.py`. Preload: `python3 warm.py` (requires beautifulsoup4).
