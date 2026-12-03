# %%

import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA

df = pd.read_csv("../data/coffes_sales.csv")
df["data"] = pd.to_datetime(df["data"])
df = df.sort_values("data")
print(df.head())

dias = 7
treino = df.iloc[:-dias]
teste = df.iloc[-dias:].copy()
print("Dias no treino:", len(treino))
print("Dias no teste:", len(teste))

modelo = AutoARIMA(season_length=7)
modelo.fit(treino["vendas"])

previsao = modelo.predict(h=dias)
teste["previsao"] = previsao["mean"]
print(teste.round(1))

fig = px.line(
    teste, x="data", 
    y=["vendas", "previsao"], 
    markers=True,
    title="Últimos 7 dias: vendas reais e previsão",
    labels={"data": "Data", "value": "Unidades vendidas", "variable": "Série"},
)
fig.show()

erro = (teste["vendas"] - teste["previsao"]).abs().mean()
print(f"O erro médio foi de {erro:.1f} unidades vendidas por dia.")

modelo.fit(df["vendas"])
futuro = pd.DataFrame({
    "data": pd.date_range(df["data"].max() + pd.Timedelta(days=1), periods=7),
    "previsao": modelo.predict(h=7)["mean"],
})
print(futuro.round(1))

fig_final = px.line(
    df, x="data", y="vendas",
    title="Vendas da cafeteria e previsão dos próximos 7 dias",
    labels={"data": "Data", "vendas": "Unidades vendidas"},
)
fig_final.update_traces(name="Vendas reais", showlegend=True, line_color="royalblue")
fig_final.add_scatter(
    x=futuro["data"], y=futuro["previsao"],
    mode="lines+markers", name="Previsão Auto ARIMA",
    line=dict(color="darkorange"),
)
fig_final.show()

#%%