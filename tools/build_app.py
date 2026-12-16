#!/usr/bin/env python3
"""Windows 用のアプリ（EXE 1 つ）と、配る ZIP を作る。

    PATH=$HOME/.dotnet:$PATH python3 tools/build_app.py

1. tools/build.py で HTML 版（はい・いいえフローチャート作成ツール.html・公開ページの index.html・
   dist/yesno-flowchart-tool.html）を作り、アプリに入れるツール本体（app/tool.html）にする
2. app/ の起動アプリ（.NET Framework 4.8 + WebView2）をビルドする。ツール本体と WebView2 の DLL は EXE の中に入る
3. dist/ に はい・いいえフローチャート作成ツール.exe と、EXE・HTML 版・部品の利用条件を入れた YesNoFlowTool.zip を作る。
   GitHub のリリースには日本語のファイル名を置けないので、配るのは ZIP（名前は英数字）にする
"""
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXE = ROOT / 'app' / 'bin' / 'Release' / 'net48' / 'YesNoFlowTool.exe'
DIST = ROOT / 'dist'
HTML = ROOT / 'はい・いいえフローチャート作成ツール.html'
APP_NAME = 'はい・いいえフローチャート作成ツール.exe'
ZIP_NAME = 'YesNoFlowTool.zip'


class ShiftJisName(zipfile.ZipInfo):
    """ZIP の中の日本語のファイル名を Shift_JIS で書く。
    日本語の Windows のエクスプローラーで展開しても、名前が文字化けしないように。"""
    def _encodeFilenameFlags(self):
        return self.filename.encode('cp932'), self.flag_bits & ~0x800


def run(cmd, cwd):
    print('>', ' '.join(cmd))
    subprocess.run(cmd, cwd=cwd, check=True)


run([sys.executable, 'tools/build.py'], ROOT)
shutil.copy2(HTML, ROOT / 'app' / 'tool.html')
run(['dotnet', 'build', '-c', 'Release', '--nologo'], ROOT / 'app')

shutil.copy2(EXE, DIST / APP_NAME)
files = [(EXE, APP_NAME), (HTML, HTML.name), (ROOT / 'vendor' / 'THIRD_PARTY_LICENSES.txt', 'THIRD_PARTY_LICENSES.txt')]
with zipfile.ZipFile(DIST / ZIP_NAME, 'w') as z:
    for src, name in files:
        info = ShiftJisName.from_file(src, name)
        info.compress_type = zipfile.ZIP_DEFLATED
        with open(src, 'rb') as f:
            z.writestr(info, f.read())
for name in (APP_NAME, ZIP_NAME):
    print(f'dist/{name} を作りました（{(DIST / name).stat().st_size // 1024} KB）')
