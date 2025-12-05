"""build_docs.py
Script simple para "compilar" la documentación del proyecto de la florería.

Tareas:
- Concatenar varios archivos .md en `docs/COMPLETE_DOCUMENTATION.md`.
- Si la biblioteca `markdown` está instalada, generar también `docs/COMPLETE_DOCUMENTATION.html`.

Uso:
    python build_docs.py

"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent.parent
FILES = [
    ROOT / 'instrucciones.md',
    ROOT / 'dataset' / 'base_de_datos.md',
    ROOT / 'proyecto' / 'entrega_1' / 'doc.md',
    ROOT / 'proyecto' / 'entrega_1' / 'recomendaciones.md',
]

OUT_DIR = Path(__file__).resolve().parent / 'docs'
OUT_DIR.mkdir(exist_ok=True)

def read_file(p: Path) -> str:
    try:
        return p.read_text(encoding='utf-8')
    except Exception as e:
        return f"<!-- ERROR leyendo {p}: {e} -->\n"

def build_md():
    parts = []
    for f in FILES:
        parts.append(f"<!-- BEGIN {f.name} -->\n")
        parts.append(read_file(f))
        parts.append(f"\n<!-- END {f.name} -->\n\n")
    out_md = OUT_DIR / 'COMPLETE_DOCUMENTATION.md'
    out_md.write_text('\n'.join(parts), encoding='utf-8')
    print(f"Wrote {out_md}")
    return out_md

def build_html(md_path: Path):
    try:
        import markdown
    except Exception:
        print("markdown package not installed; skipping HTML generation (pip install markdown to enable)")
        return None
    html = markdown.markdown(md_path.read_text(encoding='utf-8'))
    out_html = md_path.with_suffix('.html')
    out_html.write_text(html, encoding='utf-8')
    print(f"Wrote {out_html}")
    return out_html

def main():
    md = build_md()
    build_html(md)

if __name__ == '__main__':
    main()
