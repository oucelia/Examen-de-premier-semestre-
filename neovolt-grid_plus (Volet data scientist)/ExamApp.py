import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# =====================================================
# CONFIG PAGE
# =====================================================

st.set_page_config(
    page_title="Prédiction Consommation Énergétique",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Prédiction de Consommation Énergétique")
st.markdown("---")

# =====================================================
# CHARGEMENT DES DONNEES
# =====================================================

@st.cache_data
def load_data():
    consommation = pd.read_csv("releves_consommation.csv")
    meteo = pd.read_csv("meteo.csv")
    compteur = pd.read_csv("compteurs.csv")
    client = pd.read_csv("clients.csv")

    consommation["date"] = pd.to_datetime(consommation["date"])
    meteo["date"] = pd.to_datetime(meteo["date"])

    data = consommation.merge(meteo, on=["date", "zone"], how="inner")
    data = data.merge(compteur, on=["id_pdl", "zone"], how="left")
    data = data.merge(client, on="id_client", how="left")

    data["mois"] = data["date"].dt.month
    data["jour_semaine"] = data["date"].dt.dayofweek
    data["amplitude_temp"] = data["temp_max_c"] - data["temp_min_c"]

    return data

data_raw = load_data()

# =====================================================
# PREPARATION ML
# =====================================================

@st.cache_data
def prepare_ml(data_raw):
    data = data_raw.copy().dropna()

    data = pd.get_dummies(
        data,
        columns=[
            "zone", "type_client", "type_chauffage",
            "type_compteur", "statut", "segment", "commune",
            "mois", "jour_semaine"
        ],
        drop_first=True
    )

    data = data.drop(columns=[
        "date", "date_pose", "date_entree",
        "id_pdl", "id_client", "code_postal",
        "nb_personnes_foyer", "surface_m2"
    ], errors="ignore")

    X = data.drop(columns=["consommation_kwh"])
    X = X.select_dtypes(exclude=["object"])
    y = data["consommation_kwh"]

    return train_test_split(X, y, test_size=0.2, random_state=42)

X_train, X_test, y_train, y_test = prepare_ml(data_raw)

# =====================================================
# TRAIN MODELS
# =====================================================

@st.cache_resource
def train_models(X_train, y_train):
    model_gb = HistGradientBoostingRegressor(
        max_iter=100,
        learning_rate=0.1,
        max_depth=5,
        random_state=42
    )
    model_gb.fit(X_train, y_train)

    model_lr = LinearRegression()
    model_lr.fit(X_train, y_train)

    return model_gb, model_lr

model_gb, model_lr = train_models(X_train, y_train)

y_pred_gb = model_gb.predict(X_test)
y_pred_lr = model_lr.predict(X_test)

# =====================================================
# TABS
# =====================================================

tab1, tab2, tab3 = st.tabs([
    "📊 Analyse des données",
    "🤖 Comparaison des modèles",
    "🔮 Prédiction"
])

# =====================================================
# TAB 1
# =====================================================

with tab1:
    st.subheader("Analyse exploratoire")

    col1, col2 = st.columns(2)

    with col1:
        zone_conso = data_raw.groupby("zone")["consommation_kwh"].sum()
        fig1, ax1 = plt.subplots()
        sns.barplot(x=zone_conso.index, y=zone_conso.values, ax=ax1)
        plt.xticks(rotation=45)
        st.pyplot(fig1)

    with col2:
        seg_conso = data_raw.groupby("segment")["consommation_kwh"].sum()
        fig2, ax2 = plt.subplots()
        ax2.bar(seg_conso.index, seg_conso.values)
        plt.xticks(rotation=45)
        st.pyplot(fig2)

    fig3, ax3 = plt.subplots()
    ax3.scatter(data_raw["temp_moyenne_c"], data_raw["consommation_kwh"], alpha=0.3)
    st.pyplot(fig3)

# =====================================================
# TAB 2
# =====================================================

with tab2:
    st.subheader("Comparaison des modèles")

    metrics_gb = {
        "MAE": mean_absolute_error(y_test, y_pred_gb),
        "RMSE": np.sqrt(mean_squared_error(y_test, y_pred_gb)),
        "R²": r2_score(y_test, y_pred_gb)
    }

    metrics_lr = {
        "MAE": mean_absolute_error(y_test, y_pred_lr),
        "RMSE": np.sqrt(mean_squared_error(y_test, y_pred_lr)),
        "R²": r2_score(y_test, y_pred_lr)
    }

    col1, col2 = st.columns(2)

    with col1:
        st.write("Gradient Boosting")
        st.metric("MAE", round(metrics_gb["MAE"], 3))
        st.metric("RMSE", round(metrics_gb["RMSE"], 3))
        st.metric("R²", round(metrics_gb["R²"], 3))

    with col2:
        st.write("Régression Linéaire")
        st.metric("MAE", round(metrics_lr["MAE"], 3))
        st.metric("RMSE", round(metrics_lr["RMSE"], 3))
        st.metric("R²", round(metrics_lr["R²"], 3))

    st.info("Gradient Boosting est globalement meilleur.")

# =====================================================
# TAB 3 (CORRIGÉ)
# =====================================================

with tab3:
    st.subheader("Prédire une consommation")

    col1, col2, col3 = st.columns(3)

    with col1:
        temp = st.number_input("Température moyenne", 12.0)
        temp_min = st.number_input("Température min", 8.0)
        temp_max = st.number_input("Température max", 16.0)

    with col2:
        zone = st.selectbox("Zone", sorted(data_raw["zone"].unique()))
        segment = st.selectbox("Segment", sorted(data_raw["segment"].unique()))
        mois = st.slider("Mois", 1, 12, 6)

    with col3:
        jour_semaine = st.slider("Jour semaine", 0, 6, 2)

    if st.button("Prédire"):
        input_data = pd.DataFrame(np.zeros((1, X_train.shape[1])), columns=X_train.columns)

        input_data["temp_moyenne_c"] = temp
        input_data["temp_min_c"] = temp_min
        input_data["temp_max_c"] = temp_max
        input_data["amplitude_temp"] = temp_max - temp_min

        if f"mois_{mois}" in input_data.columns:
            input_data[f"mois_{mois}"] = 1

        if f"jour_semaine_{jour_semaine}" in input_data.columns:
            input_data[f"jour_semaine_{jour_semaine}"] = 1

        if f"zone_{zone}" in input_data.columns:
            input_data[f"zone_{zone}"] = 1

        if f"segment_{segment}" in input_data.columns:
            input_data[f"segment_{segment}"] = 1

        pred_gb = max(0, model_gb.predict(input_data)[0])
        pred_lr = max(0, model_lr.predict(input_data)[0])

        st.success(f"Consommation estimée : {pred_gb:.2f} kWh")

        col_a, col_b = st.columns(2)
        col_a.metric("Gradient Boosting", f"{pred_gb:.2f} Kwh")
        col_b.metric("Régression Linéaire", f"{pred_lr:.2f} Kwh")