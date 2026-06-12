# 学習-Figma

Figma初心者向けの日本語学習サイトです。Figmaの基本用語、画面上の表示場所、ショートカット、Auto Layout / Component / Prototype の理解を、静的HTMLで分かりやすくまとめます。

最終目標は、Webページを公開して月2万円の収益化を目指すことです。収益化は、PDF教材、Figma練習テンプレート、アフィリエイトリンクを中心にし、個別レッスンや画面添削などの手作業サービスは扱いません。

## Published Site

- GitHub repository: https://github.com/rt0kuda/learning-figma
- GitHub Pages: https://rt0kuda.github.io/learning-figma/

## Main Requirements

- ドキュメント索引: `_docs/00_index.md`
- 要件定義: `_docs/01_requirements/requirements.md`
- 学習サイトテンプレート: `_docs/02_design/learning_site_template.md`
- Webページ設計: `_docs/02_design/web_site_structure.md`
- 収益化方針: `_docs/02_design/monetization_system.md`
- 公開前チェック: `_docs/07_outputs/launch_checklist.md`
- AI引き継ぎ: `AI_CONTEXT.md`

## Files

```text
build_visual_guide.py        Static site generator
index.html                   Main generated page
figma_beginner_words_visual.html  Legacy/generated mirror page
products.html                Product and recommendation page
free-checklist.html          Free checklist page
privacy.html                 Privacy policy
contact.html                 Contact page
robots.txt                   Search crawler config
sitemap.xml                  Sitemap
favicon.svg                  Site icon
figma_beginner_words.md      Source glossary notes
images/                      SVG diagrams
_docs/                        Project documents
```

## Project Structure Rule

This project follows `/Users/tokurei/dev/02_Projects/02-01. Inprogress/README.md`.

Project documents are organized under:

```text
_docs/
  00_index.md
  01_requirements/
  02_design/
  04_research/
  07_outputs/
  99_archive/
```

## Commands

Regenerate the site:

```bash
python3 build_visual_guide.py
```

Check the generator syntax:

```bash
python3 -m py_compile build_visual_guide.py
```

Preview locally:

```bash
python3 -m http.server 8766
```

Then open:

```text
http://127.0.0.1:8766/index.html
```

## Publication Settings

These constants in `build_visual_guide.py` control production links:

- `SITE_URL`: set to `https://rt0kuda.github.io/learning-figma/`
- `CONTACT_EMAIL`
- `STARTER_PRODUCT_URL`
- `BUNDLE_PRODUCT_URL`
- `PRACTICE_PRODUCT_URL`
- `AFFILIATE_FIGMA_BOOK_URL`
- `AFFILIATE_DESIGN_BOOKS_URL`
- `AFFILIATE_WORK_GEAR_URL`

After changing them, regenerate the site with `python3 build_visual_guide.py`.
