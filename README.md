# cyborg.art

Cyborg Collection is a Render Static Site with artwork media on Cloudflare R2, following the Wagies/Gradery deployment pattern.

The 26.4 MB application archive is pinned by SHA256 in `release.json`. R2 holds the 4,574 versioned artwork and preview files separately from the app. Media URLs use `https://media.cyborg.art/v27/` with immutable caching. Originals remain available; the gallery loads lightweight previews as they enter the viewport.

Render service: `srv-dcphjc6k1f9s73er2mm0`, https://cyborg-art.onrender.com.

- Type: Static Site
- Repository: https://github.com/josegaray/cyborg-art
- Branch: `main`
- Publish directory: `dist`
- Auto-deploy: Off
- Production domain: `cyborg.art` (`www` redirects to the apex)

The dashboard build command downloads the pinned archive, checks its SHA256 and extracts it to `dist`. `build.py` performs the same operation for a repository-based build.

Public pages: Home, Collection, Artists, Timeline, Blog, Market and About. Network is merged into About and its old URL redirects there. All seven main pages, 104 artist pages, 785 artwork pages and three articles have static entrypoints, clean URLs and canonical metadata. The main pages have dedicated share-preview images.

Future releases: upload media under a new version prefix, prepare and upload the small application archive, verify hashes, then update the Render build command or commit this helper and manifest. Keep old media prefixes intact so cached pages and rollback releases continue to work. A Render deploy builds a new snapshot before switching traffic.

Release v30 merges Network into About, simplifies Works dropdowns, adds artist search, removes the holdings picker, and arranges mobile navigation in rows of four and three. Existing media stays under v27; only the app archive uses v30.

The photo chapter is named Post-photography and video; its existing ?chapter=photo links are preserved.
