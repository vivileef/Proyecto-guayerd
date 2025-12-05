"""print_docs.py
Imprime por consola la documentación concatenada del proyecto de la florería.

Uso:
    python print_docs.py

Opcional: si existe el archivo generado docs/COMPLETE_DOCUMENTATION.md lo imprimirá; si no,
concatenará los archivos fuente y los imprimirá.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent.parent
DOC_DIR = Path(__file__).resolve().parent / 'docs'
MD_FILE = DOC_DIR / 'COMPLETE_DOCUMENTATION.md'
FILES = [
    ROOT / 'instrucciones.md',
    ROOT / 'dataset' / 'base_de_datos.md',
    ROOT / 'proyecto' / 'entrega_1' / 'doc.md',
    ROOT / 'proyecto' / 'entrega_1' / 'recomendaciones.md',
]

def read_file(p: Path) -> str:
    try:
        return p.read_text(encoding='utf-8')
    except Exception as e:
        return f"[ERROR leyendo {p}: {e}]\n"

def build_text():
    parts = []
    for f in FILES:
        parts.append(f"\n\n===== {f.name} =====\n")
        parts.append(read_file(f))
    return '\n'.join(parts)

def main():
    if MD_FILE.exists():
        text = read_file(MD_FILE)
    else:
        text = build_text()
    # Print with safe encoding
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    print(text)

if __name__ == '__main__':
    main()
