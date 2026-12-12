# Gera site/pylib.json: código-fonte do openpyxl e do et_xmlfile (Python puro, que não vem no Pyodide).
# Uso: python3 montar_libs.py <wheel> <wheel> ...
import sys, json, zipfile, pathlib
arquivos = {}
for whl in sys.argv[1:]:
    with zipfile.ZipFile(whl) as z:
        for nome in z.namelist():
            if nome.endswith(".py") and ".dist-info/" not in nome:
                arquivos[nome] = z.read(nome).decode("utf-8")
destino = pathlib.Path(__file__).parent / "pylib.json"
destino.write_text(json.dumps(arquivos, ensure_ascii=False), encoding="utf-8")
print(len(arquivos), "arquivos,", destino.stat().st_size // 1024, "KB")
