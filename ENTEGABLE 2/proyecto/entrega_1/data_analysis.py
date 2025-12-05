"""Análisis de datos y pipeline ML básico para el proyecto Florería.

Este script busca un dataset tabular dentro del workspace (carpeta `dataset/`),
carga el primer archivo CSV/XLSX que encuentre (o se le puede pasar con
`--data`), realiza EDA (análisis exploratorio), guarda gráficos y resultados,
ejecuta PCA y clustering con KMeans, y si detecta una columna objetivo
intenta entrenar un clasificador RandomForest simple.

Ejemplos de uso:
    python data_analysis.py                # detecta dataset en ../..\dataset
    python data_analysis.py --data ruta/al/archivo.csv

Los resultados se guardan en `outputs/` (creado junto a este script).
"""

import argparse
import os
import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = os.path.dirname(__file__)
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def find_dataset(start_dir):
    patterns = ["**/*.csv", "**/*.xlsx", "**/*.xls"]
    for pat in patterns:
        found = glob.glob(os.path.join(start_dir, pat), recursive=True)
        if found:
            return found[0]
    return None


def load_dataset(path):
    if path.lower().endswith('.csv'):
        return pd.read_csv(path)
    else:
        return pd.read_excel(path)


def basic_eda(df):
    # Información general
    print("Dimensiones:", df.shape)
    print("Tipos de columnas:\n", df.dtypes)
    print("Valores faltantes (por columna):\n", df.isna().sum())
    desc = df.describe(include='all').transpose()
    desc.to_csv(os.path.join(OUTPUT_DIR, 'describe.csv'))

    # Histogramas de variables numéricas
    numeric = df.select_dtypes(include=[np.number])
    if not numeric.empty:
        numeric.hist(bins=20, figsize=(12, 8))
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, 'numeric_histograms.png'))
        plt.close()

        # Mapa de correlación
        corr = numeric.corr()
        plt.figure(figsize=(10, 8))
        sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm')
        plt.title('Correlación (variables numéricas)')
        plt.savefig(os.path.join(OUTPUT_DIR, 'correlation_heatmap.png'))
        plt.close()

    # Valores más frecuentes en columnas categóricas (hasta 6 columnas)
    cats = df.select_dtypes(include=['object'])
    for col in cats.columns[:6]:
        vc = df[col].value_counts().head(10)
        vc.to_csv(os.path.join(OUTPUT_DIR, f'top_values_{col}.csv'))


def run_pca_and_clustering(df, n_clusters=3):
    # Preparar datos numéricos para PCA y clustering
    numeric = df.select_dtypes(include=[np.number]).dropna(axis=1, how='all')
    numeric = numeric.fillna(numeric.mean())
    if numeric.shape[1] < 2:
        print('No hay suficientes variables numéricas para PCA/clustering.')
        return

    pca = PCA(n_components=min(5, numeric.shape[1]))
    Xp = pca.fit_transform(numeric)
    pd.DataFrame(Xp, columns=[f'PC{i+1}' for i in range(Xp.shape[1])]).to_csv(
        os.path.join(OUTPUT_DIR, 'pca_components.csv'), index=False)

    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(Xp)
    pd.Series(labels, name='kmeans_label').to_csv(os.path.join(OUTPUT_DIR, 'kmeans_labels.csv'), index=False)

    # Gráfico de dispersión usando las dos primeras componentes principales
    if Xp.shape[1] >= 2:
        plt.figure(figsize=(8, 6))
        sns.scatterplot(x=Xp[:, 0], y=Xp[:, 1], hue=labels, palette='tab10')
        plt.title('Clusters KMeans sobre las dos primeras componentes principales')
        plt.savefig(os.path.join(OUTPUT_DIR, 'pca_kmeans_scatter.png'))
        plt.close()


def try_classification(df):
    # Heurística: buscar nombres comunes para la variable objetivo
    possible_targets = [c for c in df.columns if c.lower() in ('target', 'label', 'class', 'y')]
    if not possible_targets:
        print('No se encontró una columna objetivo evidente; se omite clasificación supervisada.')
        return

    target_col = possible_targets[0]
    print('Intentando clasificación con la columna objetivo:', target_col)
    df2 = df.copy()
    y = df2[target_col]
    X = df2.select_dtypes(include=[np.number]).fillna(0)
    if X.empty:
        print('No hay características numéricas disponibles para clasificación.')
        return

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print('Precisión de clasificación:', acc)
    with open(os.path.join(OUTPUT_DIR, 'classification_report.txt'), 'w', encoding='utf-8') as fh:
        fh.write(f'Precisión: {acc}\n')
        fh.write(classification_report(y_test, preds))


def main():
    parser = argparse.ArgumentParser(description='Data analysis for Florería project')
    parser.add_argument('--data', help='Path to dataset file (CSV/XLSX)', default=None)
    parser.add_argument('--clusters', type=int, default=3, help='Number of clusters for KMeans')
    args = parser.parse_args()

    data_path = args.data
    if data_path is None:
        # buscar automáticamente la carpeta dataset en el workspace
        workspace_root = os.path.abspath(os.path.join(BASE_DIR, '..', '..'))
        candidate = find_dataset(workspace_root)
        if candidate is None:
            print('No se encontró un dataset automáticamente. Usa --data para pasar un archivo.')
            return
        data_path = candidate

    print('Usando dataset:', data_path)
    df = load_dataset(data_path)
    basic_eda(df)
    run_pca_and_clustering(df, n_clusters=args.clusters)
    try_classification(df)
    print('Outputs saved to', OUTPUT_DIR)


if __name__ == '__main__':
    main()
