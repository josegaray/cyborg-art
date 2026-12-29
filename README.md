# cyborg.art

Cyborg Collection is a Render Static Site with artwork media on Cloudflare R2, following the Wagies/Gradery deployment pattern.

The 57.5 MB application archive is pinned by SHA256 in `release.json`. R2 holds versioned artwork originals and responsive previews separately from the app. Media URLs use `https://media.cyborg.art/v27/` with immutable caching. Originals remain available; the gallery loads lightweight previews as they enter the viewport.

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


Release v31 audits all 785 artwork records, recovers source media for 784, displays the source files on artwork pages, and supplies uncropped responsive previews for galleries. All 119 movie records use full-resolution H.264 masters. DeepDream #8 remains without configured token media. Source receipts and quality audits are retained privately; the public bundle includes only presentation data. New media uses immutable content-derived filenames under v27; existing media and rollback releases remain available.


Release v32 improves initial delivery: static route headings, critical styles and title font, small mobile header images, route-specific data, delayed motion, responsive editorial images and table logos, and a compact current-market payload with unchanged graph and valuations. Original artwork media is unchanged.


Release v34 adds approved, page-specific share previews for all 104 artist profiles and 785 artworks. Cards use existing media, the original Big Noodle Cyborg wordmark and a larger rounded-square icon centered against the letters. Artist cards show the profile identity and up to two supporting works. Artwork cards keep the full composition, title and artist credit. All seven main-page and three article preview choices are preserved. The v33 performance and Market application assets are unchanged. Preview filenames are content-derived and immutable; the earlier media remains available for rollback.


Release v35 adds fallback glyph rendering for non-Latin titles, infinity symbols and musical-note markers in 46 artwork cards. The approved card layouts, all artist cards and the rest of the application remain unchanged.


Release v41 adds linked Career milestones after reviewing all 104 catalogue artist profiles. The update merges 279 new career rows and 334 event, organizer and artist source links across 90 profiles, primarily covering 2022–2026. Existing biographies, portraits and career text remain intact. Profiles with unavailable or unresolved identities receive no unverified career claims. The application preserves the v40 homepage copy, current Market data, Timeline framing and approved share previews.
