# はい・いいえ フローチャート作成ツール

「はい」「いいえ」で分かれる流れの図を作って、PowerPoint（.pptx）に保存する HTML ツールです。
公開ページ https://yamamotowt08.github.io/yesno-flowchart-tool/ を開くと、そのまま使えます。
ファイルで使うときは、[リリース](https://github.com/yamamotowt08/yesno-flowchart-tool/releases/latest) の `yesno-flowchart-tool.html`（または `はい・いいえフローチャート作成ツール.html`）を Edge か Chrome で開きます。インターネットにつながっていなくても動きます。
書いた内容はそのパソコンの中だけで使い、どこにも送りません。

## EXE 版（Windows のアプリ）

[リリース](https://github.com/yamamotowt08/yesno-flowchart-tool/releases/latest) の `YesNoFlowTool.zip` をダウンロードして展開し、`はい・いいえフローチャート作成ツール.exe` をダブルクリックします。

- EXE 1 つで動きます（共有フォルダに置いたままでも使えます）。作業用のファイルは各自のパソコンの `%LOCALAPPDATA%\YesNoFlowTool` に作ります
- 「PowerPoint に保存」を押すと、Windows の保存の画面が出るので、場所と名前を選んで保存します
- Windows 10・11 に入っている .NET Framework 4.8 と Microsoft Edge WebView2 ランタイムで動きます
- ZIP の中には、同じ中身の HTML 版と、部品の利用条件（THIRD_PARTY_LICENSES.txt）も入っています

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

EXE も作るとき（.NET SDK 8 が必要）：

```
PATH=$HOME/.dotnet:$PATH python3 tools/build_app.py
```

`dist/はい・いいえフローチャート作成ツール.exe` と、配る `dist/YesNoFlowTool.zip` ができます。EXE は `app/`（.NET Framework 4.8 + WebView2）で、ツール本体の HTML と WebView2 の DLL を中に入れています。

`web/app.html` が元です。PowerPoint のひな形（python-pptx の標準テンプレート）を埋め込んで、`はい・いいえフローチャート作成ツール.html`・`index.html`（公開ページ）・`dist/yesno-flowchart-tool.html`（リリース用）を作ります。
