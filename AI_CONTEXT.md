# AI Context

## Project

`学習-Figma` is an in-progress project for creating a beginner-friendly Japanese web page about Figma terms and monetizing it through PDF material, a Figma practice template, and affiliate recommendations.

## Current Files

- `figma_beginner_words.md`: Main Markdown glossary. Includes basic Figma terms, short explanations, tables, four linked SVG diagrams, and a login-screen practice exercise.
- `build_visual_guide.py`: Generates the static site HTML and SEO support files.
- `index.html`: Main generated page.
- `figma_beginner_words_visual.html`: Legacy/generated output kept in sync with `index.html`.
- `products.html`: Generated product and recommended-item page.
- `free-checklist.html`: Generated free-checklist lead page.
- `privacy.html`, `contact.html`, `robots.txt`, `sitemap.xml`: Generated publication support pages/files.
- `images/`: Four standalone SVG illustrations used by the Markdown version.
- `_docs/00_index.md`: Documentation index.
- `_docs/01_requirements/requirements.md`: Current project requirements.
- `_docs/02_design/learning_site_template.md`: Reusable learning-site template for Unity, Blender, LottieFiles, ProtoPie, etc.
- `_docs/02_design/web_site_structure.md`: Current site/page structure and cross-theme replacement rules.
- `_docs/02_design/monetization_system.md`: Current passive-revenue plan.
- `_docs/07_outputs/launch_checklist.md`: Publication checklist.

## Current State

- On 2026-05-17, this folder was moved from `/Users/tokurei/dev/01_Sandbox/` to `/Users/tokurei/dev/02_Projects/02-01. Inprogress/` at the user's request, so it is now treated as an in-progress project under the shared `/Users/tokurei/dev/README.md` rules.
- It is now a Git repository under the in-progress project structure.
- There is no local dev-server requirement. The generated HTML can be opened directly in a browser.
- The HTML output currently uses mostly inline SVG illustrations generated inside `build_visual_guide.py`.
- On 2026-05-14, the HTML generator was updated with a section that embeds official Figma Help Center screenshots and a beginner shortcut reference section.
- Later on 2026-05-14, all term-card visuals were changed from generated inline SVG diagrams to official Figma Help Center screenshot/GIF assets mapped by topic.
- Auto Layout, Component, Prototype, and sharing/review visuals were then reviewed again. Auto Layout now uses official animated GIFs where available, and Component/Prototype/share-review cards use more specific official assets.
- On 2026-05-15, the generated HTML was revised into a more structured learning site: skip link, learning steps, table of contents, section anchors, richer term cards, clearer focus styling, better contrast defaults, and reduced-motion CSS.
- On 2026-05-16, Auto Layout and Component terminology was expanded and reorganized into a MECE overview. The page hero was restyled to resemble a Figma editing workspace with toolbar, canvas, layers, and properties panels.
- Later on 2026-05-16, each term card gained a "display location map" mini Figma UI that visually highlights whether the term appears in the toolbar, canvas, Layers panel, Design panel, Prototype panel, Component properties, Share, Dev Mode, or File menu.
- A Figma-inspired SVG favicon using an "S" mark was added as `favicon.svg` and linked from the generated HTML.
- Public-site foundation was added: the generator now writes `index.html`, `privacy.html`, `contact.html`, `robots.txt`, and `sitemap.xml`, and the main page includes SEO/OGP metadata, footer links, and a monetization CTA section. `_docs/07_outputs/launch_checklist.md` tracks required production replacements.
- The UI was polished away from an AI-generated look with an Inter/system font stack, flatter cards, lighter borders, reduced shadows, and restrained red/pink/purple/blue/green accents.
- Later on 2026-05-16, the top hero was restored to the user's preferred Figma editor-style composition: black toolbar, Layers panel, grid canvas, selected white frame, and Design properties panel. The flatter card styling remains for the rest of the learning site.
- Later on 2026-05-16, katakana readings were added for major English Figma terms across headings, glossary cards, MECE overview, shortcuts, screenshots, and the top Figma-like UI.
- The Figma Community-style white navigation bar and three resource/category cards were reintroduced around the editor-style hero because the user wants to keep that visual direction too.
- Decorative top UI was cleaned up by removing katakana readings from the nav, toolbar, side panels, and category cards while preserving readings in the learning content.
- Shortcut cards were redesigned from table-based cards into compact row cards. On narrow screens, the three shortcut groups scroll horizontally to avoid clipped keys and overly long vertical stacking.
- On 2026-05-17, the top navigation active item was changed from Webサイト to Auto Layout. The monetization CTA section was made more concrete.
- Later on 2026-05-17, passive-revenue scaffolding was added: `products.html`, `free-checklist.html`, generated sitemap entries, configurable product URLs in `build_visual_guide.py`, and `_docs/02_design/monetization_system.md` with a static-site-to-external-checkout automation plan.
- On 2026-05-18, an affiliate/recommended-products section was added to the main page and products page with disclosure text, `rel="sponsored noopener"` links, configurable `AFFILIATE_*_URL` constants, and privacy-policy affiliate disclosure.
- Later on 2026-05-18, lesson/consulting monetization was removed because the user cannot provide lessons. The page was compacted by removing the large category-card strip and learning-flow strip from the top page, reducing hero height, and keeping monetization to PDF/template plus affiliate recommendations.
- Later on 2026-05-18, project documentation was organized under the standard in-progress structure: `_docs/00_index.md`, `_docs/01_requirements/`, `_docs/02_design/`, `_docs/04_research/`, `_docs/07_outputs/`, and `_docs/99_archive/`. The requirements, launch, and monetization docs were aligned to the no-lesson revenue model.
- Later on 2026-05-18, the first monetization priority was advanced: `_docs/02_design/pdf_product_plan.md` defines the paid PDF product, `_docs/02_design/pdf_layout_plan.md` defines the PDF layout/export direction, and `_docs/07_outputs/pdf_material_draft.md` contains the first manuscript draft.
- On 2026-05-21, the project was documented as a reusable learning-site template. `_docs/02_design/learning_site_template.md`, `_docs/02_design/web_site_structure.md`, and `_docs/07_outputs/new_learning_site_brief_template.md` describe how to reuse this structure for Unity, Blender, LottieFiles, ProtoPie, and similar beginner sites.
- On 2026-05-22, the reusable learning-site monetization strategy was revised in `_docs/02_design/learning_site_template.md`, `_docs/02_design/monetization_system.md`, and `_docs/02_design/web_site_structure.md`: dictionaries stay free for SEO/trust, paid products focus on practical starter kits, templates, completion data, drills, and bundles, with no individual support.
- On 2026-05-23, the generated site was updated to match the monetization design: `index.html` now includes a 5-minute starter tutorial, term cards link to related practice, the main CTA uses starter/bundle/drill language, `free-checklist.html` includes completion and stumbling diagnosis, and `products.html` includes a product comparison table with starter, bundle, and practice drill products.
- Later on 2026-05-23, the project folder was renamed from `figma-beginner-words` to `学習-Figmaサイト` at the user's request.
- On 2026-05-25, the project folder was renamed from `学習-Figmaサイト` to `学習-Figma` at the user's request.
- On 2026-06-12, the project was pushed to GitHub at `https://github.com/rt0kuda/learning-figma` and deployed with GitHub Pages at `https://rt0kuda.github.io/learning-figma/`. `SITE_URL` is set to the GitHub Pages URL.

## Likely Next Steps

- Review the visual HTML in a browser and adjust layout, typography, or Japanese wording as needed.
- Complete the PDF manuscript and decide the printable page layout.
- Register the starter kit, main bundle, and practice drill on an external sales service, then replace `STARTER_PRODUCT_URL`, `BUNDLE_PRODUCT_URL`, and `PRACTICE_PRODUCT_URL`.
- Replace `AFFILIATE_*_URL` and `CONTACT_EMAIL` before serious public promotion.
