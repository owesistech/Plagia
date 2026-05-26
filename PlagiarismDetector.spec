# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

datas = [('/Users/reddeath/Downloads/plagiarism-detection/app.py', '.'), ('/Users/reddeath/nltk_data', 'nltk_data'), ('/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/streamlit/static', 'streamlit/static'), ('/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/streamlit/proto', 'streamlit/proto'), ('/Users/reddeath/Downloads/plagiarism-detection/.env', '.')]
binaries = []
hiddenimports = ['streamlit.web.server.starlette.starlette_gzip_middleware', 'streamlit.web.server.starlette.starlette_app', 'streamlit.web.server.starlette.starlette_routes', 'streamlit.runtime.caching', 'streamlit.runtime.metrics_util']
tmp_ret = collect_all('streamlit')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('nltk')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('sklearn')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('pandas')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('plotly')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('beautifulsoup4')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('pywebview')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]


a = Analysis(
    ['/Users/reddeath/Downloads/plagiarism-detection/desktop_app.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='PlagiarismDetector',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='PlagiarismDetector',
)
app = BUNDLE(
    coll,
    name='PlagiarismDetector.app',
    icon=None,
    bundle_identifier='com.plagiarismdetector.app',
)
