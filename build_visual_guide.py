from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figma_beginner_words_visual.html"
INDEX_OUT = ROOT / "index.html"
PRIVACY_OUT = ROOT / "privacy.html"
CONTACT_OUT = ROOT / "contact.html"
PRODUCTS_OUT = ROOT / "products.html"
FREE_CHECKLIST_OUT = ROOT / "free-checklist.html"
ROBOTS_OUT = ROOT / "robots.txt"
SITEMAP_OUT = ROOT / "sitemap.xml"

SITE_TITLE = "完全初心者向け Figma用語 図解つき"
SITE_DESCRIPTION = "Figma初心者向けに、Frame、Auto Layout、Component、Prototypeなどの用語を実画面・表示場所マップ・ショートカット付きで学べる日本語教材です。"
SITE_URL = "https://rt0kuda.github.io/learning-figma/"
CONTACT_EMAIL = "hello@example.com"
STARTER_PRODUCT_URL = "products.html#starter"
BUNDLE_PRODUCT_URL = "products.html#bundle"
PRACTICE_PRODUCT_URL = "products.html#practice"
FREE_CHECKLIST_URL = "free-checklist.html"
AFFILIATE_FIGMA_BOOK_URL = "https://books.rakuten.co.jp/rb/17303794/"
AFFILIATE_DESIGN_BOOKS_URL = "https://search.rakuten.co.jp/search/mall/UI%E3%83%87%E3%82%B6%E3%82%A4%E3%83%B3+%E6%9C%AC/"
AFFILIATE_WORK_GEAR_URL = "https://search.rakuten.co.jp/search/mall/%E3%83%9E%E3%82%A6%E3%82%B9+%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89+%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC/"

READINGS = {
    "Auto Layout": "オートレイアウト",
    "Nested Auto Layout": "ネストしたオートレイアウト",
    "Component property": "コンポーネント・プロパティ",
    "Variant property": "バリアント・プロパティ",
    "Instance swap property": "インスタンス・スワップ・プロパティ",
    "Text property": "テキスト・プロパティ",
    "Boolean property": "ブーリアン・プロパティ",
    "Slot property": "スロット・プロパティ",
    "Main component": "メイン・コンポーネント",
    "Component set": "コンポーネント・セット",
    "Fill container": "フィル・コンテナ",
    "Hug contents": "ハグ・コンテンツ",
    "Fixed size": "フィックスド・サイズ",
    "Version history": "バージョン履歴",
    "Horizontal flow": "ホリゾンタル・フロー",
    "Vertical flow": "バーティカル・フロー",
    "Grid flow": "グリッド・フロー",
    "Corner Radius": "コーナー・レイディアス",
    "Dev Mode": "デブモード",
    "Auto layout": "オートレイアウト",
    "Nesting": "ネスティング",
    "Click": "クリック",
    "Hover": "ホバー",
    "Drag": "ドラッグ",
    "Navigate": "ナビゲート",
    "Back": "バック",
    "Animation": "アニメーション",
    "PNG": "ピーエヌジー",
    "JPG": "ジェイペグ",
    "SVG": "エスブイジー",
    "PDF": "ピーディーエフ",
    "true": "トゥルー",
    "false": "フォルス",
    "default": "デフォルト",
    "hover": "ホバー",
    "disabled": "ディセーブルド",
    "size": "サイズ",
    "state": "ステート",
    "color": "カラー",
    "Dev": "デブモード",
    "Canvas": "キャンバス",
    "Frame": "フレーム",
    "Object": "オブジェクト",
    "Layer": "レイヤー",
    "Layers": "レイヤーズ",
    "Group": "グループ",
    "Selection": "セレクション",
    "Rectangle": "レクタングル",
    "Ellipse": "エリプス",
    "Line": "ライン",
    "Text": "テキスト",
    "Image": "イメージ",
    "Fill": "フィル",
    "Stroke": "ストローク",
    "Opacity": "オパシティ",
    "Align": "アライン",
    "Alignment": "アラインメント",
    "Distribute": "ディストリビュート",
    "Distribution": "ディストリビューション",
    "Spacing": "スペーシング",
    "Padding": "パディング",
    "Margin": "マージン",
    "Width": "ウィズ",
    "Height": "ハイト",
    "Flow": "フロー",
    "Wrap": "ラップ",
    "Resizing": "リサイズ",
    "Gap": "ギャップ",
    "Component": "コンポーネント",
    "Instance": "インスタンス",
    "Variant": "バリアント",
    "Override": "オーバーライド",
    "Prototype": "プロトタイプ",
    "Interaction": "インタラクション",
    "Trigger": "トリガー",
    "Action": "アクション",
    "Transition": "トランジション",
    "Share": "シェア",
    "Comment": "コメント",
    "Export": "エクスポート",
    "Design": "デザイン",
    "Properties": "プロパティ",
    "Core": "コア",
    "Variation": "バリエーション",
    "Structure": "ストラクチャー",
    "Editable props": "エディタブル・プロップス",
    "Instance changes": "インスタンス・チェンジ",
    "Horizontal": "ホリゾンタル",
    "Vertical": "バーティカル",
    "Grid": "グリッド",
    "Fixed": "フィックスド",
    "Hug": "ハグ",
    "Boolean": "ブーリアン",
    "Slot": "スロット",
    "File": "ファイル",
    "Toolbar": "ツールバー",
}

TERMS = [
    {
        "section": "最初に出会う基本",
        "items": [
            ("Canvas", "キャンバス", "デザインを置く広い作業場所。まずここにFrameを置きます。", "canvas"),
            ("Frame", "フレーム", "画面やパーツの入れ物。スマホ画面やWebページの土台です。", "frame"),
            ("Object", "オブジェクト", "図形・文字・画像など、Figmaに置いた一つひとつの要素です。", "object"),
            ("Layer", "レイヤー", "左パネルに並ぶ重なり順。上のLayerほど手前に見えます。", "layer"),
            ("Group", "グループ", "複数のObjectをまとめて一緒に動かすための束です。", "group"),
            ("Selection", "セレクション", "いま選んでいる状態。青い枠がついたら選択中です。", "selection"),
        ],
    },
    {
        "section": "図形・文字・画像",
        "items": [
            ("Rectangle", "レクタングル", "四角形。ボタン、カード、入力欄、背景によく使います。", "rectangle"),
            ("Ellipse", "エリプス", "円や楕円。プロフィール画像やアイコン背景に使います。", "ellipse"),
            ("Line", "ライン", "線。区切り線、矢印、装飾に使います。", "line"),
            ("Text", "テキスト", "文字。見出し、本文、ボタン内のラベルを作ります。", "text"),
            ("Image", "イメージ", "写真やロゴなどの画像素材です。ドラッグ&ドロップでも置けます。", "image"),
            ("Fill", "フィル", "中の色。ボタンの青、背景の白などを決めます。", "fill"),
            ("Stroke", "ストローク", "外側の線。カードや入力欄の枠線です。", "stroke"),
            ("Corner Radius", "コーナー・レイディアス", "角丸。数値を大きくすると角が丸くなります。", "radius"),
            ("Opacity", "オパシティ", "不透明度。100%はくっきり、低くすると透けます。", "opacity"),
        ],
    },
    {
        "section": "位置・余白・サイズ",
        "items": [
            ("Align", "アライン", "整列。左揃え、中央揃え、右揃えを一発で整えます。", "align"),
            ("Distribute", "ディストリビュート", "均等配置。複数要素の間隔を同じにします。", "distribute"),
            ("Spacing", "スペーシング", "要素と要素の間隔です。余白の気持ちよさを作ります。", "spacing"),
            ("Padding", "パディング", "箱の内側の余白。ボタン文字と端の距離です。", "padding"),
            ("Margin", "マージン", "箱の外側の余白。他の要素との距離です。", "margin"),
            ("Width", "ウィズ", "横幅。右パネルのWで確認します。", "width"),
            ("Height", "ハイト", "高さ。右パネルのHで確認します。", "height"),
            ("X / Y", "エックス・ワイ", "Canvas上の位置。Xは横、Yは縦の座標です。", "xy"),
        ],
    },
    {
        "section": "Auto Layout",
        "items": [
            ("Auto Layout", "オートレイアウト", "Frame内の要素を自動で並べ、余白とサイズ変化を管理する仕組みです。", "autolayout"),
            ("Flow", "フロー", "子要素をどの方向・構造で並べるかを決める設定です。", "flow-al"),
            ("Horizontal flow", "ホリゾンタル・フロー", "子要素を横方向、つまりx軸に沿って並べるFlowです。", "horizontal-flow"),
            ("Vertical flow", "バーティカル・フロー", "子要素を縦方向、つまりy軸に沿って並べるFlowです。", "vertical-flow"),
            ("Grid flow", "グリッド・フロー", "行と列で二次元に子要素を配置するFlowです。", "grid-flow"),
            ("Wrap", "ラップ", "横並びの要素が収まらないとき、次の行へ折り返す設定です。", "wrap"),
            ("Alignment", "アラインメント", "Auto Layout内で子要素を上・中央・下、左・中央・右などに寄せる設定です。", "alignment-al"),
            ("Resizing", "リサイズ", "親Frameや子要素がサイズ変更されたときの伸び縮みルールです。", "resizing"),
            ("Hug contents", "ハグ・コンテンツ", "中身の大きさに合わせてFrameが縮んだり伸びたりします。", "hug"),
            ("Fill container", "フィル・コンテナ", "子要素が親Frameの空き幅や高さを埋めるように広がります。", "fillcontainer"),
            ("Fixed size", "フィックスド・サイズ", "決めた幅や高さを保ち、内容や親の変化に合わせて伸縮しません。", "fixed"),
            ("Gap", "ギャップ", "Auto Layout内の子要素同士の間隔です。", "gap"),
            ("Padding", "パディング", "親Frameの端と子要素の間にある内側余白です。", "padding-al"),
            ("Nested Auto Layout", "ネストしたオートレイアウト", "Auto Layout Frameの中に別のAuto Layout Frameを入れて、複雑な画面を組む方法です。", "nested-autolayout"),
        ],
    },
    {
        "section": "Component",
        "items": [
            ("Component", "コンポーネント", "再利用できるUI部品です。ボタン、カード、アイコンなどをComponent化します。", "component"),
            ("Main component", "メイン・コンポーネント", "Componentの原本です。ここを変えるとInstanceへ反映できます。", "main-component"),
            ("Instance", "インスタンス", "Main componentから作ったコピーです。画面上では通常このInstanceを配置します。", "instance"),
            ("Component set", "コンポーネント・セット", "複数のVariantをまとめる紫の点線コンテナです。", "component-set"),
            ("Variant", "バリアント", "同じComponentの状態違いです。例: default、hover、disabled。", "variant"),
            ("Variant property", "バリアント・プロパティ", "Variantを分類する軸です。例: size、state、color。", "variant-property"),
            ("Component property", "コンポーネント・プロパティ", "Instance側で変更してよい項目を右パネルに出す仕組みです。", "component-property"),
            ("Text property", "テキスト・プロパティ", "Instance側でラベルや文言を差し替えられる設定です。", "text-property"),
            ("Boolean property", "ブーリアン・プロパティ", "アイコンなどの表示・非表示をtrue/falseで切り替える設定です。", "boolean-property"),
            ("Instance swap property", "インスタンス・スワップ", "中に入っているアイコンなどのInstanceを別のものに差し替える設定です。", "instance-swap"),
            ("Slot property", "スロット・プロパティ", "Instanceの中に自由にコンテンツを追加・配置できる領域です。", "slot-property"),
            ("Override", "オーバーライド", "Instance側で文字、色、表示状態などを原本と違う値に変えることです。", "override"),
        ],
    },
    {
        "section": "Prototype",
        "items": [
            ("Prototype", "プロトタイプ", "クリックしたら画面が動く、という体験を作る機能です。", "prototype"),
            ("Interaction", "インタラクション", "操作と結果の組み合わせ。Click → Navigateなど。", "interaction"),
            ("Trigger", "トリガー", "動き出すきっかけ。Click、Hover、Dragなど。", "trigger"),
            ("Action", "アクション", "起こす動き。別画面へ移動、戻る、重ねて表示など。", "action"),
            ("Transition", "トランジション", "画面の切り替わり方。ふわっと、スライドなど。", "transition"),
            ("Flow", "フロー", "プロトタイプの開始地点。再生ボタンでここから始まります。", "flow"),
        ],
    },
    {
        "section": "共有・確認",
        "items": [
            ("Share", "シェア", "ファイルやプロトタイプを他の人に共有します。", "share"),
            ("Comment", "コメント", "画面上に修正依頼やメモを残します。", "comment"),
            ("Dev Mode", "デブモード", "開発者が色・サイズ・余白を確認しやすい表示です。", "devmode"),
            ("Export", "エクスポート", "PNG、JPG、SVG、PDFなどで書き出します。", "export"),
            ("Version history", "バージョン履歴", "過去の状態を見たり戻したりできます。", "history"),
        ],
    },
]

SCREENSHOTS = [
    {
        "title": "Auto Layoutの右パネル",
        "body": "選択中のFrameにAuto layoutが入ると、右パネルでFlow、Resizing、Gap、Paddingを調整できます。",
        "src": "https://help.figma.com/hc/article_attachments/38750817443351",
        "source": "Figma Learn: Create a simple button component",
    },
    {
        "title": "Component作成ボタン",
        "body": "右パネル上部のComponentアイコンから原本パーツを作れます。ショートカットでも作成できます。",
        "src": "https://help.figma.com/hc/article_attachments/38750833461015",
        "source": "Figma Learn: Create a simple button component",
    },
    {
        "title": "ショートカット一覧パネル",
        "body": "Figma内のショートカットパネルでは、カテゴリ別にキー操作を確認できます。",
        "src": "https://help.figma.com/hc/article_attachments/33846811650455",
        "source": "Figma Learn: Use Figma products with a keyboard",
    },
]

SHORTCUT_GROUPS = [
    {
        "title": "作る",
        "items": [
            ("Frameを作る", "F", "F"),
            ("Textを作る", "T", "T"),
            ("Rectangleを作る", "R", "R"),
            ("Ellipseを作る", "O", "O"),
            ("Lineを作る", "L", "L"),
        ],
    },
    {
        "title": "整える",
        "items": [
            ("Auto Layoutを追加", "Shift A", "Shift A"),
            ("複製する", "Command D", "Ctrl D"),
            ("グループ化", "Command G", "Ctrl G"),
            ("グループ解除", "Shift Command G", "Shift Ctrl G"),
            ("Componentにする", "Option Command K", "Ctrl Alt K"),
        ],
    },
    {
        "title": "見る・移動する",
        "items": [
            ("ズームイン/アウト", "Command + / -", "Ctrl + / -"),
            ("キャンバスを速く移動", "Shift + Arrow", "Shift + Arrow"),
            ("キーボード選択", "Option Space", "Ctrl Space"),
            ("ショートカット一覧を開く", "Control Shift ?", "Ctrl Shift ?"),
        ],
    },
]

SECTION_INTROS = {
    "最初に出会う基本": "Figmaを開いた直後に見る場所と、選択・重なり・まとまりの考え方を押さえます。",
    "図形・文字・画像": "画面を作るための素材です。まずはショートカットで素早く置ける状態を目指します。",
    "位置・余白・サイズ": "見た目を整える操作です。余白と整列を理解すると、画面が急に作りやすくなります。",
    "Auto Layout": "Auto Layoutは、Flow、Spacing、Resizing、Nestingに分けると整理しやすいです。",
    "Component": "Componentは、原本、コピー、状態違い、変更可能な項目に分けると理解しやすいです。",
    "Prototype": "静止画の画面にクリック後の動きを足します。画面遷移の説明や確認に使います。",
    "共有・確認": "他の人に見せる、コメントをもらう、開発者が値を確認するための機能です。",
}

MECE_GROUPS = [
    {
        "title": "Auto Layout",
        "lead": "Frame内の並び・余白・伸縮を管理する機能。",
        "groups": [
            ("Flow", "並び方の種類。Horizontalは横、Verticalは縦、Gridは行列、Wrapは折り返しです。"),
            ("Spacing", "要素まわりの距離。Gapは要素同士、Paddingは内側の余白です。"),
            ("Resizing", "サイズの変わり方。Hug contents、Fill container、Fixed sizeで調整します。"),
            ("Structure", "入れ子構造。Nested Auto Layoutで複雑な画面を小さなまとまりに分けます。"),
        ],
    },
    {
        "title": "Component",
        "lead": "UI部品を再利用し、状態や変更可能項目を管理する機能。",
        "groups": [
            ("Core", "Main component / Instance"),
            ("Variation", "Component set / Variant / Variant property"),
            ("Editable props", "Text / Boolean / Instance swap / Slot"),
            ("Instance changes", "Override"),
        ],
    },
]

SECTION_IDS = {
    "最初に出会う基本": "basic",
    "図形・文字・画像": "create",
    "位置・余白・サイズ": "layout",
    "Auto Layout": "auto-layout",
    "Component": "component",
    "Prototype": "prototype",
    "共有・確認": "review",
}

TERM_DETAILS = {
    "canvas": ("まず覚える", "中央の広い作業エリア", "FrameやObjectを配置する", "-"),
    "frame": ("まず覚える", "ツールバーのFrame、または右パネルのFrame設定", "画面やカードの土台を作る", "F"),
    "object": ("まず覚える", "Canvas上に置いた図形・文字・画像", "選択して移動、色変更、サイズ変更する", "クリックで選択"),
    "layer": ("まず覚える", "左パネル", "重なり順や親子関係を確認する", "-"),
    "group": ("あとでよい", "左パネル、または選択中の複数Object", "複数Objectをまとめて動かす", "Command G / Ctrl G"),
    "selection": ("まず覚える", "青い枠が付いたObject", "編集対象を決める", "クリック / Shiftクリック"),
    "rectangle": ("まず覚える", "ツールバーのShape", "ボタン、カード、入力欄を作る", "R"),
    "ellipse": ("あとでよい", "ツールバーのShape", "丸いアイコン背景やプロフィール画像を作る", "O"),
    "line": ("あとでよい", "ツールバーのLine", "区切り線や矢印の元を作る", "L"),
    "text": ("まず覚える", "ツールバーのText", "見出し、本文、ボタンラベルを書く", "T"),
    "image": ("あとでよい", "Canvasへドラッグ、またはFillのImage", "写真やロゴを配置する", "ドラッグ&ドロップ"),
    "fill": ("まず覚える", "右パネルのFill", "中の色や画像を変える", "-"),
    "stroke": ("まず覚える", "右パネルのStroke", "枠線を付ける、線の太さを変える", "-"),
    "radius": ("まず覚える", "右パネルのCorner radius", "角を丸くする", "-"),
    "opacity": ("あとでよい", "右パネルのOpacity", "透け具合を調整する", "-"),
    "align": ("まず覚える", "右パネル上部のAlignment", "複数要素を揃える", "Option W/A/S/D など"),
    "distribute": ("あとでよい", "右パネル上部のDistribution", "複数要素の間隔を均等にする", "-"),
    "spacing": ("まず覚える", "選択中の要素間の赤い距離表示", "要素同士の距離を見る", "Optionを押しながら確認"),
    "padding": ("まず覚える", "Auto LayoutのPadding", "箱の内側の余白を作る", "Shift A後に調整"),
    "margin": ("あとでよい", "Figmaでは主に要素間のSpacingとして扱う", "外側の余白を設計する", "-"),
    "width": ("まず覚える", "右パネルのW", "横幅を確認・変更する", "-"),
    "height": ("まず覚える", "右パネルのH", "高さを確認・変更する", "-"),
    "xy": ("あとでよい", "右パネルのX/Y", "Canvas上の位置を数値で調整する", "-"),
    "autolayout": ("最重要", "右パネルのAuto layout", "中身に合わせて並びと余白を管理する", "Shift A"),
    "flow-al": ("最重要", "Auto LayoutのFlow", "横・縦・グリッドの並び方を選ぶ", "-"),
    "horizontal-flow": ("まず覚える", "Auto LayoutのFlow", "ボタン列、ナビ、タグ列を横に並べる", "-"),
    "vertical-flow": ("まず覚える", "Auto LayoutのFlow", "リスト、カード本文、フォーム項目を縦に並べる", "-"),
    "grid-flow": ("あとでよい", "Auto LayoutのFlow", "カード一覧やダッシュボードを行列で並べる", "-"),
    "wrap": ("あとでよい", "Auto LayoutのFlow", "タグやチップを折り返して並べる", "-"),
    "alignment-al": ("まず覚える", "Auto LayoutのAlignment", "中の要素を左・中央・右、上・中央・下へ寄せる", "-"),
    "resizing": ("最重要", "右パネルのResizing", "親子のサイズ変化ルールを決める", "-"),
    "gap": ("まず覚える", "Auto LayoutのGap", "中の要素同士の間隔を決める", "-"),
    "hug": ("まず覚える", "右パネルのResizing", "中身に合わせて箱を伸び縮みさせる", "-"),
    "fillcontainer": ("あとでよい", "右パネルのResizing", "親Frameの幅いっぱいに広げる", "-"),
    "fixed": ("あとでよい", "右パネルのResizing", "サイズを固定する", "-"),
    "padding-al": ("最重要", "Auto LayoutのPadding", "親Frameの端と子要素の距離を決める", "-"),
    "nested-autolayout": ("あとでよい", "CanvasとLayersパネル", "複数のAuto Layoutを組み合わせて画面全体を作る", "-"),
    "component": ("最重要", "右パネル上部、またはツールバー", "再利用する原本パーツを作る", "Option Command K / Ctrl Alt K"),
    "main-component": ("最重要", "紫のひし形が付いた原本", "全Instanceへ反映したい変更を入れる", "Option Command K / Ctrl Alt K"),
    "instance": ("まず覚える", "Componentから複製したObject", "原本の変更を受けながら個別調整する", "-"),
    "component-set": ("あとでよい", "紫の点線で囲まれたVariantのまとまり", "状態違いのComponentをまとめる", "-"),
    "variant": ("あとでよい", "Component set内", "通常、Hover、Disabledなど状態違いをまとめる", "-"),
    "variant-property": ("あとでよい", "右パネルのVariant properties", "size、state、colorなどの分類軸を作る", "-"),
    "component-property": ("あとでよい", "右パネルのProperties", "Instanceで変更してよい項目を整理する", "-"),
    "text-property": ("あとでよい", "Textレイヤーのプロパティ", "ボタンラベルなどの文字だけ差し替える", "-"),
    "boolean-property": ("あとでよい", "Layer visibilityのプロパティ", "アイコンの表示・非表示を切り替える", "-"),
    "instance-swap": ("あとでよい", "Instance swap property", "アイコンやサブパーツを差し替える", "-"),
    "slot-property": ("あとでよい", "Component properties", "Instance内に自由なコンテンツ枠を作る", "-"),
    "override": ("まず覚える", "Instance側の右パネル", "Instanceだけ文字や表示状態を変える", "-"),
    "property": ("あとでよい", "右パネルのComponent properties", "文字や表示状態を切り替える", "-"),
    "prototype": ("まず覚える", "右パネルのPrototypeタブ", "画面同士をつなぐ", "-"),
    "interaction": ("まず覚える", "PrototypeタブのInteraction details", "操作と結果を設定する", "-"),
    "trigger": ("まず覚える", "InteractionのTrigger", "ClickやHoverなど開始条件を決める", "-"),
    "action": ("まず覚える", "InteractionのAction", "NavigateやBackなど結果を決める", "-"),
    "transition": ("あとでよい", "InteractionのAnimation", "画面遷移の見え方を決める", "-"),
    "flow": ("あとでよい", "PrototypeタブのFlow starting point", "再生開始地点を決める", "-"),
    "share": ("まず覚える", "右上のShare", "リンク共有や権限設定をする", "-"),
    "comment": ("まず覚える", "ツールバーのComment", "修正依頼や確認メモを残す", "C"),
    "devmode": ("あとでよい", "右上のDev Mode", "サイズ、色、余白を開発者向けに確認する", "-"),
    "export": ("まず覚える", "右パネル下部のExport", "PNG/SVG/PDFを書き出す", "-"),
    "history": ("あとでよい", "ファイルメニューのVersion history", "過去の状態を確認・復元する", "-"),
}

LEARNING_STEPS = [
    ("1", "まず見る", "Canvas、Frame、Layerの位置を確認する"),
    ("2", "作ってみる", "Text、Rectangle、Fillで簡単なボタンを作る"),
    ("3", "整える", "Spacing、Padding、Auto Layoutで崩れにくくする"),
    ("4", "共有する", "PrototypeとShareで他の人に見せる"),
]

CTA_ITEMS = [
    ("無料チェック", "0円", "用語の理解、画面上で探せるか、ショートカットを使えるかを確認します。", FREE_CHECKLIST_URL, "まず無料で確認"),
    ("スターターキット", "1,500円想定", "5〜15分の入口チュートリアル、最初の用語、チートシートをまとめた入口商品です。", STARTER_PRODUCT_URL, "作りながら覚える教材を見る"),
    ("練習セット", "2,480円想定", "PDF、練習テンプレート、完成データ、復習チェックリストをまとめた主商品です。", BUNDLE_PRODUCT_URL, "完成データ付きで進める"),
]

PRODUCT_ITEMS = [
    ("starter", "Figma初心者スターターキット", "1,500円", "Figma画面の見方、最初の用語、5〜15分のボタン作成、復習用チートシートをまとめた入口商品です。", STARTER_PRODUCT_URL, "スターターキットを見る"),
    ("bundle", "PDF + Figma練習テンプレートセット", "2,480円", "PDF教材、ログイン画面テンプレート、完成データ、復習チェックリストをまとめた主商品です。", BUNDLE_PRODUCT_URL, "セット内容を見る"),
    ("practice", "Auto Layoutつまずき解消ドリル", "1,200円", "Auto Layout、Component、Prototypeを手を動かして確認する追加課題と完成データです。", PRACTICE_PRODUCT_URL, "ドリルを見る"),
]

AFFILIATE_ITEMS = [
    ("Figma for UIデザイン", "書籍", "Figmaの基本操作、UI設計、Prototype、ハンドオフを本で体系的に確認したい人向け。", AFFILIATE_FIGMA_BOOK_URL, "本を見る"),
    ("UIデザイン入門書", "書籍カテゴリ", "Figma操作だけでなく、余白、配色、情報設計も一緒に学びたい人向け。", AFFILIATE_DESIGN_BOOKS_URL, "関連本を見る"),
    ("作業環境グッズ", "周辺機器", "長時間のFigma作業で使うマウス、キーボード、モニターを探すための入口。", AFFILIATE_WORK_GEAR_URL, "道具を見る"),
]

SCREENSHOT_VISUALS = {
    "canvas": ("https://help.figma.com/hc/article_attachments/26620246056471", "Frame presets with example iPhone 14 Pro Max frame"),
    "frame": ("https://help.figma.com/hc/article_attachments/26620246056471", "Frame presets with example iPhone 14 Pro Max frame"),
    "object": ("https://help.figma.com/hc/article_attachments/26620246060823", "Octagon created using the polygon tool"),
    "layer": ("https://help.figma.com/hc/article_attachments/26978261914391", "Top-level frame in the canvas and layers panel"),
    "group": ("https://help.figma.com/hc/article_attachments/26978261914391", "Top-level frame in the canvas and layers panel"),
    "selection": ("https://help.figma.com/hc/article_attachments/26620246060823", "Selected polygon layer in Figma"),
    "rectangle": ("https://help.figma.com/hc/article_attachments/26620246060823", "Shape layer selected in Figma"),
    "ellipse": ("https://help.figma.com/hc/article_attachments/34210574245783", "Object examples with fill and stroke"),
    "line": ("https://help.figma.com/hc/article_attachments/34210574253207", "Stroke properties adjusted in Figma"),
    "text": ("https://help.figma.com/hc/article_attachments/26620246057751", "Text layer that uses Space Grotesk"),
    "image": ("https://help.figma.com/hc/article_attachments/26620239822359", "Destination card with an image fill"),
    "fill": ("https://help.figma.com/hc/article_attachments/34210565322519", "Adding a layer fill in Figma"),
    "stroke": ("https://help.figma.com/hc/article_attachments/34210574253207", "Adding a stroke fill in Figma"),
    "radius": ("https://help.figma.com/hc/article_attachments/26620246060823", "Appearance settings for a selected shape"),
    "opacity": ("https://help.figma.com/hc/article_attachments/34210565322519", "Fill controls in the right sidebar"),
    "align": ("https://help.figma.com/hc/article_attachments/29799680385559", "Tidy up and distribution example"),
    "distribute": ("https://help.figma.com/hc/article_attachments/29799680385559", "Tidy up and distribution example"),
    "spacing": ("https://help.figma.com/hc/article_attachments/29799680385559", "Spacing after tidy up"),
    "padding": ("https://help.figma.com/hc/article_attachments/38750817443351", "Auto layout padding controls"),
    "margin": ("https://help.figma.com/hc/article_attachments/29799680385559", "Spacing between selected layers"),
    "width": ("https://help.figma.com/hc/article_attachments/26620246056471", "Frame dimensions on canvas"),
    "height": ("https://help.figma.com/hc/article_attachments/26620246056471", "Frame dimensions on canvas"),
    "xy": ("https://help.figma.com/hc/article_attachments/26620246060823", "Position fields in the right sidebar"),
    "autolayout": ("https://help.figma.com/hc/article_attachments/31837633119383", "Auto layout padding handles being adjusted"),
    "flow-al": ("https://help.figma.com/hc/article_attachments/31837628742551", "Auto layout flow controls in the right panel"),
    "horizontal-flow": ("https://help.figma.com/hc/article_attachments/31837628742551", "Horizontal flow controls in auto layout"),
    "vertical-flow": ("https://help.figma.com/hc/article_attachments/31837628742551", "Vertical flow controls in auto layout"),
    "grid-flow": ("https://help.figma.com/hc/article_attachments/31837628742551", "Auto layout flow controls including grid"),
    "wrap": ("https://help.figma.com/hc/article_attachments/31837638883479", "Objects wrapping and gap changing in auto layout"),
    "alignment-al": ("https://help.figma.com/hc/article_attachments/31837633116311", "Auto layout alignment options being changed"),
    "resizing": ("https://help.figma.com/hc/article_attachments/31837767201175", "Objects moving inside an auto layout frame"),
    "direction": ("https://help.figma.com/hc/article_attachments/31837628742551", "Auto layout direction controls in the right panel"),
    "gap": ("https://help.figma.com/hc/article_attachments/31837638883479", "Gap between items changing in an auto layout frame"),
    "hug": ("https://help.figma.com/hc/article_attachments/31837767201175", "Objects moving inside an auto layout frame"),
    "fillcontainer": ("https://help.figma.com/hc/article_attachments/31837633116311", "Auto layout alignment options being changed"),
    "fixed": ("https://help.figma.com/hc/article_attachments/31837638882455", "Stacking order and fixed frame behavior in Figma"),
    "padding-al": ("https://help.figma.com/hc/article_attachments/31837633119383", "Padding handles being adjusted in auto layout"),
    "nested-autolayout": ("https://help.figma.com/hc/article_attachments/31837767201175", "Nested objects moving inside an auto layout frame"),
    "component": ("https://help.figma.com/hc/article_attachments/26976307160215", "Combine as variants command in Figma"),
    "main-component": ("https://help.figma.com/hc/article_attachments/38750833461015", "Create component button in the Figma right panel"),
    "instance": ("https://help.figma.com/hc/article_attachments/20513096282647", "Button variant example in Figma"),
    "component-set": ("https://help.figma.com/hc/article_attachments/26976307160215", "Components combined as variants in Figma"),
    "variant": ("https://help.figma.com/hc/article_attachments/26976307163415", "Add variant control in Figma"),
    "variant-property": ("https://help.figma.com/hc/article_attachments/26976307161879", "Variant properties being named in Figma"),
    "component-property": ("https://help.figma.com/hc/article_attachments/26976307161879", "Component properties being named in Figma"),
    "text-property": ("https://help.figma.com/hc/article_attachments/26976307161879", "Text property controls in Figma"),
    "boolean-property": ("https://help.figma.com/hc/article_attachments/26976307161879", "Boolean property controls in Figma"),
    "instance-swap": ("https://help.figma.com/hc/article_attachments/26976307161879", "Instance swap property controls in Figma"),
    "slot-property": ("https://help.figma.com/hc/article_attachments/26976307161879", "Component property controls in Figma"),
    "override": ("https://help.figma.com/hc/article_attachments/20513096282647", "Instance property values in the right sidebar"),
    "property": ("https://help.figma.com/hc/article_attachments/26976307161879", "Variant properties being named in Figma"),
    "prototype": ("https://help.figma.com/hc/article_attachments/10786146173463", "Prototype connections being created in Figma"),
    "interaction": ("https://help.figma.com/hc/article_attachments/26978261634711", "Prototype interaction details in the right sidebar"),
    "trigger": ("https://help.figma.com/hc/article_attachments/26978261634711", "Prototype trigger and action details in the right sidebar"),
    "action": ("https://help.figma.com/hc/article_attachments/10786146173463", "Prototype connection between frames in Figma"),
    "transition": ("https://help.figma.com/hc/article_attachments/26978261634711", "Prototype animation settings in the interaction panel"),
    "flow": ("https://help.figma.com/hc/article_attachments/26978254346519", "Prototype flows shown from the right sidebar"),
    "share": ("https://help.figma.com/hc/article_attachments/26978254346519", "Copy link and preview actions for a prototype flow"),
    "comment": ("https://help.figma.com/hc/article_attachments/26978261914391", "Figma canvas and sidebar where collaborators review files"),
    "devmode": ("https://help.figma.com/hc/article_attachments/26978261634711", "Property and interaction details shown in the right sidebar"),
    "export": ("https://help.figma.com/hc/article_attachments/26620246060823", "Layer properties in Figma"),
    "history": ("https://help.figma.com/hc/article_attachments/26978261914391", "Figma file canvas and layers panel"),
}

LOCATION_VISUALS = {
    "canvas": ("canvas", "Canvas中央"),
    "frame": ("toolbar", "上部ツールバーのFrame"),
    "object": ("canvas", "Canvas上の選択中Object"),
    "layer": ("left", "左のLayersパネル"),
    "group": ("left", "左のLayersパネル"),
    "selection": ("canvas", "Canvas上の青い選択枠"),
    "rectangle": ("toolbar", "上部ツールバーのShape"),
    "ellipse": ("toolbar", "上部ツールバーのShape"),
    "line": ("toolbar", "上部ツールバーのLine"),
    "text": ("toolbar", "上部ツールバーのText"),
    "image": ("canvas", "Canvasへ配置、または右パネルFill"),
    "fill": ("right-design", "右パネルDesignのFill"),
    "stroke": ("right-design", "右パネルDesignのStroke"),
    "radius": ("right-design", "右パネルDesignのCorner radius"),
    "opacity": ("right-design", "右パネルDesignのOpacity"),
    "align": ("right-design", "右パネルDesignのAlignment"),
    "distribute": ("right-design", "右パネルDesignのAlignment"),
    "spacing": ("canvas", "Canvas上の距離表示"),
    "padding": ("right-auto", "右パネルDesignのAuto layout"),
    "margin": ("canvas", "Canvas上の要素間Spacing"),
    "width": ("right-design", "右パネルDesignのW"),
    "height": ("right-design", "右パネルDesignのH"),
    "xy": ("right-design", "右パネルDesignのX/Y"),
    "autolayout": ("right-auto", "右パネルDesignのAuto layout"),
    "flow-al": ("right-auto", "Auto layout内のFlow"),
    "horizontal-flow": ("right-auto", "Auto layout内のFlow"),
    "vertical-flow": ("right-auto", "Auto layout内のFlow"),
    "grid-flow": ("right-auto", "Auto layout内のFlow"),
    "wrap": ("right-auto", "Auto layout内のWrap"),
    "alignment-al": ("right-auto", "Auto layout内のAlignment"),
    "resizing": ("right-auto", "右パネルDesignのResizing"),
    "gap": ("right-auto", "Auto layout内のGap"),
    "hug": ("right-auto", "ResizingのHug contents"),
    "fillcontainer": ("right-auto", "ResizingのFill container"),
    "fixed": ("right-auto", "ResizingのFixed size"),
    "padding-al": ("right-auto", "Auto layout内のPadding"),
    "nested-autolayout": ("left-canvas", "LayersとCanvasの入れ子構造"),
    "component": ("top-component", "上部または右パネルのComponent"),
    "main-component": ("canvas-component", "Canvas上の紫のComponent原本"),
    "instance": ("canvas-component", "Canvas上のComponentコピー"),
    "component-set": ("canvas-component", "Canvas上のComponent set"),
    "variant": ("right-component", "右パネルのVariant"),
    "variant-property": ("right-component", "右パネルのVariant properties"),
    "component-property": ("right-component", "右パネルのComponent properties"),
    "text-property": ("right-component", "右パネルのText property"),
    "boolean-property": ("right-component", "右パネルのBoolean property"),
    "instance-swap": ("right-component", "右パネルのInstance swap"),
    "slot-property": ("right-component", "右パネルのSlot"),
    "override": ("right-component", "Instance選択時の右パネル"),
    "property": ("right-component", "右パネルのComponent properties"),
    "prototype": ("right-prototype", "右パネルPrototypeタブ"),
    "interaction": ("right-prototype", "PrototypeタブのInteraction"),
    "trigger": ("right-prototype", "PrototypeタブのTrigger"),
    "action": ("right-prototype", "PrototypeタブのAction"),
    "transition": ("right-prototype", "PrototypeタブのAnimation"),
    "flow": ("right-prototype", "PrototypeタブのFlow"),
    "share": ("top-share", "右上のShare"),
    "comment": ("toolbar", "上部ツールバーのComment"),
    "devmode": ("top-dev", "右上のDev Mode"),
    "export": ("right-design", "右パネル下部のExport"),
    "history": ("menu", "FileメニューのVersion history"),
}


def svg(kind: str, title: str) -> str:
    base = f"""
    <svg viewBox="0 0 360 220" role="img" aria-label="{escape(title)}の図解">
      <rect width="360" height="220" rx="18" fill="#f6f7fb"/>
      <rect x="18" y="18" width="324" height="184" rx="14" fill="#fff" stroke="#d9deea"/>
      <rect x="18" y="18" width="324" height="28" rx="14" fill="#172033"/>
      <circle cx="36" cy="32" r="4" fill="#ff6b6b"/><circle cx="52" cy="32" r="4" fill="#ffd166"/><circle cx="68" cy="32" r="4" fill="#06d6a0"/>
      <text x="92" y="37" font-size="11" font-family="Arial, sans-serif" fill="#cbd5e1">Figma 操作イメージ</text>
    """
    parts = {
        "canvas": '<rect x="48" y="72" width="264" height="92" fill="#eef2ff" stroke="#c7d2fe" stroke-dasharray="6 6"/><text x="128" y="124" font-size="18" font-weight="700" fill="#4f46e5">Canvas</text>',
        "frame": '<rect x="126" y="62" width="108" height="136" rx="14" fill="#fff" stroke="#635bff" stroke-width="4"/><text x="149" y="134" font-size="16" font-weight="700" fill="#635bff">Frame</text>',
        "object": '<rect x="86" y="82" width="82" height="52" rx="12" fill="#635bff"/><circle cx="232" cy="108" r="30" fill="#ffb020"/><text x="126" y="174" font-size="14" fill="#334155">置いた要素 = Object</text>',
        "layer": '<rect x="68" y="66" width="224" height="28" rx="7" fill="#eef2ff"/><rect x="88" y="104" width="204" height="28" rx="7" fill="#f8fafc"/><rect x="108" y="142" width="184" height="28" rx="7" fill="#f8fafc"/><text x="92" y="85" font-size="13">▾ Frame</text><text x="112" y="123" font-size="13">Button layer</text><text x="132" y="161" font-size="13">Text layer</text>',
        "group": '<rect x="86" y="78" width="188" height="92" rx="12" fill="none" stroke="#22c55e" stroke-width="3" stroke-dasharray="7 5"/><rect x="110" y="102" width="62" height="42" rx="8" fill="#a7f3d0"/><circle cx="220" cy="123" r="22" fill="#34d399"/><text x="128" y="194" font-size="13" fill="#166534">まとめて動かす</text>',
        "selection": '<rect x="108" y="76" width="144" height="86" rx="12" fill="#ede9fe"/><rect x="104" y="72" width="152" height="94" rx="14" fill="none" stroke="#2563eb" stroke-width="3"/><circle cx="256" cy="72" r="5" fill="#2563eb"/><text x="132" y="194" font-size="13">青枠 = 選択中</text>',
        "rectangle": '<rect x="104" y="76" width="152" height="88" rx="12" fill="#635bff"/><text x="137" y="194" font-size="13">Rキーで四角形</text>',
        "ellipse": '<circle cx="180" cy="118" r="54" fill="#ffb020"/><text x="137" y="194" font-size="13">Oキーで円</text>',
        "line": '<line x1="88" y1="144" x2="272" y2="80" stroke="#635bff" stroke-width="8" stroke-linecap="round"/><text x="134" y="194" font-size="13">Lキーで線</text>',
        "text": '<text x="96" y="122" font-size="34" font-weight="700" fill="#172033">Hello</text><rect x="92" y="82" width="176" height="58" fill="none" stroke="#2563eb"/><text x="136" y="194" font-size="13">Tキーで文字</text>',
        "image": '<rect x="104" y="68" width="152" height="104" rx="12" fill="#dbeafe"/><circle cx="222" cy="98" r="16" fill="#fbbf24"/><path d="M112 162 L160 118 L194 146 L218 126 L250 162 Z" fill="#60a5fa"/><text x="122" y="194" font-size="13">写真を配置する</text>',
        "fill": '<rect x="98" y="72" width="116" height="88" rx="14" fill="#635bff"/><rect x="230" y="78" width="34" height="34" rx="6" fill="#635bff"/><text x="224" y="128" font-size="13">Fill</text>',
        "stroke": '<rect x="104" y="76" width="152" height="88" rx="14" fill="#fff" stroke="#635bff" stroke-width="8"/><text x="132" y="194" font-size="13">外側の線</text>',
        "radius": '<rect x="78" y="84" width="84" height="70" rx="0" fill="#e2e8f0"/><rect x="198" y="84" width="84" height="70" rx="24" fill="#635bff"/><text x="97" y="194" font-size="13">角ばる → 丸くなる</text>',
        "opacity": '<rect x="92" y="78" width="92" height="92" rx="14" fill="#635bff"/><rect x="176" y="78" width="92" height="92" rx="14" fill="#635bff" opacity=".35"/><text x="111" y="194" font-size="13">100% → 35%</text>',
        "align": '<line x1="180" y1="64" x2="180" y2="176" stroke="#94a3b8" stroke-dasharray="5 5"/><rect x="126" y="78" width="108" height="28" rx="7" fill="#635bff"/><rect x="142" y="118" width="76" height="28" rx="7" fill="#7c75ff"/><text x="124" y="194" font-size="13">中央にそろえる</text>',
        "distribute": '<circle cx="92" cy="118" r="24" fill="#635bff"/><circle cx="180" cy="118" r="24" fill="#7c75ff"/><circle cx="268" cy="118" r="24" fill="#a5b4fc"/><line x1="116" y1="118" x2="156" y2="118" stroke="#94a3b8"/><line x1="204" y1="118" x2="244" y2="118" stroke="#94a3b8"/><text x="122" y="194" font-size="13">同じ間隔にする</text>',
        "spacing": '<rect x="84" y="88" width="72" height="60" rx="10" fill="#635bff"/><rect x="204" y="88" width="72" height="60" rx="10" fill="#7c75ff"/><line x1="156" y1="118" x2="204" y2="118" stroke="#ef4444" stroke-width="3"/><text x="164" y="112" font-size="13" fill="#ef4444">48</text>',
        "padding": '<rect x="88" y="76" width="184" height="92" rx="18" fill="#eef2ff" stroke="#635bff" stroke-width="3"/><rect x="130" y="104" width="100" height="36" rx="10" fill="#635bff"/><text x="112" y="194" font-size="13">内側の余白</text>',
        "margin": '<rect x="82" y="68" width="196" height="108" rx="16" fill="none" stroke="#ef4444" stroke-dasharray="6 6"/><rect x="122" y="96" width="116" height="52" rx="12" fill="#635bff"/><text x="112" y="194" font-size="13">外側の余白</text>',
        "width": '<rect x="94" y="82" width="172" height="72" rx="12" fill="#dbeafe"/><line x1="94" y1="168" x2="266" y2="168" stroke="#2563eb" stroke-width="3"/><text x="156" y="194" font-size="13">W 幅</text>',
        "height": '<rect x="132" y="62" width="96" height="122" rx="12" fill="#dbeafe"/><line x1="246" y1="62" x2="246" y2="184" stroke="#2563eb" stroke-width="3"/><text x="154" y="204" font-size="13">H 高さ</text>',
        "xy": '<line x1="88" y1="168" x2="280" y2="168" stroke="#94a3b8"/><line x1="88" y1="168" x2="88" y2="60" stroke="#94a3b8"/><rect x="164" y="92" width="70" height="50" rx="10" fill="#635bff"/><text x="114" y="88" font-size="13">Y</text><text x="244" y="188" font-size="13">X</text>',
        "autolayout": '<rect x="96" y="68" width="168" height="116" rx="20" fill="#eef2ff" stroke="#635bff" stroke-width="3"/><rect x="120" y="92" width="120" height="28" rx="8" fill="#635bff"/><rect x="120" y="136" width="120" height="28" rx="8" fill="#7c75ff"/><text x="117" y="204" font-size="13">Shift + A</text>',
        "direction": '<rect x="74" y="92" width="58" height="58" rx="10" fill="#635bff"/><rect x="150" y="92" width="58" height="58" rx="10" fill="#7c75ff"/><rect x="228" y="92" width="58" height="58" rx="10" fill="#a5b4fc"/><text x="112" y="194" font-size="13">横並び / 縦並び</text>',
        "gap": '<rect x="92" y="92" width="64" height="56" rx="10" fill="#635bff"/><rect x="204" y="92" width="64" height="56" rx="10" fill="#7c75ff"/><line x1="156" y1="120" x2="204" y2="120" stroke="#ef4444" stroke-width="3"/><text x="166" y="112" font-size="13" fill="#ef4444">gap</text>',
        "hug": '<rect x="108" y="82" width="144" height="70" rx="16" fill="#eef2ff" stroke="#635bff" stroke-width="3"/><text x="135" y="124" font-size="18" fill="#172033">Button</text><text x="96" y="194" font-size="13">中身に合わせて縮む</text>',
        "fillcontainer": '<rect x="72" y="80" width="216" height="88" rx="18" fill="#eef2ff" stroke="#94a3b8"/><rect x="88" y="104" width="184" height="40" rx="10" fill="#635bff"/><text x="104" y="194" font-size="13">親いっぱいに広がる</text>',
        "fixed": '<rect x="112" y="80" width="136" height="88" rx="18" fill="#eef2ff" stroke="#635bff" stroke-width="3"/><text x="136" y="128" font-size="16">固定</text><text x="112" y="194" font-size="13">サイズが変わらない</text>',
        "component": '<rect x="96" y="82" width="168" height="72" rx="18" fill="#8b5cf6"/><text x="137" y="125" font-size="18" font-weight="700" fill="#fff">Button</text><text x="99" y="194" font-size="13">紫のひし形 = 原本</text>',
        "instance": '<rect x="80" y="74" width="92" height="54" rx="14" fill="#8b5cf6"/><rect x="190" y="102" width="92" height="54" rx="14" fill="#c4b5fd"/><path d="M172 102 L190 128" stroke="#8b5cf6" stroke-width="3"/><text x="106" y="194" font-size="13">原本からコピー</text>',
        "variant": '<rect x="62" y="84" width="72" height="52" rx="13" fill="#635bff"/><rect x="144" y="84" width="72" height="52" rx="13" fill="#4338ca"/><rect x="226" y="84" width="72" height="52" rx="13" fill="#cbd5e1"/><text x="91" y="194" font-size="13">通常 / Hover / 無効</text>',
        "property": '<rect x="86" y="74" width="188" height="104" rx="14" fill="#fff" stroke="#d9deea"/><text x="108" y="106" font-size="13">Text: ログイン</text><text x="108" y="132" font-size="13">Icon: on/off</text><text x="108" y="158" font-size="13">Size: large</text>',
        "prototype": '<rect x="62" y="76" width="90" height="110" rx="14" fill="#fff" stroke="#d9deea"/><rect x="208" y="76" width="90" height="110" rx="14" fill="#fff" stroke="#d9deea"/><path d="M152 132 C174 132 186 132 208 132" stroke="#38bdf8" stroke-width="4" fill="none"/><text x="116" y="204" font-size="13">画面をつなぐ</text>',
        "interaction": '<rect x="84" y="84" width="88" height="58" rx="14" fill="#635bff"/><path d="M180 113 L244 113" stroke="#38bdf8" stroke-width="4"/><text x="196" y="100" font-size="13">Click</text><text x="112" y="194" font-size="13">操作 + 結果</text>',
        "trigger": '<rect x="112" y="86" width="136" height="58" rx="16" fill="#635bff"/><text x="151" y="122" font-size="16" fill="#fff">Click</text><path d="M230 136 L258 170" stroke="#172033" stroke-width="3"/><text x="126" y="194" font-size="13">きっかけ</text>',
        "action": '<rect x="72" y="88" width="86" height="54" rx="12" fill="#eef2ff"/><path d="M172 115 L236 115" stroke="#635bff" stroke-width="4"/><path d="M226 104 L238 115 L226 126" fill="none" stroke="#635bff" stroke-width="4"/><rect x="246" y="88" width="42" height="54" rx="10" fill="#dbeafe"/><text x="132" y="194" font-size="13">移動する</text>',
        "transition": '<rect x="78" y="90" width="86" height="62" rx="12" fill="#635bff"/><rect x="196" y="90" width="86" height="62" rx="12" fill="#7c75ff" opacity=".5"/><path d="M164 120 C180 104 188 104 196 120" stroke="#38bdf8" stroke-width="3" fill="none"/><text x="104" y="194" font-size="13">切り替わり方</text>',
        "flow": '<rect x="102" y="78" width="156" height="96" rx="16" fill="#fff" stroke="#38bdf8" stroke-width="4"/><circle cx="102" cy="78" r="12" fill="#38bdf8"/><text x="96" y="204" font-size="13">ここから再生開始</text>',
        "share": '<rect x="98" y="84" width="164" height="66" rx="16" fill="#172033"/><text x="142" y="124" font-size="18" fill="#fff">Share</text><text x="112" y="194" font-size="13">リンクで共有</text>',
        "comment": '<rect x="98" y="82" width="164" height="76" rx="18" fill="#fef3c7" stroke="#f59e0b"/><path d="M142 158 L130 180 L166 158" fill="#fef3c7" stroke="#f59e0b"/><text x="127" y="125" font-size="15">修正お願いします</text>',
        "devmode": '<rect x="78" y="72" width="204" height="112" rx="14" fill="#0f172a"/><text x="104" y="104" font-size="13" fill="#93c5fd">width: 240px</text><text x="104" y="130" font-size="13" fill="#93c5fd">color: #635BFF</text><text x="104" y="156" font-size="13" fill="#93c5fd">padding: 16px</text>',
        "export": '<rect x="112" y="70" width="136" height="94" rx="14" fill="#eef2ff" stroke="#635bff"/><path d="M180 92 L180 142 M158 120 L180 142 L202 120" stroke="#635bff" stroke-width="5" fill="none"/><text x="120" y="194" font-size="13">PNG/SVGで保存</text>',
        "history": '<circle cx="180" cy="122" r="52" fill="#eef2ff" stroke="#635bff" stroke-width="3"/><path d="M180 88 L180 124 L210 142" stroke="#635bff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M126 114 L140 92 L152 116" fill="none" stroke="#635bff" stroke-width="4"/><text x="118" y="194" font-size="13">過去に戻れる</text>',
    }
    return base + parts.get(kind, parts["object"]) + "</svg>"


READING_PATTERN = re.compile(
    r"(?<![A-Za-z])(" + "|".join(re.escape(key) for key in sorted(READINGS, key=len, reverse=True)) + r")(?![A-Za-z])"
)


def annotate_english(text):
    escaped = escape(text)

    def repl(match):
        term = match.group(1)
        reading = READINGS.get(term)
        if not reading:
            return term
        return f'{term}<span class="kana">（{escape(reading)}）</span>'

    return READING_PATTERN.sub(repl, escaped)


def card(term, reading, body, kind):
    image_src, image_alt = SCREENSHOT_VISUALS.get(kind, SCREENSHOT_VISUALS["object"])
    priority, where, action, shortcut = TERM_DETAILS.get(kind, ("あとでよい", "Figma画面内", "必要な場面で確認する", "-"))
    return f"""
      <article class="card" id="term-{escape(kind)}">
        <div class="visual visual-photo">
          <img src="{escape(image_src)}" alt="{escape(image_alt)}" loading="lazy">
        </div>
        <div class="copy">
          <div class="card-meta">
            <p class="reading">{escape(reading)}</p>
            <span class="priority">{escape(priority)}</span>
          </div>
          <h3>{annotate_english(term)}</h3>
          <p class="definition">{annotate_english(body)}</p>
          {location_visual(kind)}
          <dl class="term-facts">
            <div>
              <dt>画面で見る場所</dt>
              <dd>{annotate_english(where)}</dd>
            </div>
            <div>
              <dt>使う操作</dt>
              <dd>{annotate_english(action)}</dd>
            </div>
            <div>
              <dt>ショートカット</dt>
              <dd>{escape(shortcut)}</dd>
            </div>
          </dl>
          <p class="related-practice"><a href="#practice">関連練習へ進む</a></p>
          <p class="visual-caption">画像の見方: {escape(image_alt)}</p>
        </div>
      </article>
    """


def location_visual(kind):
    target, label = LOCATION_VISUALS.get(kind, ("right-design", "右パネルDesign"))
    classes = f"locator locator-{target}"
    return f"""
          <div class="{escape(classes)}" role="img" aria-label="{escape(label)}に表示される用語">
            <p class="locator-heading">表示場所マップ</p>
            <div class="locator-top">
              <span class="loc-tool loc-tool-frame"></span>
              <span class="loc-tool loc-tool-shape"></span>
              <span class="loc-tool loc-tool-text"></span>
              <span class="loc-tool loc-tool-comment"></span>
              <span class="loc-share">Share<span class="kana">（シェア）</span></span>
              <span class="loc-dev">Dev<span class="kana">（デブ）</span></span>
            </div>
            <div class="locator-body">
              <div class="locator-left">
                <span class="loc-tab">Layers<span class="kana">（レイヤーズ）</span></span>
                <span class="loc-layer loc-layer-1"></span>
                <span class="loc-layer loc-layer-2"></span>
                <span class="loc-layer loc-layer-3"></span>
              </div>
              <div class="locator-canvas">
                <span class="loc-frame"></span>
                <span class="loc-object"></span>
                <span class="loc-component"></span>
                <span class="loc-connection"></span>
              </div>
              <div class="locator-right">
                <div class="loc-tabs"><span>Design<span class="kana">（デザイン）</span></span><span>Prototype<span class="kana">（プロトタイプ）</span></span></div>
                <span class="loc-row loc-design-row"></span>
                <span class="loc-row loc-auto-row"></span>
                <span class="loc-row loc-resize-row"></span>
                <span class="loc-row loc-component-row"></span>
                <span class="loc-row loc-prototype-row"></span>
                <span class="loc-row loc-export-row"></span>
              </div>
            </div>
            <p class="locator-label">{escape(label)}</p>
          </div>
    """


def screenshot_card(item):
    return f"""
      <article class="screenshot-card">
        <img src="{escape(item['src'])}" alt="{escape(item['title'])}のFigma公式スクリーンショット" loading="lazy">
        <div class="screenshot-copy">
          <h3>{annotate_english(item['title'])}</h3>
          <p>{annotate_english(item['body'])}</p>
          <p class="source">出典: {escape(item['source'])}</p>
        </div>
      </article>
    """


def shortcut_group(group):
    rows = "\n".join(
        f"""
          <div class="shortcut-row">
            <p class="shortcut-action">{annotate_english(action)}</p>
            <div class="shortcut-keyline">
              <span class="shortcut-platform">Mac</span><kbd>{escape(mac)}</kbd>
              <span class="shortcut-platform">Win</span><kbd>{escape(windows)}</kbd>
            </div>
          </div>
        """
        for action, mac, windows in group["items"]
    )
    return f"""
      <article class="shortcut-card">
        <h3>{escape(group['title'])}</h3>
        <div class="shortcut-list">{rows}</div>
      </article>
    """

def nav_link(section):
    section_id = SECTION_IDS[section["section"]]
    return f'<a href="#{escape(section_id)}">{annotate_english(section["section"])}</a>'


def learning_step(step):
    number, title, body = step
    return f"""
      <li>
        <span class="step-number">{escape(number)}</span>
        <strong>{escape(title)}</strong>
        <span>{annotate_english(body)}</span>
      </li>
    """

def mece_card(item):
    rows = "\n".join(
        f"""
          <div class="mece-row">
            <dt>{annotate_english(label)}</dt>
            <dd>{annotate_english(value)}</dd>
          </div>
        """
        for label, value in item["groups"]
    )
    return f"""
      <article class="mece-card">
        <div class="mece-titlebar">
          <span class="diamond" aria-hidden="true"></span>
          <h3>{annotate_english(item['title'])}</h3>
        </div>
        <p>{annotate_english(item['lead'])}</p>
        <dl>{rows}</dl>
      </article>
    """

def cta_card(item):
    title, price, body, href, label = item
    return f"""
      <article class="cta-card">
        <p class="cta-price">{escape(price)}</p>
        <h3>{escape(title)}</h3>
        <p>{annotate_english(body)}</p>
        <a class="cta-link" href="{escape(href)}">{escape(label)}</a>
      </article>
    """


def product_card(item):
    product_id, title, price, body, href, label = item
    return f"""
      <article class="panel product-panel" id="{escape(product_id)}">
        <p class="cta-price">{escape(price)}</p>
        <h2>{escape(title)}</h2>
        <p>{annotate_english(body)}</p>
        <a class="cta-link" href="{escape(href)}">{escape(label)}</a>
      </article>
    """


def affiliate_card(item):
    title, category, body, href, label = item
    return f"""
      <article class="affiliate-card">
        <p class="affiliate-category">{escape(category)}</p>
        <h3>{escape(title)}</h3>
        <p>{annotate_english(body)}</p>
        <a class="affiliate-link" href="{escape(href)}" rel="sponsored noopener" target="_blank">{escape(label)}</a>
      </article>
    """


sections = []
for section in TERMS:
    cards = "\n".join(card(*item) for item in section["items"])
    section_id = SECTION_IDS[section["section"]]
    intro = SECTION_INTROS[section["section"]]
    sections.append(
        f"""
        <section id="{escape(section_id)}" class="lesson-section">
          <div class="section-heading">
            <h2>{annotate_english(section['section'])}</h2>
            <p>{annotate_english(intro)}</p>
          </div>
          <div class='grid'>{cards}</div>
        </section>
        """
    )

screenshot_cards = "\n".join(screenshot_card(item) for item in SCREENSHOTS)
shortcut_cards = "\n".join(shortcut_group(group) for group in SHORTCUT_GROUPS)
nav_links = "\n".join(nav_link(section) for section in TERMS)
learning_steps = "\n".join(learning_step(step) for step in LEARNING_STEPS)
mece_cards = "\n".join(mece_card(item) for item in MECE_GROUPS)
cta_cards = "\n".join(cta_card(item) for item in CTA_ITEMS)
product_cards = "\n".join(product_card(item) for item in PRODUCT_ITEMS)
affiliate_cards = "\n".join(affiliate_card(item) for item in AFFILIATE_ITEMS)

html = f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(SITE_DESCRIPTION)}">
  <meta name="robots" content="index, follow">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(SITE_TITLE)}">
  <meta property="og:description" content="{escape(SITE_DESCRIPTION)}">
  <meta property="og:url" content="{escape(SITE_URL)}">
  <meta property="og:image" content="{escape(SITE_URL)}og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="canonical" href="{escape(SITE_URL)}">
  <title>{escape(SITE_TITLE)}</title>
  <style>
    :root {{
      color-scheme: light;
      --ink: #111827;
      --muted: #4b5563;
      --line: #d8dee9;
      --bg: #f7f8fb;
      --brand: #4338ca;
      --brand-strong: #312e81;
      --focus: #f59e0b;
      --panel: #ffffff;
      --figma-black: #1e1e1e;
      --figma-blue: #0d99ff;
      --figma-purple: #9747ff;
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      font-family: Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      color: var(--ink);
      background: #fff;
      line-height: 1.75;
    }}
    a {{
      color: var(--brand);
      text-decoration: underline;
      text-underline-offset: 3px;
    }}
    a:focus-visible,
    button:focus-visible {{
      outline: 4px solid var(--focus);
      outline-offset: 4px;
      border-radius: 8px;
    }}
    .skip-link {{
      position: absolute;
      left: 16px;
      top: 12px;
      z-index: 20;
      padding: 10px 14px;
      border-radius: 8px;
      background: #111827;
      color: #fff;
      transform: translateY(-140%);
    }}
    .skip-link:focus {{
      transform: translateY(0);
    }}
    header {{
      max-width: 1280px;
      margin: 0 auto;
      padding: 0 24px 28px;
    }}
    .figma-site-nav {{
      display: flex;
      align-items: center;
      gap: 22px;
      min-height: 64px;
      border-bottom: 1px solid #e6e6e6;
      background: #fff;
      color: #1e1e1e;
      font-size: 15px;
      font-weight: 650;
    }}
    .figma-site-nav .kana {{
      color: #777;
      font-size: .75em;
      font-weight: 650;
    }}
    .figma-mark {{
      position: relative;
      display: grid;
      grid-template-columns: repeat(2, 10px);
      grid-template-rows: repeat(3, 10px);
      gap: 2px;
      width: 22px;
      height: 34px;
      flex: 0 0 auto;
    }}
    .figma-mark span {{
      width: 10px;
      height: 10px;
      border-radius: 999px;
    }}
    .figma-mark span:nth-child(1) {{ background: #f24e1e; }}
    .figma-mark span:nth-child(2) {{ background: #ff72b6; }}
    .figma-mark span:nth-child(3) {{ background: #a259ff; }}
    .figma-mark span:nth-child(4) {{ background: #1abcfe; }}
    .figma-mark span:nth-child(5) {{ background: #0acf83; grid-column: 1; }}
    .nav-item {{
      display: inline-flex;
      min-height: 42px;
      align-items: center;
      padding: 0 14px;
      border-radius: 8px;
      color: #1e1e1e;
      text-decoration: none;
      white-space: nowrap;
    }}
    .nav-item.active {{
      background: #f5f5f5;
    }}
    .nav-spacer {{ flex: 1; }}
    .search-dot {{
      width: 42px;
      height: 42px;
      border-radius: 999px;
      background: #f5f5f5;
      position: relative;
    }}
    .search-dot::before {{
      content: "";
      position: absolute;
      width: 13px;
      height: 13px;
      left: 13px;
      top: 11px;
      border: 2px solid #1e1e1e;
      border-radius: 999px;
    }}
    .search-dot::after {{
      content: "";
      position: absolute;
      width: 9px;
      height: 2px;
      left: 25px;
      top: 26px;
      background: #1e1e1e;
      transform: rotate(45deg);
      border-radius: 2px;
    }}
    .resource-hero {{
      margin-top: 28px;
      display: grid;
      grid-template-columns: minmax(280px, 430px) 1fr;
      gap: 28px;
      align-items: stretch;
    }}
    .resource-hero.compact {{ display: none; }}
    .hero-copy {{
      padding: 34px 0;
    }}
    .hero-copy h1 {{
      max-width: 520px;
      margin-bottom: 16px;
      color: #1e1e1e;
      font-size: clamp(38px, 5vw, 68px);
      font-weight: 760;
      line-height: 1.02;
    }}
    .hero-copy p {{
      max-width: 480px;
      color: #6b6b6b;
      font-size: 18px;
      line-height: 1.75;
    }}
    .color-pill-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 24px;
    }}
    .color-pill {{
      width: 34px;
      height: 16px;
      border-radius: 999px;
    }}
    .pill-red {{ background: #f24e1e; }}
    .pill-pink {{ background: #ff72b6; }}
    .pill-purple {{ background: #a259ff; }}
    .pill-blue {{ background: #1abcfe; }}
    .pill-green {{ background: #0acf83; }}
    .resource-grid {{
      display: grid;
      grid-template-columns: 1.08fr .92fr;
      gap: 18px;
    }}
    .resource-card {{
      min-height: 178px;
      overflow: hidden;
      border: 1px solid #e1e1e1;
      border-radius: 18px;
      background: #fff;
      position: relative;
    }}
    .resource-card.large {{
      grid-row: span 2;
      min-height: 340px;
    }}
    .resource-card h2 {{
      position: relative;
      z-index: 1;
      margin: 0;
      padding: 28px 28px 4px;
      font-size: 23px;
      font-weight: 700;
    }}
    .resource-card p {{
      position: relative;
      z-index: 1;
      max-width: 320px;
      margin: 0;
      padding: 0 28px;
      color: #8a8a8a;
      font-size: 15px;
      line-height: 1.6;
    }}
    .resource-card p .kana {{
      color: #8a8a8a;
      font-size: .84em;
      font-weight: 650;
    }}
    .resource-hero.compact .resource-card {{
      border-radius: 16px;
    }}
    .resource-hero.compact .resource-card h2 {{
      padding: 28px 28px 6px;
      font-size: 24px;
      line-height: 1.15;
    }}
    .resource-hero.compact .resource-card p {{
      max-width: 300px;
      color: #777;
      font-size: 15px;
      line-height: 1.6;
    }}
    .resource-hero.compact .resource-grid {{
      display: contents;
    }}
    .resource-art {{
      position: absolute;
      inset: auto 24px 24px auto;
      width: 210px;
      height: 132px;
      border: 1px solid #dedede;
      border-radius: 12px;
      background: #fff;
      transform: rotate(-5deg);
      box-shadow: 0 20px 42px rgba(0,0,0,.10);
    }}
    .resource-card.large .resource-art {{
      width: 300px;
      height: 196px;
      right: 34px;
      bottom: -22px;
    }}
    .resource-art::before,
    .resource-art::after {{
      content: "";
      position: absolute;
      border-radius: 10px;
    }}
    .resource-art::before {{
      inset: 18px 22px auto;
      height: 20px;
      background: #1e1e1e;
    }}
    .resource-art::after {{
      left: 22px;
      right: 22px;
      bottom: 22px;
      height: 42px;
      background: #f5f5f5;
      border: 1px solid #e1e1e1;
    }}
    .art-blue {{ background: #d8ecff; }}
    .art-purple {{ background: #efe3ff; }}
    .art-green {{ background: #e5f8ef; }}
    .figma-window {{
      overflow: hidden;
      margin: 0 0 28px;
      border: 1px solid #d9d9d9;
      border-radius: 14px;
      background: #fff;
      box-shadow: 0 18px 48px rgba(0, 0, 0, .08);
    }}
    .figma-toolbar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      min-height: 44px;
      padding: 0 12px;
      background: var(--figma-black);
      color: #fff;
      font-size: 12px;
    }}
    .toolbar-left,
    .toolbar-right {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .tool-dot {{
      width: 18px;
      height: 18px;
      border-radius: 5px;
      background: #2c2c2c;
      border: 1px solid #3a3a3a;
    }}
    .tool-dot.active {{ background: var(--figma-blue); border-color: var(--figma-blue); }}
    .share-pill {{
      padding: 4px 10px;
      border-radius: 6px;
      background: var(--figma-blue);
      color: #fff;
      font-weight: 700;
    }}
    .figma-stage {{
      display: grid;
      grid-template-columns: 180px 1fr 220px;
      min-height: 300px;
      background: #f5f5f5;
    }}
    .figma-left,
    .figma-right {{
      padding: 14px;
      background: #fff;
      border-color: #e5e5e5;
      font-size: 12px;
      color: #333;
    }}
    .figma-left {{ border-right: 1px solid #e5e5e5; }}
    .figma-right {{ border-left: 1px solid #e5e5e5; }}
    .panel-title {{
      margin: 0 0 10px;
      color: #555;
      font-size: 12px;
      font-weight: 800;
    }}
    .layer-row,
    .prop-row {{
      display: flex;
      justify-content: space-between;
      gap: 8px;
      min-height: 28px;
      align-items: center;
      padding: 4px 6px;
      border-radius: 6px;
    }}
    .layer-row.active {{
      background: #e5f4ff;
      color: #0969da;
      font-weight: 800;
    }}
    .figma-canvas {{
      display: grid;
      place-items: center;
      padding: 28px;
      background-color: #f3f3f3;
      background-image:
        linear-gradient(#ececec 1px, transparent 1px),
        linear-gradient(90deg, #ececec 1px, transparent 1px);
      background-size: 24px 24px;
    }}
    .hero-frame {{
      width: min(100%, 440px);
      padding: 28px;
      border: 2px solid var(--figma-blue);
      border-radius: 4px;
      background: #fff;
      box-shadow: 0 10px 30px rgba(0,0,0,.08);
    }}
    .hero-frame h1 {{
      margin-bottom: 10px;
      font-size: clamp(30px, 4vw, 48px);
    }}
    .hero-frame p {{
      font-size: 16px;
    }}
    .top-window {{
      margin-top: 24px;
      box-shadow: 0 18px 42px rgba(0,0,0,.08);
    }}
    .top-window .figma-stage {{
      min-height: 288px;
    }}
    .top-window .figma-canvas {{
      padding: 28px;
    }}
    .top-window .hero-frame {{
      width: min(100%, 520px);
      padding: 24px 28px;
      box-shadow: none;
    }}
    .top-window .hero-frame h1 {{
      margin-bottom: 12px;
      color: #111827;
      font-size: clamp(34px, 4.6vw, 54px);
      font-weight: 780;
      line-height: 1.02;
    }}
    .top-window .hero-frame p:last-child {{
      max-width: 420px;
      color: #4b5563;
      font-size: 16px;
      line-height: 1.8;
    }}
    h1 {{
      margin: 0 0 12px;
      font-size: clamp(32px, 5vw, 56px);
      letter-spacing: 0;
      line-height: 1.05;
    }}
    header p {{
      max-width: 760px;
      margin: 0;
      color: var(--muted);
      font-size: 18px;
    }}
    .hero-label {{
      display: inline-flex;
      margin: 0 0 14px;
      padding: 4px 10px;
      border: 1px solid #c7d2fe;
      border-radius: 999px;
      background: #eef2ff;
      color: var(--brand-strong);
      font-size: 13px;
      font-weight: 700;
    }}
    .hero-label.figma-label {{
      border-color: #e4d4ff;
      background: #f5efff;
      color: #6d28d9;
    }}
    main {{
      max-width: 1120px;
      margin: 0 auto;
      padding: 0 24px 64px;
    }}
    section {{ margin-top: 42px; }}
    .study-flow,
    .toc {{
      max-width: 1120px;
      margin: 24px auto 0;
      padding: 0 24px;
    }}
    .study-flow ol {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      margin: 0;
      padding: 0;
      list-style: none;
    }}
    .study-flow li {{
      min-height: 132px;
      padding: 18px;
      border: 1px solid var(--line);
      border-radius: 18px;
      background: #fff;
      box-shadow: 0 12px 34px rgba(15, 23, 42, .06);
    }}
    .study-flow strong,
    .study-flow span {{
      display: block;
    }}
    .step-number {{
      width: 32px;
      height: 32px;
      margin-bottom: 10px;
      border-radius: 999px;
      background: var(--brand);
      color: #fff;
      font-weight: 800;
      line-height: 32px;
      text-align: center;
    }}
    .toc nav {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      padding: 14px;
      border: 1px solid var(--line);
      border-radius: 18px;
      background: rgba(255, 255, 255, .92);
    }}
    .toc a {{
      display: inline-flex;
      min-height: 40px;
      align-items: center;
      padding: 8px 12px;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: #fff;
      color: #1f2937;
      font-weight: 700;
      text-decoration: none;
    }}
    .toc a:hover {{
      border-color: var(--brand);
    }}
    .mece-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 18px;
    }}
    .mece-card {{
      border: 1px solid var(--line);
      border-radius: 18px;
      background: #fff;
      box-shadow: 0 14px 36px rgba(15, 23, 42, .06);
    }}
    .mece-titlebar {{
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 16px 18px 8px;
    }}
    .diamond {{
      width: 15px;
      height: 15px;
      transform: rotate(45deg);
      border-radius: 3px;
      background: var(--figma-purple);
    }}
    .mece-card h3 {{
      margin: 0;
      font-size: 20px;
    }}
    .mece-card p {{
      margin: 0;
      padding: 0 18px 14px;
      color: var(--muted);
      font-size: 14px;
    }}
    .mece-card dl {{
      margin: 0;
      border-top: 1px solid var(--line);
    }}
    .mece-row {{
      display: grid;
      grid-template-columns: 128px 1fr;
      gap: 12px;
      padding: 12px 18px;
      border-bottom: 1px solid var(--line);
    }}
    .mece-row:last-child {{ border-bottom: 0; }}
    .mece-row dt {{
      color: #111827;
      font-weight: 800;
    }}
    .mece-row dd {{
      margin: 0;
      color: #374151;
    }}
    h2 {{
      margin: 0 0 18px;
      font-size: 26px;
      letter-spacing: 0;
    }}
    .section-heading {{
      max-width: 780px;
      margin-bottom: 18px;
    }}
    .section-heading h2 {{
      margin-bottom: 6px;
    }}
    .section-heading p {{
      margin: 0;
      color: var(--muted);
      font-size: 16px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 18px;
    }}
    .screenshot-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 20px;
    }}
    .card {{
      overflow: hidden;
      border: 1px solid var(--line);
      border-radius: 18px;
      background: rgba(255,255,255,.92);
      box-shadow: 0 16px 40px rgba(15, 23, 42, .07);
    }}
    .screenshot-card {{
      overflow: hidden;
      border: 1px solid var(--line);
      border-radius: 18px;
      background: var(--panel);
      box-shadow: 0 16px 40px rgba(15, 23, 42, .07);
    }}
    .screenshot-card img {{
      display: block;
      width: 100%;
      aspect-ratio: 16 / 10;
      object-fit: cover;
      object-position: top center;
      background: #eef2f7;
      border-bottom: 1px solid var(--line);
    }}
    .screenshot-copy {{
      padding: 18px 18px 20px;
    }}
    .screenshot-copy h3 {{
      font-size: 20px;
    }}
    .source {{
      margin: 10px 0 0;
      color: #64748b;
      font-size: 12px;
    }}
    .visual {{
      padding: 14px;
      background: #fff;
      border-bottom: 1px solid var(--line);
    }}
    .visual svg {{
      display: block;
      width: 100%;
      height: auto;
    }}
    .visual-photo {{
      padding: 0;
      background: #eef2f7;
    }}
    .visual-photo img {{
      display: block;
      width: 100%;
      aspect-ratio: 16 / 10;
      object-fit: cover;
      object-position: top center;
    }}
    .copy {{ padding: 18px 18px 20px; }}
    .reading {{
      margin: 0 0 4px;
      color: var(--brand);
      font-size: 13px;
      font-weight: 800;
      letter-spacing: 0;
      text-transform: uppercase;
    }}
    .kana {{
      display: inline-block;
      margin-left: .25em;
      color: #6f6f6f;
      font-size: .78em;
      font-weight: 650;
      line-height: 1.2;
      vertical-align: baseline;
    }}
    .term-facts .kana,
    .definition .kana,
    .mece-row .kana,
    .study-flow .kana,
    .shortcut-card .kana {{
      color: #7a7a7a;
      font-size: .86em;
      font-weight: 650;
    }}
    .panel-title .kana,
    .layer-row .kana,
    .prop-row .kana,
    .share-pill .kana {{
      color: inherit;
      opacity: .72;
      font-size: .82em;
    }}
    .top-window .kana {{
      margin-left: .15em;
      font-size: .72em;
      font-weight: 600;
    }}
    .top-window .figma-toolbar .kana {{
      display: inline;
      font-size: .82em;
    }}
    .top-window .layer-row .kana,
    .top-window .prop-row .kana {{
      display: block;
      margin-left: 0;
      font-size: 9px;
      line-height: 1.05;
    }}
    .locator .kana {{
      display: none;
    }}
    h3 {{
      margin: 0 0 8px;
      font-size: 22px;
      letter-spacing: 0;
    }}
    .definition {{
      margin: 0;
      color: #374151;
      font-size: 15px;
    }}
    .card-meta {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 4px;
    }}
    .priority {{
      flex: 0 0 auto;
      padding: 3px 8px;
      border-radius: 999px;
      background: #eef2ff;
      color: var(--brand-strong);
      font-size: 12px;
      font-weight: 800;
    }}
    .term-facts {{
      display: grid;
      gap: 8px;
      margin: 16px 0 0;
    }}
    .locator {{
      margin-top: 16px;
      overflow: hidden;
      border: 1px solid #d9d9d9;
      border-radius: 10px;
      background: #f5f5f5;
    }}
    .locator-heading {{
      margin: 0;
      padding: 8px 10px;
      border-bottom: 1px solid #e5e5e5;
      background: #fff;
      color: #111827;
      font-size: 12px;
      font-weight: 800;
    }}
    .locator-top {{
      display: flex;
      align-items: center;
      gap: 5px;
      min-height: 24px;
      padding: 4px 6px;
      background: #1e1e1e;
    }}
    .loc-tool {{
      width: 14px;
      height: 14px;
      border: 1px solid #4b4b4b;
      border-radius: 4px;
      background: #2c2c2c;
    }}
    .loc-share,
    .loc-dev {{
      margin-left: auto;
      padding: 2px 6px;
      border-radius: 4px;
      background: #0d99ff;
      color: #fff;
      font-size: 10px;
      font-weight: 800;
      line-height: 1.3;
    }}
    .loc-dev {{
      margin-left: 2px;
      background: #333;
    }}
    .locator-body {{
      display: grid;
      grid-template-columns: 25% 1fr 30%;
      min-height: 116px;
    }}
    .locator-left,
    .locator-right {{
      padding: 7px;
      background: #fff;
    }}
    .locator-left {{ border-right: 1px solid #e5e5e5; }}
    .locator-right {{ border-left: 1px solid #e5e5e5; }}
    .loc-tab,
    .loc-tabs {{
      display: block;
      margin-bottom: 7px;
      color: #6b7280;
      font-size: 10px;
      font-weight: 800;
    }}
    .loc-tabs {{
      display: flex;
      justify-content: space-between;
      gap: 4px;
    }}
    .loc-layer,
    .loc-row {{
      display: block;
      height: 12px;
      margin-top: 6px;
      border-radius: 3px;
      background: #ececec;
    }}
    .loc-layer-1 {{ width: 82%; }}
    .loc-layer-2 {{ width: 64%; margin-left: 8px; }}
    .loc-layer-3 {{ width: 56%; margin-left: 16px; }}
    .locator-canvas {{
      position: relative;
      min-height: 116px;
      background-color: #f3f3f3;
      background-image:
        linear-gradient(#e9e9e9 1px, transparent 1px),
        linear-gradient(90deg, #e9e9e9 1px, transparent 1px);
      background-size: 14px 14px;
    }}
    .loc-frame {{
      position: absolute;
      inset: 18px 24px;
      border: 2px solid #0d99ff;
      background: rgba(255,255,255,.8);
    }}
    .loc-object {{
      position: absolute;
      width: 42px;
      height: 24px;
      left: 45%;
      top: 43%;
      border: 2px solid #0d99ff;
      border-radius: 6px;
      background: #a259ff;
    }}
    .loc-component {{
      position: absolute;
      width: 34px;
      height: 34px;
      left: 42%;
      top: 38%;
      transform: rotate(45deg);
      border: 2px solid #9747ff;
      border-radius: 5px;
      background: rgba(151, 71, 255, .18);
      opacity: 0;
    }}
    .loc-connection {{
      position: absolute;
      width: 70px;
      height: 2px;
      left: 45%;
      top: 52%;
      background: #0d99ff;
      transform: rotate(-8deg);
      opacity: 0;
    }}
    .locator-label {{
      margin: 0;
      padding: 8px 10px;
      border-top: 1px solid #e5e5e5;
      background: #fff;
      color: #374151;
      font-size: 12px;
      font-weight: 800;
    }}
    .locator-toolbar .locator-top,
    .locator-top-component .locator-top,
    .locator-top-share .locator-top,
    .locator-top-dev .locator-top,
    .locator-menu .locator-top {{
      outline: 3px solid #0d99ff;
      outline-offset: -3px;
    }}
    .locator-toolbar .loc-tool-frame,
    .locator-toolbar .loc-tool-shape,
    .locator-toolbar .loc-tool-text,
    .locator-toolbar .loc-tool-comment,
    .locator-top-component .loc-tool-frame {{
      background: #0d99ff;
      border-color: #0d99ff;
    }}
    .locator-top-share .loc-share,
    .locator-top-dev .loc-dev {{
      outline: 3px solid #f59e0b;
      outline-offset: 2px;
    }}
    .locator-left .loc-layer,
    .locator-left-canvas .loc-layer-1,
    .locator-left-canvas .loc-layer-2,
    .locator-left-canvas .loc-layer-3 {{
      background: #ececec;
    }}
    .locator-left .locator-left,
    .locator-left-canvas .locator-left {{
      box-shadow: inset 0 0 0 3px #0d99ff;
    }}
    .locator-canvas .locator-canvas,
    .locator-canvas-component .locator-canvas,
    .locator-left-canvas .locator-canvas {{
      box-shadow: inset 0 0 0 3px #0d99ff;
    }}
    .locator-canvas-component .loc-component {{
      opacity: 1;
      background: rgba(151, 71, 255, .32);
      box-shadow: 0 0 0 4px rgba(151, 71, 255, .18);
    }}
    .locator-right-design .locator-right,
    .locator-right-auto .locator-right,
    .locator-right-component .locator-right,
    .locator-right-prototype .locator-right {{
      box-shadow: inset 0 0 0 3px #0d99ff;
    }}
    .locator-right-design .loc-design-row,
    .locator-right-design .loc-export-row,
    .locator-right-auto .loc-auto-row,
    .locator-right-auto .loc-resize-row,
    .locator-right-component .loc-component-row,
    .locator-right-prototype .loc-prototype-row {{
      background: #0d99ff;
    }}
    .locator-right-prototype .loc-tabs span:last-child,
    .locator-right-component .loc-tabs span:first-child,
    .locator-right-auto .loc-tabs span:first-child,
    .locator-right-design .loc-tabs span:first-child {{
      color: #0d99ff;
      text-decoration: underline;
      text-underline-offset: 2px;
    }}
    .locator-right-prototype .loc-connection {{
      opacity: 1;
    }}
    .term-facts div {{
      display: grid;
      grid-template-columns: 110px 1fr;
      gap: 10px;
      padding-top: 8px;
      border-top: 1px solid var(--line);
    }}
    .term-facts dt {{
      color: var(--muted);
      font-size: 12px;
      font-weight: 800;
    }}
    .term-facts dd {{
      margin: 0;
      color: #1f2937;
      font-size: 13px;
      font-weight: 650;
    }}
    .visual-caption {{
      margin: 14px 0 0;
      color: var(--muted);
      font-size: 12px;
    }}
    .shortcut-intro {{
      max-width: 780px;
      margin: -6px 0 18px;
      color: var(--muted);
      font-size: 16px;
    }}
    .shortcut-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px;
    }}
    .shortcut-card {{
      border: 1px solid var(--line);
      border-radius: 16px;
      background: var(--panel);
      box-shadow: 0 16px 40px rgba(15, 23, 42, .06);
      overflow: hidden;
    }}
    .shortcut-card h3 {{
      margin: 0;
      padding: 12px 14px 7px;
      font-size: 18px;
      line-height: 1.25;
    }}
    .shortcut-list {{
      display: grid;
    }}
    .shortcut-row {{
      display: grid;
      gap: 4px;
      padding: 8px 14px;
      border-top: 1px solid var(--line);
    }}
    .shortcut-action {{
      margin: 0;
      color: #334155;
      font-size: 13px;
      font-weight: 750;
      line-height: 1.35;
    }}
    .shortcut-keyline {{
      display: grid;
      grid-template-columns: auto minmax(0, 1fr) auto minmax(0, 1fr);
      align-items: center;
      gap: 5px 6px;
      min-width: 0;
    }}
    .shortcut-platform {{
      color: #7a7a7a;
      font-size: 10px;
      font-weight: 800;
      line-height: 1;
      text-transform: uppercase;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 14px;
    }}
    th, td {{
      padding: 12px 14px;
      border-top: 1px solid var(--line);
      text-align: left;
      vertical-align: middle;
    }}
    thead th {{
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
    }}
    tbody th {{
      width: 44%;
      color: #334155;
      font-weight: 700;
    }}
    kbd {{
      display: inline-block;
      max-width: 100%;
      min-width: 24px;
      padding: 4px 6px;
      border: 1px solid #cbd5e1;
      border-bottom-width: 2px;
      border-radius: 7px;
      background: #f8fafc;
      color: #172033;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 11px;
      line-height: 1.2;
      white-space: normal;
      overflow-wrap: anywhere;
      text-align: center;
    }}
    .practice {{
      margin-top: 48px;
      padding: 28px;
      border-radius: 18px;
      color: #fff;
      background: linear-gradient(135deg, #172033, #4338ca);
    }}
    .practice h2 {{ margin-bottom: 8px; }}
    .practice ol {{ margin-bottom: 0; }}
    .starter-tutorial {{
      margin-top: 48px;
      padding: 28px;
      border: 1px solid #d8dee9;
      border-radius: 18px;
      background: #fff;
    }}
    .starter-tutorial h2 {{
      margin-bottom: 8px;
    }}
    .tutorial-layout {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) minmax(240px, .72fr);
      gap: 20px;
      align-items: start;
      margin-top: 18px;
    }}
    .tutorial-card {{
      padding: 18px;
      border: 1px solid #e3e3e3;
      border-radius: 14px;
      background: #f8fafc;
    }}
    .tutorial-card h3 {{
      margin: 0 0 8px;
      font-size: 17px;
    }}
    .related-practice {{
      margin: 12px 0 0;
    }}
    .related-practice a {{
      color: #4338ca;
      font-weight: 800;
      text-decoration-thickness: 1px;
      text-underline-offset: 4px;
    }}
    .cta-section {{
      margin-top: 54px;
      padding: 28px;
      border: 1px solid #c7d2fe;
      border-radius: 18px;
      background: #eef2ff;
    }}
    .cta-section h2 {{
      margin-bottom: 8px;
    }}
    .cta-section > p {{
      max-width: 760px;
      margin: 0 0 20px;
      color: #374151;
    }}
    .revenue-note {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      max-width: 760px;
      margin: 0 0 18px;
    }}
    .revenue-note span {{
      padding: 10px 12px;
      border: 1px solid #e3e3e3;
      border-radius: 12px;
      background: #f8fafc;
      color: #374151;
      font-size: 13px;
      font-weight: 750;
      line-height: 1.45;
    }}
    .cta-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 14px;
    }}
    .cta-card {{
      padding: 18px;
      border: 1px solid #c7d2fe;
      border-radius: 14px;
      background: #fff;
    }}
    .cta-card h3 {{
      margin-bottom: 8px;
      font-size: 18px;
    }}
    .cta-price {{
      display: inline-flex;
      margin: 0 0 10px;
      padding: 4px 9px;
      border-radius: 999px;
      background: #f5f5f5;
      color: #1e1e1e;
      font-size: 12px;
      font-weight: 850;
      line-height: 1.2;
    }}
    .cta-card p {{
      margin: 0 0 14px;
      color: #374151;
      font-size: 14px;
    }}
    .cta-link {{
      display: inline-flex;
      min-height: 40px;
      align-items: center;
      padding: 8px 12px;
      border-radius: 8px;
      background: var(--figma-blue);
      color: #fff;
      font-weight: 800;
      text-decoration: none;
    }}
    .affiliate-section {{
      margin-top: 42px;
      padding: 24px;
      border: 1px solid #e3e3e3;
      border-radius: 18px;
      background: #fff;
    }}
    .affiliate-section > p {{
      max-width: 760px;
      margin: 0 0 18px;
      color: #4b5563;
    }}
    .ad-disclosure {{
      display: inline-flex;
      margin: 0 0 12px;
      padding: 4px 9px;
      border-radius: 999px;
      background: #fef3c7;
      color: #78350f;
      font-size: 12px;
      font-weight: 850;
    }}
    .affiliate-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px;
    }}
    .affiliate-card {{
      padding: 18px;
      border: 1px solid #e3e3e3;
      border-radius: 14px;
      background: #f8fafc;
    }}
    .affiliate-category {{
      display: inline-flex;
      margin: 0 0 10px;
      padding: 4px 8px;
      border-radius: 999px;
      background: #fff;
      color: #4b5563;
      font-size: 12px;
      font-weight: 800;
    }}
    .affiliate-card h3 {{
      margin: 0 0 8px;
      font-size: 18px;
    }}
    .affiliate-card p {{
      margin: 0 0 14px;
      color: #374151;
      font-size: 14px;
    }}
    .affiliate-link {{
      display: inline-flex;
      min-height: 38px;
      align-items: center;
      padding: 7px 11px;
      border-radius: 8px;
      background: #fff;
      color: #1e1e1e;
      border: 1px solid #d9d9d9;
      font-weight: 800;
      text-decoration: none;
    }}
    .site-footer {{
      max-width: 1120px;
      margin: 0 auto;
      padding: 28px 24px 48px;
      color: var(--muted);
      font-size: 14px;
    }}
    .site-footer nav {{
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
      margin-bottom: 10px;
    }}
    /* Figma Community inspired polish: flatter cards, lighter borders, fewer artificial effects. */
    .study-flow li,
    .mece-card,
    .card,
    .screenshot-card,
    .shortcut-card,
    .cta-card {{
      border-color: #e3e3e3;
      border-radius: 16px;
      box-shadow: none;
      background: #fff;
    }}
    .card:hover,
    .screenshot-card:hover,
    .resource-card:hover {{
      border-color: #cfcfcf;
    }}
    .section-heading h2,
    .study-flow h2,
    .toc h2,
    h2 {{
      color: #1e1e1e;
      font-weight: 720;
    }}
    .section-heading p,
    .definition,
    .term-facts dd,
    .visual-caption,
    .shortcut-intro {{
      color: #6f6f6f;
    }}
    .priority {{
      background: #f5f5f5;
      color: #1e1e1e;
      border: 1px solid #e6e6e6;
    }}
    .reading {{
      color: #9747ff;
    }}
    .toc nav {{
      border-radius: 16px;
      box-shadow: none;
    }}
    .toc a {{
      border-color: #e6e6e6;
      border-radius: 10px;
      font-weight: 650;
    }}
    .step-number {{
      background: #1e1e1e;
    }}
    .practice {{
      color: #1e1e1e;
      background: #f5f5f5;
      border: 1px solid #e3e3e3;
    }}
    .cta-section {{
      background: #fff;
      border-color: #e3e3e3;
    }}
    .cta-link {{
      background: #1e1e1e;
      border-radius: 10px;
    }}
    @media (max-width: 760px) {{
      header {{
        padding-top: 40px;
      }}
      .figma-site-nav {{
        gap: 8px;
        overflow-x: auto;
        padding-bottom: 1px;
      }}
      .nav-spacer,
      .search-dot {{
        display: none;
      }}
      .resource-hero {{
        grid-template-columns: 1fr;
      }}
      .resource-grid {{
        grid-template-columns: 1fr;
      }}
      .resource-card.large {{
        min-height: 300px;
      }}
      .resource-hero.compact {{
        max-width: 640px;
        grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr);
        gap: 14px;
      }}
      .resource-hero.compact .resource-card {{
        min-height: 150px;
      }}
      .resource-hero.compact .resource-card.large {{
        min-height: 318px;
      }}
      .resource-hero.compact .resource-card h2 {{
        padding: 22px 22px 4px;
        font-size: 21px;
      }}
      .resource-hero.compact .resource-card p {{
        padding: 0 22px;
        font-size: 13px;
      }}
      .resource-hero.compact .resource-art {{
        width: 150px;
        height: 94px;
        right: 18px;
        bottom: -10px;
      }}
      .resource-hero.compact .resource-card.large .resource-art {{
        width: 230px;
        height: 150px;
        right: 24px;
        bottom: -16px;
      }}
      .study-flow ol {{
        grid-template-columns: 1fr;
      }}
      .figma-stage {{
        grid-template-columns: 96px minmax(0, 1fr) 108px;
      }}
      .figma-left,
      .figma-right {{
        padding: 12px 8px;
        font-size: 11px;
      }}
      .top-window .figma-canvas {{
        padding: 16px 12px;
      }}
      .top-window .hero-frame {{
        padding: 20px;
      }}
      .top-window .hero-frame h1 {{
        font-size: clamp(27px, 5vw, 32px);
      }}
      .mece-grid {{
        grid-template-columns: 1fr;
      }}
      .screenshot-grid,
      .cta-grid {{
        grid-template-columns: 1fr;
      }}
      .tutorial-layout {{
        grid-template-columns: 1fr;
      }}
      .revenue-note {{
        grid-template-columns: 1fr;
      }}
      .affiliate-grid {{
        grid-template-columns: 1fr;
      }}
      .shortcut-grid {{
        grid-template-columns: none;
        grid-auto-flow: column;
        grid-auto-columns: clamp(320px, 82vw, 360px);
        gap: 12px;
        overflow-x: auto;
        padding: 0 2px 10px;
        scroll-snap-type: x mandatory;
        -webkit-overflow-scrolling: touch;
      }}
      .shortcut-card {{
        scroll-snap-align: start;
      }}
      .term-facts div {{
        grid-template-columns: 1fr;
      }}
    }}
    @media (max-width: 520px) {{
      .figma-stage {{
        grid-template-columns: 1fr;
      }}
      .figma-left,
      .figma-right {{
        display: none;
      }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      html {{ scroll-behavior: auto; }}
      *, *::before, *::after {{
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: .01ms !important;
      }}
    }}
    @media print {{
      body {{ background: #fff; }}
      .card {{ box-shadow: none; break-inside: avoid; }}
    }}
  </style>
</head>
<body>
  <a class="skip-link" href="#main">本文へ移動</a>
  <header>
    <nav class="figma-site-nav" aria-label="メインナビゲーション">
      <span class="figma-mark" aria-label="サイトロゴ">
        <span></span><span></span><span></span><span></span><span></span>
      </span>
      <a class="nav-item" href="#mece">デザインリソース</a>
      <a class="nav-item active" href="#auto-layout">Auto Layout</a>
      <a class="nav-item" href="#component">Component</a>
      <a class="nav-item" href="#prototype">Prototype</a>
      <span class="nav-spacer"></span>
      <span class="search-dot" aria-hidden="true"></span>
    </nav>

    <div class="figma-window top-window" aria-label="Figmaの編集画面を模した学習サイトの導入">
      <div class="figma-toolbar">
        <div class="toolbar-left" aria-hidden="true">
          <span class="tool-dot active"></span>
          <span class="tool-dot"></span>
          <span class="tool-dot"></span>
          <span class="tool-dot"></span>
        </div>
        <span>Figma beginner glossary</span>
        <div class="toolbar-right">
          <span>100%</span>
          <span class="share-pill">Share</span>
        </div>
      </div>
      <div class="figma-stage">
        <aside class="figma-left" aria-label="Layers preview">
          <p class="panel-title">Layers</p>
          <div class="layer-row active"><span>Frame</span><span>⌘</span></div>
          <div class="layer-row"><span>Auto layout</span><span>⇧A</span></div>
          <div class="layer-row"><span>Component</span><span>◇</span></div>
          <div class="layer-row"><span>Prototype</span><span>→</span></div>
        </aside>
        <div class="figma-canvas">
          <div class="hero-frame">
            <p class="hero-label figma-label">Figma入門 / 用語から操作まで</p>
            <h1>完全初心者向け<br>Figma用語 図解<br>つき</h1>
            <p>Figmaを触りながら「どこを見るか」「何に使うか」「次に何を試すか」が分かる学習サイトです。</p>
          </div>
        </div>
        <aside class="figma-right" aria-label="Properties preview">
          <p class="panel-title">Design</p>
          <div class="prop-row"><span>Flow</span><strong>Vertical</strong></div>
          <div class="prop-row"><span>Resizing</span><strong>Hug</strong></div>
          <div class="prop-row"><span>Gap</span><strong>16</strong></div>
          <div class="prop-row"><span>Padding</span><strong>24</strong></div>
        </aside>
      </div>
    </div>

  </header>

  <div class="toc" aria-labelledby="toc-title">
    <h2 id="toc-title">目次</h2>
    <nav aria-label="用語セクション">
      <a href="#mece">全体像</a>
      <a href="#screenshots">実画面</a>
      <a href="#shortcuts">ショートカット</a>
      <a href="#starter-tutorial">入口チュートリアル</a>
      {nav_links}
      <a href="#practice">練習課題</a>
    </nav>
  </div>

  <main id="main">
    <section id="mece" class="lesson-section">
      <div class="section-heading">
        <h2>用語の全体像</h2>
        <p>{annotate_english("Auto LayoutとComponentは、下の分類で見ると重複なく整理できます。細かい用語はこの分類のどこに入るかを確認しながら読むと理解しやすくなります。")}</p>
      </div>
      <div class="mece-grid">{mece_cards}</div>
    </section>

    <section id="screenshots" class="lesson-section">
      <h2>実際のFigma画面で見る</h2>
      <div class="screenshot-grid">{screenshot_cards}</div>
    </section>

    <section id="shortcuts" class="lesson-section">
      <h2>最初に使えるショートカット</h2>
      <p class="shortcut-intro">{annotate_english("Mac中心で覚えると速いです。Windowsの場合はCommandをCtrl、OptionをAltに読み替える操作が多いです。キーボード配列によって一部のキーはFigmaの設定で変更できます。")}</p>
      <div class="shortcut-grid">{shortcut_cards}</div>
    </section>

    <section id="starter-tutorial" class="starter-tutorial">
      <h2>5分で試す入口チュートリアル</h2>
      <p>{annotate_english("まずは小さなボタンを1つ作ります。Figmaの用語を読むだけでなく、Frame、Rectangle、Text、Fill、Auto Layoutを実際に触る入口です。")}</p>
      <div class="tutorial-layout">
        <div class="tutorial-card">
          <h3>作るもの</h3>
          <p>角丸のボタンを作り、文字を中央に置き、Auto Layoutで中身に合わせます。</p>
        </div>
        <div class="tutorial-card">
          <h3>手順</h3>
          <ol>
            <li>{annotate_english("Frameを作る")}</li>
            <li>{annotate_english("Rectangleでボタン背景を作る")}</li>
            <li>{annotate_english("Textでラベルを書く")}</li>
            <li>{annotate_english("Fill、Stroke、Corner Radiusを整える")}</li>
            <li>{annotate_english("Shift AでAuto Layoutを追加する")}</li>
          </ol>
          <p><a class="cta-link" href="products.html#starter">このまま練習するなら</a></p>
        </div>
      </div>
    </section>

    {''.join(sections)}
    <section id="practice" class="practice">
      <h2>最初の練習順</h2>
      <p>次の順番でログイン画面を作ると、ほとんどの基本用語を自然に使えます。</p>
      <ol>
        <li>{annotate_english("Frameでスマホ画面を作る")}</li>
        <li>{annotate_english("Textでタイトルを書く")}</li>
        <li>{annotate_english("Rectangleで入力欄とボタンを作る")}</li>
        <li>{annotate_english("Fill、Stroke、Corner Radiusで見た目を整える")}</li>
        <li>{annotate_english("Align、Spacing、Paddingで余白を整える")}</li>
        <li>{annotate_english("Auto Layoutでボタンを中身に合わせる")}</li>
        <li>{annotate_english("Componentにして再利用できるようにする")}</li>
        <li>{annotate_english("Prototypeでログイン画面からホーム画面へつなぐ")}</li>
      </ol>
      <p><a class="cta-link" href="products.html#bundle">完成データ付きで進める</a></p>
    </section>

    <section id="monetize" class="cta-section">
      <h2>次の学習へ進む</h2>
      <p>{annotate_english("無料辞書で全体像を確認したあと、作りながら覚えるスターターキット、完成データ付きの練習セット、つまずき解消ドリルへ進めます。個別サポートではなく、買い切り教材とテンプレートに絞ります。")}</p>
      <div class="revenue-note" aria-label="収益目標の目安">
        <span>入口商品 1,500円 / 主商品 2,480円 / 追加商品 1,200円</span>
        <span>おすすめ教材リンクは補助収益にする</span>
      </div>
      <div class="cta-grid">{cta_cards}</div>
    </section>

    <section id="recommended-products" class="affiliate-section">
      <p class="ad-disclosure">広告・アフィリエイトリンクを含みます</p>
      <h2>おすすめ教材・道具</h2>
      <p>{annotate_english("Figma学習と相性がよい本、UIデザイン本、作業環境グッズへの導線です。実運用では楽天アフィリエイトやAmazonアソシエイトで発行した専用リンクに差し替えます。")}</p>
      <div class="affiliate-grid">{affiliate_cards}</div>
    </section>
  </main>
  <footer class="site-footer">
    <nav aria-label="サイト情報">
      <a href="index.html">ホーム</a>
      <a href="products.html">教材・おすすめ商品</a>
      <a href="free-checklist.html">無料チェックリスト</a>
      <a href="privacy.html">プライバシーポリシー</a>
      <a href="contact.html">お問い合わせ</a>
    </nav>
    <p>このサイトはFigma初心者向けの非公式学習教材です。FigmaはFigma, Inc.の商標です。</p>
  </footer>
</body>
</html>
"""

OUT.write_text(html, encoding="utf-8")
INDEX_OUT.write_text(html, encoding="utf-8")

base_page_style = """
  <style>
    body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #111827; background: #f7f8fb; line-height: 1.8; }
    main { max-width: 860px; margin: 0 auto; padding: 48px 24px; }
    a { color: #4338ca; text-underline-offset: 3px; }
    h1 { line-height: 1.2; }
    section { margin-top: 32px; }
    .panel { padding: 22px; border: 1px solid #d8dee9; border-radius: 14px; background: #fff; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; }
    .cta-price { display: inline-flex; margin: 0 0 10px; padding: 4px 9px; border-radius: 999px; background: #f5f5f5; color: #1e1e1e; font-size: 12px; font-weight: 800; }
    .cta-link { display: inline-flex; min-height: 40px; align-items: center; padding: 8px 12px; border-radius: 8px; background: #1e1e1e; color: #fff; font-weight: 800; text-decoration: none; }
    .steps li { margin-bottom: 8px; }
    .compare { width: 100%; border-collapse: collapse; overflow: hidden; border-radius: 12px; }
    .compare th, .compare td { padding: 12px; border-bottom: 1px solid #e5e7eb; text-align: left; vertical-align: top; }
    .compare th { background: #f8fafc; color: #374151; font-size: 13px; }
    .compare tr:last-child th, .compare tr:last-child td { border-bottom: 0; }
    .diagnosis-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; }
    .diagnosis-card { padding: 16px; border: 1px solid #e5e7eb; border-radius: 12px; background: #fff; }
    .diagnosis-card h3 { margin: 0 0 8px; font-size: 17px; }
  </style>
"""

products_html = f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <title>教材・おすすめ商品 | {escape(SITE_TITLE)}</title>
  {base_page_style}
</head>
<body>
  <main>
    <p><a href="index.html">← ホームへ戻る</a></p>
    <h1>教材・おすすめ商品</h1>
    <p>無料辞書で全体像を確認したあと、作りながら覚えるための商品を選ぶページです。実運用では各ボタンをBOOTH、Gumroad、noteなどの購入URLへ差し替えます。</p>
    <section class="panel">
      <h2>商品比較</h2>
      <table class="compare">
        <thead>
          <tr><th>商品</th><th>価格目安</th><th>対象</th></tr>
        </thead>
        <tbody>
          <tr><th>入口商品</th><td>980円〜1,500円</td><td>まず最初の成果物を作りたい人</td></tr>
          <tr><th>主商品</th><td>1,980円〜2,980円</td><td>PDFとテンプレートで一通り練習したい人</td></tr>
          <tr><th>追加商品</th><td>980円〜1,980円</td><td>Auto LayoutやComponentなど特定分野を練習したい人</td></tr>
        </tbody>
      </table>
    </section>
    <section class="grid">{product_cards}</section>
    <section class="panel">
      <p class="cta-price">広告</p>
      <h2>おすすめ教材・道具</h2>
      <p>以下はFigma学習と一緒に紹介しやすいアフィリエイト枠です。実運用では楽天アフィリエイトやAmazonアソシエイトで作成した専用リンクに差し替えてください。</p>
      <div class="grid">{affiliate_cards}</div>
    </section>
    <section class="panel">
      <h2>自動化するための設定</h2>
      <ol class="steps">
        <li>入口商品、主商品、追加商品を作成し、BOOTHやGumroadなど自動ダウンロードできる販売サービスへアップロードする。</li>
        <li>商品URL定数を実際の購入URLに差し替える。</li>
        <li>購入後メール、ダウンロード、領収書は販売サービス側に任せる。</li>
        <li>個別サポートが必要な商品は置かず、PDF、テンプレート、完成データ、ドリルに絞る。</li>
      </ol>
    </section>
  </main>
</body>
</html>
"""

free_checklist_html = f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <title>無料チェックリスト | {escape(SITE_TITLE)}</title>
  {base_page_style}
</head>
<body>
  <main>
    <p><a href="index.html">← ホームへ戻る</a></p>
    <h1>Figma初心者チェックリスト</h1>
    <section class="panel">
      <h2>用語理解チェック</h2>
      <ol class="steps">
        <li>Canvas、Frame、Layerの場所を説明できる。</li>
        <li>Rectangle、Text、Fill、Strokeで簡単なボタンを作れる。</li>
        <li>Spacing、Padding、Gapの違いを見分けられる。</li>
        <li>Auto Layoutを追加し、縦並び・横並びを切り替えられる。</li>
        <li>ComponentとInstanceの関係を説明できる。</li>
        <li>Prototypeで2画面をつなげられる。</li>
      </ol>
    </section>
    <section class="diagnosis-grid">
      <article class="diagnosis-card">
        <h3>完成物診断</h3>
        <p>ボタンだけ作れる場合は入口商品、ログイン画面まで作りたい場合は主商品が向いています。</p>
      </article>
      <article class="diagnosis-card">
        <h3>つまずき診断</h3>
        <p>未理解項目が3つ以上ある場合は、用語を読むだけでなく練習データ付きで進める方が安全です。</p>
      </article>
      <article class="diagnosis-card">
        <h3>次の行動</h3>
        <p>Auto Layout、Component、Prototypeのどれかで止まったら、該当するドリルで手を動かします。</p>
      </article>
    </section>
    <section class="panel">
      <h2>不足している項目を練習で埋める</h2>
      <p>チェックが3つ以上不安な場合は、入口チュートリアルと完成データ付きの教材で確認してください。</p>
      <p><a class="cta-link" href="products.html#starter">不足している項目を練習で埋める</a></p>
    </section>
  </main>
</body>
</html>
"""

privacy_html = f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <title>プライバシーポリシー | {escape(SITE_TITLE)}</title>
  {base_page_style}
</head>
<body>
  <main>
    <p><a href="index.html">← ホームへ戻る</a></p>
    <h1>プライバシーポリシー</h1>
    <section class="panel">
      <h2>アクセス解析について</h2>
      <p>本サイトでは、今後アクセス解析ツールを利用する場合があります。取得する情報はサイト改善のために利用し、個人を特定する目的では利用しません。</p>
      <h2>広告・アフィリエイトについて</h2>
      <p>本サイトでは、広告配信サービスやアフィリエイトプログラムを利用する場合があります。商品やサービスの購入は、リンク先の条件をご確認ください。</p>
      <p>アフィリエイトリンクを経由して商品やサービスを購入した場合、本サイト運営者に報酬が発生することがあります。</p>
      <h2>お問い合わせ</h2>
      <p>本ポリシーに関するお問い合わせは、<a href="contact.html">お問い合わせページ</a>からご連絡ください。</p>
    </section>
  </main>
</body>
</html>
"""

contact_html = f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <title>お問い合わせ | {escape(SITE_TITLE)}</title>
  {base_page_style}
</head>
<body>
  <main>
    <p><a href="index.html">← ホームへ戻る</a></p>
    <h1>お問い合わせ</h1>
    <section class="panel">
      <p>教材の誤り、改善要望については、以下のメールアドレス宛にご連絡ください。</p>
      <p><a href="mailto:{escape(CONTACT_EMAIL)}">{escape(CONTACT_EMAIL)}</a></p>
      <p>公開時には、このメールアドレスを実際に受信できるものへ変更してください。</p>
    </section>
  </main>
</body>
</html>
"""

PRIVACY_OUT.write_text(privacy_html, encoding="utf-8")
CONTACT_OUT.write_text(contact_html, encoding="utf-8")
PRODUCTS_OUT.write_text(products_html, encoding="utf-8")
FREE_CHECKLIST_OUT.write_text(free_checklist_html, encoding="utf-8")
ROBOTS_OUT.write_text("User-agent: *\nAllow: /\nSitemap: " + SITE_URL + "sitemap.xml\n", encoding="utf-8")
SITEMAP_OUT.write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{escape(SITE_URL)}</loc></url>
  <url><loc>{escape(SITE_URL)}index.html</loc></url>
  <url><loc>{escape(SITE_URL)}products.html</loc></url>
  <url><loc>{escape(SITE_URL)}free-checklist.html</loc></url>
  <url><loc>{escape(SITE_URL)}privacy.html</loc></url>
  <url><loc>{escape(SITE_URL)}contact.html</loc></url>
</urlset>
""", encoding="utf-8")

print(OUT)
print(INDEX_OUT)
print(PRIVACY_OUT)
print(CONTACT_OUT)
print(PRODUCTS_OUT)
print(FREE_CHECKLIST_OUT)
print(ROBOTS_OUT)
print(SITEMAP_OUT)
