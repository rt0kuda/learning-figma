# 要件定義

## 1. プロジェクト概要

Figma初心者向けの日本語Webページを作成し、公開後に月2万円の収益化を目指す。

無料ページでは、Figmaの基本用語、実際の画面での表示場所、ショートカット、練習順をわかりやすく提供する。収益化は、手作業が必要なレッスンではなく、PDF教材、Figma練習テンプレート、アフィリエイトリンクを中心にする。

## 2. 目的

- Figma初心者が、用語の意味だけでなく「どこに表示されるか」「何に使うか」まで理解できるようにする。
- 検索流入を獲得できる静的Webページとして公開する。
- 月2万円を目標に、PDF教材・テンプレート販売・アフィリエイトで収益化する。
- できるだけ運用負荷を低くし、購入後の納品や決済は外部サービスに任せる。

## 3. 対象ユーザー

- Figmaを触り始めたばかりの初心者
- Auto Layout、Component、Prototypeなどの言葉でつまずいている人
- Figmaの画面上で「どこを見ればいいか」が分からない人
- 本や講座に入る前に、まず全体像を短時間で掴みたい人

## 4. 成功条件

### 学習面

- 初心者がFigmaの基本用語を日本語で理解できる。
- 英語用語には必要に応じてカタカナ読みが添えられている。
- 用語ごとに表示場所、使う操作、ショートカットが確認できる。
- Auto Layout、Component、Prototypeの用語がMECEに整理されている。
- 実際のFigma画面に近いUIで、どこを見るべきか分かる。

### 収益面

- 月2万円の収益目標を置く。
- 主収益はPDF教材販売とする。
- 補助収益としてFigma関連書籍・作業環境グッズのアフィリエイトを置く。
- 個別レッスンや画面添削など、ユーザーが継続対応しないと成立しない商品は扱わない。

### 運用面

- 静的HTMLとして公開できる。
- 決済、ファイル納品、購入後メールはBOOTH、Gumroad、noteなどの外部サービスに任せる。
- サイト側は販売URLとアフィリエイトURLを差し替えるだけで運用できる。

## 5. スコープ

### 含める

- トップページ
- 用語集
- 実画面で見るセクション
- ショートカットセクション
- 無料チェックリストページ
- 教材・おすすめ商品ページ
- プライバシーポリシー
- お問い合わせページ
- robots.txt
- sitemap.xml
- 収益化導線
- アフィリエイト広告表記

### 含めない

- ログイン機能
- 決済機能の自前実装
- PDFファイルの自動生成・自動納品機能
- 個別レッスン、画面添削、日程調整
- 会員限定ページ
- サーバーサイド処理

## 6. 機能要件

### 6.1 トップページ

- Figma風のヘッダーUIを表示する。
- ナビゲーションは以下を表示する。
  - デザインリソース
  - Auto Layout
  - Component
  - Prototype
- Figma編集画面風のヒーローを表示する。
- ヒーローは縦に長くなりすぎないようにする。
- 目次から各セクションへ移動できる。
- 下部に収益化導線を置く。

### 6.2 用語集

- 用語を以下の分類で整理する。
  - 最初に出会う基本
  - 図形・文字・画像
  - 位置・余白・サイズ
  - Auto Layout
  - Component
  - Prototype
  - 共有・確認
- 各用語カードに以下を表示する。
  - 英語用語
  - カタカナ読み
  - 短い説明
  - 画面で見る場所
  - 使う操作
  - ショートカット
  - 表示場所マップ
  - 実画面または図解

### 6.3 ショートカット

- 最初に使うショートカットを3分類で表示する。
  - 作る
  - 整える
  - 見る・移動する
- 狭い画面で見切れないこと。
- 縦に長くなりすぎないこと。
- MacとWindowsのキーを並べて確認できること。

### 6.4 無料チェックリスト

- `free-checklist.html` として生成する。
- Figma初心者が自分の理解度を確認できる。
- PDF教材ページへ誘導する。

### 6.5 教材・おすすめ商品ページ

- `products.html` として生成する。
- PDF教材とFigma練習テンプレートを掲載する。
- おすすめ教材・道具のアフィリエイト枠を掲載する。
- レッスン商品は掲載しない。

### 6.6 アフィリエイト

- トップページに「おすすめ教材・道具」セクションを表示する。
- 広告表記を表示する。
- リンクには `rel="sponsored noopener"` を付ける。
- プライバシーポリシーにアフィリエイト報酬の可能性を明記する。
- 実運用時は楽天アフィリエイト、Amazonアソシエイト等の専用リンクへ差し替える。

## 7. 非機能要件

### アクセシビリティ

- `lang="ja"` を設定する。
- スキップリンクを用意する。
- キーボードフォーカスが見える。
- 色だけに依存しない。
- コントラストを確保する。
- 意味のある見出し構造にする。

### SEO

- `title`、`description`、OGP、canonicalを設定する。
- `robots.txt` と `sitemap.xml` を生成する。
- Google Search Consoleへ登録できる構成にする。

### パフォーマンス

- 静的HTMLとして配信できる。
- 追加のビルド環境なしでも閲覧できる。
- 画像は遅延読み込みする。

### 保守性

- コンテンツは `build_visual_guide.py` から生成する。
- 商品URL、アフィリエイトURL、本番URL、連絡先は定数として管理する。
- 生成後のHTMLを直接編集しない。

## 8. 収益化要件

### 収益目標

- 月2万円

### 収益モデル

1. PDF教材販売
   - 想定価格: 1,500円
   - 月14件で21,000円
   - 主収益

2. Figma練習テンプレート販売
   - 想定価格: 980円
   - PDF購入者向けの追加商品

3. アフィリエイト
   - Figma関連書籍
   - UIデザイン入門書
   - マウス、キーボード、モニターなどの作業環境グッズ
   - 補助収益

### 売らないもの

- 個別レッスン
- 30分相談
- 画面添削
- 継続サポート

## 9. 公開要件

- 公開先候補
  - Cloudflare Pages
  - Netlify
  - Vercel
  - GitHub Pages
- 公開前に `SITE_URL` を本番URLへ差し替える。
- `CONTACT_EMAIL` を実メールへ差し替える。
- `STARTER_PRODUCT_URL` を入口商品の販売URLへ差し替える。
- `BUNDLE_PRODUCT_URL` を主商品の販売URLへ差し替える。
- `PRACTICE_PRODUCT_URL` を追加商品の販売URLへ差し替える。
- `AFFILIATE_*_URL` を実際のアフィリエイトリンクへ差し替える。

## 10. 現在の実装状況

### 実装済み

- トップページ
- Figma風ヒーロー
- 用語集
- MECE分類
- 表示場所マップ
- ショートカットUI
- 無料チェックリスト
- 教材・おすすめ商品ページ
- お問い合わせページ
- プライバシーポリシー
- robots.txt
- sitemap.xml
- 収益化CTA
- おすすめ商品セクション
- アフィリエイト広告表記

### 未完了

- 本番URL決定
- 実メール設定
- PDF教材制作
- Figma練習テンプレート制作
- 販売サービス登録
- 実販売URL差し替え
- 実アフィリエイトリンク差し替え
- OGP画像作成
- 本番公開
- Search Console登録

## 11. ファイル構成

```text
学習-Figma/
  build_visual_guide.py
  index.html
  figma_beginner_words_visual.html
  products.html
  free-checklist.html
  privacy.html
  contact.html
  robots.txt
  sitemap.xml
  favicon.svg
  figma_beginner_words.md
  images/
  _docs/
    00_index.md
    01_requirements/
      requirements.md
    02_design/
      learning_site_template.md
      monetization_system.md
      pdf_layout_plan.md
      pdf_product_plan.md
      web_site_structure.md
    04_research/
    07_outputs/
      launch_checklist.md
      new_learning_site_brief_template.md
      pdf_material_draft.md
    99_archive/
```

## 12. 次の優先タスク

1. PDF教材の本文初稿を完成させる。
2. PDF教材のレイアウトと図解方針を決める。
3. 販売サービスを決める。
4. PDF商品を登録する。
5. `STARTER_PRODUCT_URL`、`BUNDLE_PRODUCT_URL`、`PRACTICE_PRODUCT_URL` を差し替える。
6. アフィリエイト専用リンクを発行する。
7. `AFFILIATE_*_URL` を差し替える。
8. 本番URLと連絡先を差し替える。
9. 公開する。
10. Search Consoleに登録する。
