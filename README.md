# はい・いいえ フローチャート作成ツール

「はい」「いいえ」で分かれる流れの図を作って、PowerPoint（.pptx）に保存する HTML ツールです。
公開ページ https://yamamotowt08.github.io/yesno-flowchart-tool/ を開くと、そのまま使えます。
ファイルで使うときは、[リリース](https://github.com/yamamotowt08/yesno-flowchart-tool/releases/latest) の `yesno-flowchart-tool.html`（または `はい・いいえフローチャート作成ツール.html`）を Edge か Chrome で開きます。インターネットにつながっていなくても動きます。
書いた内容はそのパソコンの中だけで使い、どこにも送りません。

## 使い方

1. **流れを書く**：上から順に 1 つずつ書きます（Enter で次の行が増えます）。
   - □ 作業 … 四角
   - ◇ 質問 … ひし形。下に「はい のとき」「いいえ のとき」の欄ができます
   - ○ 開始・終了 … 角の丸い四角。枝のいちばん最後に置くと、そこで終わります
   - ↩ もどる … えらんだ手順へもどる矢印
2. **図を確かめる**：「はい」は下へ、「いいえ」は右へ のびます。枝の最後は、質問の次の手順へ合流します。
3. **PowerPoint に保存**：四角・ひし形・矢印はそのまま PowerPoint で直せます（矢印は図形にくっついています）。

書いた内容は、同じパソコンの同じブラウザーなら、閉じても残ります。

## 作り直し

```
python3 tools/build.py
```

`web/app.html` が元です。PowerPoint のひな形（python-pptx の標準テンプレート）を埋め込んで、`はい・いいえフローチャート作成ツール.html`・`index.html`（公開ページ）・`dist/yesno-flowchart-tool.html`（リリース用）を作ります。
