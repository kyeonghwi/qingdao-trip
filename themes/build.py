"""index.html에 themes/<이름>.css를 얹어 /<이름>/ 페이지를 만든다. index.html이나 CSS를 고친 뒤 실행: python themes/build.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = {"airbnb": "#ffffff", "apple": "#f5f5f7"}  # 이름: 브라우저 주소창 색
FONT = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" media="print" onload="this.media=\'all\'">'


def swap(s, old, new, count=1):
    assert s.count(old) == count, f"{old!r}: {s.count(old)}번 나옴, {count}번이어야 함"
    return s.replace(old, new)


base = (ROOT / "index.html").read_text(encoding="utf-8")
common = (ROOT / "themes/common.css").read_text(encoding="utf-8")
base = swap(base, '<html lang="ko">', '<html lang="ko" data-theme="light">')
base = swap(base, "붉은 상자", "주의 상자")
base = base.replace('"img/', '"../img/')
for name, color in THEMES.items():
    css = (ROOT / f"themes/{name}.css").read_text(encoding="utf-8")
    s = swap(base, 'name="theme-color" content="#0f2a4a"', f'name="theme-color" content="{color}"')
    s = swap(s, "</style>\n</head>", f"</style>\n{FONT}\n<style>\n{common}{css}</style>\n</head>")
    (ROOT / name).mkdir(exist_ok=True)
    (ROOT / name / "index.html").write_text(s, encoding="utf-8", newline="\n")
    print(name, len(s))
