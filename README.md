# Projet qualité de l'air
Auteur : Gabriel Goulet

Ce projet a pour objectif d'analyser la qualité de l'air en France en 2025 (20 villes) : ingestion de données, nettoyage, machine learning (régression et k-means) et visualisation.

## Application
L'application Streamlit est disponible ici : https://projet-qualite-air-24cznoaguzb2bwhhfab8gk.streamlit.app/

## Contenu du dépôt
```
projet-qualite-air/
├── app.py                              # Application Streamlit (carte, courbes, métriques)
├── requirements.txt                    # Dépendances de l'application (streamlit, pandas, plotly)
├── README.md                           # Présentation du projet
├── donnees/                            # Résultats exportés depuis Databricks
│   ├── qualite_air_france_2025.parquet # Données brutes issues de l'ingestion Colab (175 200 lignes)
│   ├── villes_clusters.csv             # Profil de chaque ville et cluster k-means attribué
│   ├── ozone_predictions.csv           # Ozone journalier réel et prédit (random forest)
│   ├── metriques_modeles.csv           # RMSE et R² des deux modèles de régression
│   └── importance_variables.csv        # Importance des variables du random forest
└── notebooks/                          # Notebooks du projet
    ├── 01_ingestion_openmeteo.ipynb    # Colab : récupération des données via l'API Open-Meteo
    ├── 02_nettoyage_databricks.ipynb   # Databricks : couches bronze, silver et gold (Delta)
    └── 03_ml_databricks.ipynb          # Databricks : régression et k-means, export des CSV
```

| Élément | Rôle dans le pipeline |
|---|---|
| `notebooks/01_ingestion_openmeteo.ipynb` | Ingestion : appels API sur 20 villes, fusion météo + qualité de l'air, export Parquet |
| `donnees/qualite_air_france_2025.parquet` | Données brutes produites par Colab, chargées ensuite dans Databricks |
| `notebooks/02_nettoyage_databricks.ipynb` | Nettoyage : doublons, valeurs aberrantes, variables dérivées, agrégation journalière |
| `notebooks/03_ml_databricks.ipynb` | Machine learning : régression (linéaire et random forest) et k-means |
| `donnees/` | Passage des résultats de Databricks vers Streamlit |
| `app.py` | Visualisation : application déployée sur Streamlit Community Cloud |

## Architecture
```
Open-Meteo (API météo + qualité de l'air)
        │
        ▼
Google Colab : script d'ingestion
(20 villes, données horaires 2025)
        │  fichier Parquet
        ▼
Databricks : volume raw
        │
        ▼
Databricks : nettoyage (Delta)
bronze → silver → gold
        │
        ▼
Databricks : machine learning
régression (linéaire + random forest) et k-means
        │  exports CSV
        ▼
GitHub (dossier donnees/)
        │
        ▼
Streamlit Community Cloud : application web
```

## Résultats clés
- **Régression de l'ozone** : random forest (RMSE 8,34 ; R² 0,713) contre régression linéaire (RMSE 11,39 ; R² 0,465).
- **K-means** : k=4 (silhouette ≈ 0,36). Grenoble est isolée à cause du vent très faible.

## Limites
- Données modélisées (CAMS) et non mesurées par des stations.
- Une seule année de données.
- Test limité à octobre-décembre : les pics d'ozone estivaux ne sont pas évalués.
- Silhouette moyenne : les clusters sont peu nets.
- L'importance du CO est à interpréter comme un indicateur et non comme une cause.
