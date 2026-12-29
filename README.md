# Farre Iran | فرّ ایران

A static, bilingual website. Persian is the homepage, English is at `/en/`. No framework, tracking, dependencies at runtime, or build step.

## Preview locally
From this directory: `python3 -m http.server 8000` then open http://localhost:8000/.

## Branding before publication
1. Place the real `mehr.jpeg` in the root, next to `index.html`. The website automatically uses it in place of the temporary FI mark.
2. Run `python3 -m pip install Pillow` and `python3 prepare-brand.py` locally to regenerate favicon.png (96x96), apple-touch-icon.png, social-profile.png and social-preview.png (1200x630) from the real image. Inspect these after generation. Upload the resulting assets as well as the original logo. The logo itself is not included in this starter package.
3. Confirm the contact address. The draft assumes `fareiranproject@gmail.com` (not `gamil.com`), as typed by the founder apart from the provider spelling. Update both HTML files if needed. Confirm the spelling of the Persian brand name, currently فرّ ایران.
4. The site uses draft introductory copy, not a finalized manifesto. Review both languages before publication.

## GitHub Pages + GoDaddy
Upload the *contents* of this directory into the dedicated Farre Iran repository (not into an extra enclosing folder and not into an unrelated existing personal website repository). Keep the `en` directory intact. In Settings > Pages, choose Deploy from a branch > main > / (root). Verify your domain using the GitHub account's Pages settings and configure `farreiran.org` under the repository's custom domain. The CNAME file is provided. At GoDaddy add these apex A records: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (name @). Add a www CNAME to the actual GitHub Pages account hostname, OWNER.github.io, not a repository URL. Remove conflicting website DNS records, not unrelated mail/verification records. Enable Enforce HTTPS once available.

Official instructions: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site

## Search and social previews
After HTTPS works, add `farreiran.org` to Google Search Console as a Domain property and verify its TXT record at GoDaddy. Submit `https://farreiran.org/sitemap.xml` and request indexing for both language pages. Google decides whether and when to index and show favicons. Open Graph and Twitter card tags are already included; no social accounts or analytics are configured. The temporary preview should be replaced with the actual logo before launch.
