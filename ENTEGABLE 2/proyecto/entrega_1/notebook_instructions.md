# Instrucciones para ejecutar el análisis de datos

1. Crear/activar un entorno virtual (recomendado):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements_analysis.txt
```

2. Ejecutar el script (detecta automáticamente un dataset en `dataset/`):

```powershell
python data_analysis.py
```

3. Para ejecutar con un archivo de datos específico:

```powershell
python data_analysis.py --data "c:\ruta\a\archivo.csv"
```

4. Abrir Jupyter Notebook (opcional):

```powershell
jupyter notebook
```

Los resultados (plots, descripciones, etiquetas de clustering y reportes) se guardarán en `outputs/` dentro de este directorio.
