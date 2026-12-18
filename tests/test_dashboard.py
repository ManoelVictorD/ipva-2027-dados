from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_index_csp_sem_frame_ancestors():
    html = (RAIZ / "docs/index.html").read_text("utf-8")
    assert "Content-Security-Policy" in html
    assert "frame-ancestors" not in html


def test_sem_http_externo():
    for nome in ("index.html", "metodologia.html", "fontes.html"):
        assert "http://" not in (RAIZ / "docs" / nome).read_text("utf-8")


def test_app_js_sem_console_e_com_frame_buster():
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    assert "console." not in js
    assert "window.top !== window.self" in js


def test_relatorio_sem_script():
    from ipva_2027_dados.build import build
    from ipva_2027_dados.report import render

    build()
    html = render().read_text("utf-8")
    assert "<script" not in html
    assert "frame-ancestors" not in html
    assert "Content-Security-Policy" in html


def test_security_txt():
    txt = (RAIZ / "docs/.well-known/security.txt").read_text("utf-8")
    assert "Contact:" in txt and "Expires:" in txt
