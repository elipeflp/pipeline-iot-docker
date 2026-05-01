import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard de Temperaturas IoT",
    layout="wide"
)

st.title("Dashboard de Temperaturas IoT")
st.write("Análise de leituras de temperatura coletadas por dispositivos IoT.")

# Carregamento do CSV
df = pd.read_csv("data/IOT-temp.csv")

# Renomeando colunas para facilitar o uso
df = df.rename(columns={
    "room_id/id": "dispositivo",
    "noted_date": "data_hora",
    "temp": "temperatura",
    "out/in": "ambiente"
})

# Conversão dos dados
df["data_hora"] = pd.to_datetime(df["data_hora"], errors="coerce")
df["temperatura"] = pd.to_numeric(df["temperatura"], errors="coerce")

# Removendo registros inválidos
df = df.dropna(subset=["data_hora", "temperatura"])

# Criando colunas auxiliares
df["data"] = df["data_hora"].dt.date
df["hora"] = df["data_hora"].dt.hour

st.subheader("Prévia dos Dados")
st.dataframe(df.head(20))

st.write("Total de registros carregados:", len(df))

# Gráfico 1
st.header("1. Média de Temperatura por Dispositivo")

df_media = df.groupby("dispositivo", as_index=False)["temperatura"].mean()
df_media = df_media.rename(columns={"temperatura": "temperatura_media"})

fig1 = px.bar(
    df_media,
    x="dispositivo",
    y="temperatura_media",
    title="Média de Temperatura por Dispositivo",
    labels={
        "dispositivo": "Dispositivo",
        "temperatura_media": "Temperatura Média (°C)"
    }
)

st.plotly_chart(fig1, use_container_width=True)

# Gráfico 2
st.header("2. Quantidade de Leituras por Hora")

df_hora = df.groupby("hora", as_index=False).size()
df_hora = df_hora.rename(columns={"size": "quantidade_leituras"})

fig2 = px.line(
    df_hora,
    x="hora",
    y="quantidade_leituras",
    markers=True,
    title="Quantidade de Leituras por Hora do Dia",
    labels={
        "hora": "Hora do Dia",
        "quantidade_leituras": "Quantidade de Leituras"
    }
)

st.plotly_chart(fig2, use_container_width=True)

# Gráfico 3
st.header("3. Temperaturas Máximas e Mínimas por Dia")

df_dia = df.groupby("data")["temperatura"].agg(["max", "min"]).reset_index()
df_dia = df_dia.rename(columns={
    "max": "temperatura_maxima",
    "min": "temperatura_minima"
})

fig3 = px.line(
    df_dia,
    x="data",
    y=["temperatura_maxima", "temperatura_minima"],
    title="Temperaturas Máximas e Mínimas por Dia",
    labels={
        "data": "Data",
        "value": "Temperatura (°C)",
        "variable": "Indicador"
    }
)

st.plotly_chart(fig3, use_container_width=True)

# Insights
st.header("Principais Insights")

media_geral = df["temperatura"].mean()
maior_temp = df["temperatura"].max()
menor_temp = df["temperatura"].min()
hora_mais_leituras = df_hora.sort_values("quantidade_leituras", ascending=False).iloc[0]["hora"]

st.write(f"A temperatura média geral registrada foi de **{media_geral:.2f}°C**.")
st.write(f"A maior temperatura registrada foi de **{maior_temp:.2f}°C**.")
st.write(f"A menor temperatura registrada foi de **{menor_temp:.2f}°C**.")
st.write(f"O horário com maior quantidade de leituras foi às **{int(hora_mais_leituras)}h**.")