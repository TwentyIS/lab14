import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Carga de datos
@st.cache_data
def load_data():
    return pd.read_csv('dataset_personal.csv')

df = load_data()

# Configuración y visualizaciones
st.title("Dashboard de Riesgo de Morosidad Bancaria")
tasa_morosidad = (df['es_moroso'].sum() / len(df)) * 100
st.metric(label="Tasa de Morosidad Actual", value=f"{tasa_morosidad:.2f}%")

st.subheader("Ingreso Promedio por Estado de Morosidad")
fig1, ax1 = plt.subplots()
sns.barplot(x='es_moroso', y='ingreso_mensual', data=df, ax=ax1)
st.pyplot(fig1)

st.subheader("Distribución del Ratio Deuda/Ingreso")
fig2, ax2 = plt.subplots()
sns.histplot(df['ratio_deuda_ingreso'], kde=True, ax=ax2)
st.pyplot(fig2)

st.subheader("Relación Edad vs Deuda")
fig3, ax3 = plt.subplots()
sns.scatterplot(x='edad', y='deuda_total', hue='es_moroso', data=df, ax=ax3)
st.pyplot(fig3)
