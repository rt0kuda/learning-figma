# Launch Checklist

## Requirements

- Review `_docs/01_requirements/requirements.md`.
- Confirm the current monetization rule: sell PDF material, sell a Figma practice template, and use affiliate links as supplemental revenue.
- Do not add individual lessons, 30-minute consultations, screen reviews, booking links, or ongoing support products.

## Before Publishing

- Replace `SITE_URL = "https://example.com/"` in `build_visual_guide.py` with the production URL.
- Replace `CONTACT_EMAIL = "hello@example.com"` with a real contact address.
- Decide where to host the static files: Cloudflare Pages, Netlify, Vercel, or GitHub Pages.
- Confirm whether externally referenced Figma Help Center images are acceptable for the intended publication. For safer long-term operation, replace them with original screenshots or original diagrams.
- Create `og-image.png` before sharing on social media.

## Revenue Setup

- Review `_docs/02_design/monetization_system.md`.
- Create the PDF material.
- Create the Figma practice template.
- Register the PDF product on BOOTH, Gumroad, note, or another digital-product service.
- Register the Figma template product or prepare its distribution URL.
- Replace `STARTER_PRODUCT_URL` with a real starter product sales URL.
- Replace `BUNDLE_PRODUCT_URL` with a real main bundle sales URL.
- Replace `PRACTICE_PRODUCT_URL` with a real practice drill sales URL.
- Replace `AFFILIATE_FIGMA_BOOK_URL`, `AFFILIATE_DESIGN_BOOKS_URL`, and `AFFILIATE_WORK_GEAR_URL` with real affiliate links.
- Replace `CONTACT_EMAIL` with a real contact address.
- Publish `free-checklist.html` and `products.html` together with `index.html`.
- Add a privacy policy update after Google Analytics, AdSense, or affiliate links are actually installed.

## Search Setup

- Register the production domain in Google Search Console.
- Submit `sitemap.xml`.
- Check that `robots.txt` is reachable.
- Add Google Analytics only after the privacy policy reflects it.
