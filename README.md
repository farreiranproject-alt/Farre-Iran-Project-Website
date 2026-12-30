# Farre Iran · website redesign

## Deploy
1. Extract the ZIP. **Every file is at the top level.** Upload the files, not the enclosing folder, to the root of `main` in `farreiranproject-alt/Farre-Iran-Project-Website`.
2. Commit the changes. Leave GitHub Pages and GoDaddy DNS configuration unchanged. The `CNAME` continues to be `farreiran.org`.
3. After the Pages build completes, test `https://farreiran.org/` (English) and `https://farreiran.org/fa.html` (Persian). Each page links to the other. The Persian file is flat rather than nested because the previous `en/index.html` did not upload.
4. If the old design remains cached, hard refresh (Mac Chrome: Cmd+Shift+R).

## Contents
- `index.html`, `fa.html`: complete bilingual pages; all content is HTML, including the gallery and library.
- `style.css`: responsive design, lapis/ivory/ink palette independent of the logo.
- `site.js`: exhibition filters, manually controlled three-object hero slideshow, image-load fallbacks.
- `ornament.svg`: newly authored geometric design, not a historical object.
- `artworks.json`: artwork metadata and source URLs for future editing. Museum artwork appears via museum-hosted URLs; image files could not be downloaded in this environment. Each of the seven artworks has an Open Access collection record. Some image endpoints could change; the website then displays a linked fallback. For independence from museum CDNs, download the images locally from the collection records and update HTML and JSON paths.
- `mehr.jpeg`, favicon and profile/share assets: existing logo and branding files.
- `CNAME`, `robots.txt`, `sitemap.xml`: GitHub Pages and SEO.

## Fonts and media
Uses EB Garamond, Manrope and Estedad via Google Fonts with system fallbacks. No font files are included. The external fonts and museum images require internet access; the rest of the design works locally. There is no video in this version because no rights-cleared footage has been obtained. Motion is provided by the artwork viewer and a subtle decorative animation, disabled for reduced-motion preferences.

## Editorial status
The project is described as an individual initiative open to collaboration. Proposed journal topics are clearly identified as in development, not actual publications. The archive is selective rather than a full chronological survey; more regional, Safavid, Turkmen-dynastic, pre-Achaemenid and modern material is needed. The contact email is provisionally `fareiranproject@gmail.com`, inherited from the initial site; confirm it before publicizing.
