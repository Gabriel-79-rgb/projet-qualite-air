# Projet qualité de l'air
Ce projet a pour objectif d'analyser la qualité de l'air en France en 2025 (20 villes) : ingestion de données, nettoyage, machine learning (régression et k-means) et visualisation.
(Auteur : Gabriel Goulet)

## Application
L'application Streamlit est disponible ici : https://projet-qualite-air-24cznoaguzb2bwhhfab8gk.streamlit.app/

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
random forest RMSE 8,34 / R² 0,713 contre 11,39 / 0,465 pour la régression linéaire ; k-means avec k=4 (silhouette ≈ 0,36), Grenoble isolée à cause du vent très faible.
## Limites
Données modélisées (CAMS) et non mesurées par des stations, une seule année, test limité à octobre-décembre (pas de pics estivaux), silhouette moyenne donc clusters peu nets, importance du CO à interpréter comme indicateur et non comme cause.
