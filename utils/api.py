import requests
import pandas as pd
import streamlit as st

API_BASE_URL = "https://economia.awesomeapi.com.br/json/last/"

OPCOES_MOEDAS = {
    "Dólar Americano (USD)": "USD",
    "Euro (EUR)": "EUR",
    "Libra Esterlina (GBP)": "GBP",
    "Peso Argentino (ARS)": "ARS",
    "Dólar Canadense (CAD)": "CAD",
    "Iene Japonês (JPY)": "JPY",
}

def buscar_dados_api(moedas_selecionadas: list) -> dict:
    codigos_api = [f"{OPCOES_MOEDAS[moeda]}-BRL" for moeda in moedas_selecionadas]
    string_moedas = ",".join(codigos_api)
    url = f"{API_BASE_URL}{string_moedas}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Erro ao conectar com a API: {e}")
        return None

def processar_dados(dados_api: dict) -> pd.DataFrame:
    if not dados_api:
        return pd.DataFrame()
        
    lista_dados = []
    for chave, info in dados_api.items():
        lista_dados.append({
            "Moeda": info["name"].split("/")[0].strip(),
            "Código": info["code"],
            "Valor de Compra (R$)": float(info["bid"]),
            "Variação (%)": float(info["pctChange"]),
            "Máxima (R$)": float(info["high"]),
            "Mínima (R$)": float(info["low"])
        })
    return pd.DataFrame(lista_dados)