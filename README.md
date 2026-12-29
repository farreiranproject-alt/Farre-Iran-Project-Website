# Farre Iran | فرّ ایران

A static, bilingual website. Persian is the homepage, English is at `/en/`. No framework, tracking, dependencies at runtime, or build step.

## Preview locally
From this directory: `python3 -m http.server 8000` then open http://localhost:8000/.

## Branding before publication
The supplied logo is included as `mehr.jpeg`. Favicon, Apple touch icon, social profile and social preview have been generated from it. No additional asset generation is needed. If the logo changes, run `python3 prepare-brand.py` (requires Pillow).
Confirm the contact address (`fareiranproject@gmail.com` is provisional) and Persian brand name (`فرّ ایران`). Review both language pages before publication; their introductory text is a draft, not a manifesto.

## GitHub Pages + GoDaddy
Upload the *contents* of this directory into the dedicated Farre Iran repository (not into an extra enclosing folder and not into an unrelated existing personal website repository). Keep the `en` directory intact. In Settings > Pages, choose Deploy from a branch > main > / (root). Verify your domain using the GitHub account's Pages settings and configure `farreiran.org` under the repository's custom domain. The CNAME file is provided. At GoDaddy add these apex A records: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (name @). Add a www CNAME to the actual GitHub Pages account hostname, farreiranproject-alt.github.io, not a repository URL. Remove conflicting website DNS records, not unrelated mail/verification records. Enable Enforce HTTPS once available.

Official instructions: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site

## Search and social previews
After HTTPS works, add `farreiran.org` to Google Search Console as a Domain property and verify its TXT record at GoDaddy. Submit `https://farreiran.org/sitemap.xml` and request indexing for both language pages. Google decides whether and when to index and show favicons. Open Graph and Twitter card tags are already included; no social accounts or analytics are configured. The social preview uses the supplied logo.
