import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Qualité de l'air en France", layout="wide")

@st.cache_data
def charger():
    villes = pd.read_csv("donnees/villes_clusters.csv")
    preds = pd.read_csv("donnees/ozone_predictions.csv", parse_dates=["date"])
    metriques = pd.read_csv("donnees/metriques_modeles.csv", index_col=0)
    importance = pd.read_csv("donnees/importance_variables.csv", index_col=0)
    importance.columns = ["importance"]
    return villes, preds, metriques, importance

villes, preds, metriques, importance = charger()
villes["cluster"] = villes["cluster"].astype(str)

st.title("Qualité de l'air en France (2025)")
st.caption("Données : Open-Meteo (météo + qualité de l'air modélisée CAMS). "
           "Pipeline : Colab (ingestion) → Databricks (nettoyage, ML) → Streamlit.")

# --- Carte des clusters ---
st.header("1. Profils de villes (k-means)")
col1, col2 = st.columns([2, 1])

with col1:
    fig = px.scatter_map(
        villes, lat="latitude", lon="longitude", color="cluster",
        hover_name="ville",
        hover_data={"temp_moy": ":.1f", "no2_moy": ":.1f", "ozone_moy": ":.1f",
                    "latitude": False, "longitude": False},
        zoom=4.5, height=500,
    )
    fig.update_traces(marker={"size": 14})
    fig.update_layout(map_style="open-street-map", margin=dict(l=0, r=0, t=0, b=0))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Moyennes par cluster")
    cols = ["temp_moy", "vent_moy", "rayonnement_moy", "no2_moy", "pm25_moy", "ozone_moy", "co_moy"]
    st.dataframe(villes.groupby("cluster")[cols].mean().round(2))

# --- Nuage de points des clusters ---
st.subheader("Clusters en deux dimensions")
variables = ["temp_moy", "vent_moy", "rayonnement_moy", "no2_moy", "pm25_moy", "ozone_moy", "co_moy"]
c1, c2 = st.columns(2)
x_var = c1.selectbox("Axe X", variables, index=3)
y_var = c2.selectbox("Axe Y", variables, index=5)
fig_km = px.scatter(villes, x=x_var, y=y_var, color="cluster", text="ville",
                    hover_name="ville")
fig_km.update_traces(marker={"size": 12}, textposition="top center")
fig_km.update_layout(height=500)
st.plotly_chart(fig_km, use_container_width=True)
st.caption("Le k-means a été calculé sur les sept variables normalisées : "
           "une projection en deux variables ne montre qu'une partie de la séparation.")

# --- Ozone réel vs prédit ---
st.header("2. Ozone : réel vs prédit (random forest)")
ville = st.selectbox("Choisis une ville", sorted(preds["ville"].unique()))
sub = preds[preds["ville"] == ville].sort_values("date")
fig2 = px.line(sub, x="date", y=["ozone_moy", "ozone_pred_rf"],
               labels={"value": "Ozone (µg/m³)", "date": "Date", "variable": "Série"})
st.plotly_chart(fig2, use_container_width=True)
st.caption("Le modèle est entraîné sur janvier-septembre et évalué sur octobre-décembre. "
           "Avant octobre, les prédictions portent sur des données déjà vues à l'entraînement.")

# --- Prédit vs réel ---
st.subheader("Prédit vs réel (période de test : oct.-déc.)")
test = preds[preds["date"] >= "2025-10-01"]
fig_sc = px.scatter(test, x="ozone_moy", y="ozone_pred_rf", opacity=0.4,
                    labels={"ozone_moy": "Ozone réel (µg/m³)",
                            "ozone_pred_rf": "Ozone prédit (µg/m³)"})
m = float(max(test["ozone_moy"].max(), test["ozone_pred_rf"].max()))
fig_sc.add_shape(type="line", x0=0, y0=0, x1=m, y1=m,
                 line=dict(color="red", dash="dash"))
fig_sc.update_layout(height=450)
st.plotly_chart(fig_sc, use_container_width=True)

# --- Métriques ---
st.header("3. Performance des modèles")
c1, c2 = st.columns(2)
with c1:
    st.subheader("RMSE et R² (test : oct.-déc.)")
    st.dataframe(metriques)
with c2:
    st.subheader("Importance des variables")
    fig3 = px.bar(importance.sort_values("importance"), orientation="h")
    fig3.update_layout(showlegend=False, xaxis_title="Importance", yaxis_title="")
    st.plotly_chart(fig3, use_container_width=True)
