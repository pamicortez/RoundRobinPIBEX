# Monta site/index.html inserindo o roundrobin.py dentro da página (rodar sempre que o script mudar)
import pathlib
aqui = pathlib.Path(__file__).parent
py = (aqui.parent / "roundrobin.py").read_text(encoding="utf-8")
assert "</script" not in py.lower() and "<!--" not in py # o conteúdo de <script> é texto puro: não pode ter essas sequências
modelo = (aqui / "template.html").read_text(encoding="utf-8").replace("__PY_SOURCE__", py)
# index.html: versão publicada no Claude (lê pylib.json ao lado da página)
html = modelo.replace("__PYLIB__", "")
(aqui / "index.html").write_text(html, encoding="utf-8")
print("index.html:", len(html), "bytes")
# pibex_bolsas.html: arquivo único, com o openpyxl embutido (abre no computador, Google Sites, site da UEFS...)
libs = (aqui / "pylib.json").read_text(encoding="utf-8").replace("<", "\\u003c") # "<" escapado: nada fecha o <script>
unico = modelo.replace("__PYLIB__", libs)
(aqui / "pibex_bolsas.html").write_text(unico, encoding="utf-8")
print("pibex_bolsas.html:", len(unico) // 1024, "KB")
