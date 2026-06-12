# Figma初心者のための用語と操作の最初の一冊

## このPDFの使い方

このPDFは、Figmaの用語を暗記するための教材ではありません。Figmaを開いたまま、分からない言葉に出会ったときに戻ってくるための確認用教材です。

最初は、次の3つだけ意識してください。

- どこに表示される言葉か
- 何を操作するときに使う言葉か
- 似ている言葉と何が違うか

## 1. Figma画面の全体像

Figmaの画面は、大きく分けると次の4つで考えると理解しやすくなります。

| 場所 | 役割 | ここで見るもの |
|---|---|---|
| Toolbar | 作成・移動・拡大などの道具 | Move、Frame、Shape、Text |
| Canvas | デザインを置く場所 | Frame、Object、Prototypeの線 |
| Layers panel | 重なり順を見る場所 | Frame、Layer、Group、Component |
| Design panel | 見た目を調整する場所 | Fill、Stroke、Auto Layout、Size |

初心者は、すべての機能を一度に覚える必要はありません。まずは「左で重なりを見る」「中央で作る」「右で見た目を直す」と覚えるだけで十分です。

## 2. まず覚える基本

| 用語 | 読み方 | 意味 | 画面で見る場所 |
|---|---|---|---|
| Canvas | キャンバス | デザインを置く広い作業場所 | 中央 |
| Frame | フレーム | 画面やパーツを入れる箱 | Canvas、Layers |
| Object | オブジェクト | 図形・文字・画像など置いたもの | Canvas、Layers |
| Layer | レイヤー | オブジェクトの重なり順 | Layers panel |
| Group | グループ | 複数要素をまとめたもの | Layers panel |
| Selection | セレクション | いま選んでいるもの | Canvas、右パネル |

### Frame

Frameは、画面やパーツを入れる箱です。スマホアプリならiPhone画面、Webサイトならページ全体をFrameとして作ります。

Frameを作らずに図形だけを置き始めると、あとから画面サイズや配置を整理しにくくなります。最初にFrameを作り、その中にTextやRectangleを置くのが基本です。

### Layer

Layerは、左側のLayers panelに表示される重なり順です。上にあるLayerほど前面、下にあるLayerほど背面に表示されます。

見た目は中央のCanvasで確認し、構造は左のLayers panelで確認します。

## 3. 図形・文字・画像

| 用語 | 読み方 | 使う場面 |
|---|---|---|
| Rectangle | レクタングル | ボタン、カード、背景 |
| Ellipse | エリプス | 丸いアイコン、プロフィール画像 |
| Text | テキスト | 見出し、本文、ボタンラベル |
| Image | イメージ | 写真、ロゴ、サムネイル |
| Fill | フィル | 中の色を変える |
| Stroke | ストローク | 外側の線をつける |
| Corner Radius | コーナーレイディアス | 角丸を調整する |
| Opacity | オパシティ | 透明度を調整する |

### FillとStroke

Fillは中の色、Strokeは外側の線です。ボタンを青くするならFill、入力欄に枠をつけるならStrokeを使います。

## 4. 位置・余白・サイズ

| 用語 | 読み方 | 意味 |
|---|---|---|
| Align | アライン | 左揃え、中央揃え、右揃え |
| Distribute | ディストリビュート | 複数要素を均等配置する |
| Spacing | スペーシング | 要素同士の間隔 |
| Padding | パディング | 箱の内側の余白 |
| Width | ウィズ | 横幅 |
| Height | ハイト | 高さ |
| X / Y | エックス / ワイ | Canvas上の位置 |

### PaddingとSpacing

Paddingは箱の内側の余白です。ボタンの文字とボタンの端の距離がPaddingです。

Spacingは要素同士の間隔です。ボタンと説明文の距離、カード同士の距離などがSpacingです。

## 5. Auto Layout

Auto Layoutは、要素を並べるルールです。Figma初心者が難しく感じやすい機能ですが、最初は次の4つだけ見れば十分です。

| 用語 | 読み方 | 意味 |
|---|---|---|
| Flow | フロー | 並ぶ方向の考え方 |
| Direction | ディレクション | 横並びか縦並びか |
| Gap | ギャップ | 要素同士の間隔 |
| Padding | パディング | 内側の余白 |
| Resizing | リサイズ | サイズの変わり方 |
| Hug | ハグ | 中身に合わせる |
| Fill | フィル | 親の幅に合わせる |
| Fixed | フィクスト | サイズを固定する |

### 最初の理解

Auto Layoutは「きれいに並べる」「文字量が変わっても崩れにくくする」「同じ余白を保つ」ために使います。

ボタンの文字を「ログイン」から「無料ではじめる」に変えたとき、ボタン幅を手で直さずに済むのがAuto Layoutの分かりやすい利点です。

## 6. Component

Componentは、何度も使うパーツの原本です。ボタン、カード、ヘッダー、アイコンなどに使います。

| 用語 | 読み方 | 意味 |
|---|---|---|
| Component | コンポーネント | 再利用する原本パーツ |
| Main component | メインコンポーネント | 原本そのもの |
| Instance | インスタンス | 原本から作ったコピー |
| Variant | バリアント | 状態違いのComponent |
| Property | プロパティ | 変更できる項目 |

### ComponentとInstance

Componentは原本、Instanceはコピーです。原本を直すと、コピー側にも変更を反映できます。

ただし、Instanceはすべてが完全固定ではありません。ボタンの文字など、個別に変えてよい部分もあります。

## 7. Prototype

Prototypeは、静止画のデザインに動きをつける機能です。

| 用語 | 読み方 | 意味 |
|---|---|---|
| Prototype | プロトタイプ | 画面遷移や動きを作る機能 |
| Interaction | インタラクション | 操作と結果の設定 |
| Trigger | トリガー | 動きが始まるきっかけ |
| Action | アクション | 起こす動き |
| Transition | トランジション | 切り替わり方 |
| Flow | フロー | 再生開始地点 |

### TriggerとAction

Triggerは「いつ」、Actionは「何が起きるか」です。

例:

- Trigger: On click
- Action: Navigate to
- 結果: クリックしたら別のFrameへ移動する

## 8. 最初に覚えるショートカット

| 目的 | Mac | Windows | 操作 |
|---|---|---|---|
| Frameを作る | F | F | Frame tool |
| Textを作る | T | T | Text tool |
| 四角形を作る | R | R | Rectangle |
| 拡大縮小 | Z | Z | Zoom |
| 複製 | Option + Drag | Alt + Drag | Duplicate |
| グループ化 | Command + G | Ctrl + G | Group |
| Auto Layout | Shift + A | Shift + A | Add Auto Layout |
| Component化 | Option + Command + K | Alt + Ctrl + K | Create Component |
| Prototype再生 | Command + Option + Enter | Ctrl + Alt + Enter | Present |

最初から大量に覚える必要はありません。Frame、Text、Rectangle、Shift + A の4つだけでも、練習は始められます。

## 9. 練習課題: ログイン画面を作る

### 完成イメージ

スマホサイズのFrameに、タイトル、メールアドレス入力欄、パスワード入力欄、ログインボタンを配置します。最後にログインボタンを押すとホーム画面へ移動するPrototypeを作ります。

### 手順

1. Frame toolでスマホ用Frameを作る。
2. Text toolで「ログイン」と入力する。
3. Rectangleで入力欄を2つ作る。
4. Fillを白、Strokeを薄いグレーにする。
5. RectangleとTextでログインボタンを作る。
6. ボタンにShift + AでAuto Layoutをつける。
7. GapとPaddingを調整する。
8. ボタンをComponentにする。
9. ホーム画面用のFrameをもう1つ作る。
10. Prototype tabでログインボタンからホームFrameへつなぐ。

### 確認ポイント

- Frameの中に要素が入っているか。
- Layers panelで重なり順が見やすいか。
- 入力欄の幅と位置が揃っているか。
- ボタンの中の文字と端の距離が揃っているか。
- Prototypeを再生して画面遷移できるか。

## 10. 理解度チェック

- Canvas、Frame、Layerの違いを説明できる。
- FillとStrokeの違いを説明できる。
- PaddingとSpacingの違いを説明できる。
- Auto LayoutのGapとPaddingを見つけられる。
- Hug、Fill、Fixedの違いを説明できる。
- ComponentとInstanceの違いを説明できる。
- TriggerとActionの違いを説明できる。
- Shift + AでAuto Layoutを追加できる。
- Componentを作成できる。
- Prototypeで2つのFrameをつなげられる。

## 11. 次にやること

このPDFを読み終えたら、次は実際にFigmaファイルを触りながら練習してください。

おすすめの順番:

1. ログイン画面をもう一度作る。
2. ボタンの文字を変えてAuto Layoutの動きを確認する。
3. ボタンをComponentにして、Instanceを3つ作る。
4. 通常、押下、無効のVariantを作る。
5. ログイン画面からホーム画面へPrototypeをつなぐ。

## 奥付

教材名: Figma初心者のための用語と操作の最初の一冊

対象: Figmaを始めたばかりの初心者

形式: PDF教材

注意: Figmaの画面や機能名は変更される場合があります。実際の画面と異なる場合は、Figma上の最新UIを優先してください。
