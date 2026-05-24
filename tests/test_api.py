import pytest
import pandas as pd
from utils.api import processar_dados, buscar_dados_api, API_BASE_URL

# Um "Mock" (Simulação) do JSON que a API real retorna
DADOS_MOCK = {
    "USDBRL": {
        "code": "USD",
        "codein": "BRL",
        "name": "Dólar Americano/Real Brasileiro",
        "high": "5.10",
        "low": "4.95",
        "varBid": "0.05",
        "pctChange": "1.02",
        "bid": "5.05",
        "ask": "5.06"
    },
    "EURBRL": {
        "code": "EUR",
        "codein": "BRL",
        "name": "Euro/Real Brasileiro",
        "high": "5.50",
        "low": "5.40",
        "varBid": "0.02",
        "pctChange": "0.50",
        "bid": "5.45",
        "ask": "5.46"
    }
}

def test_processar_dados_sucesso():
    df = processar_dados(DADOS_MOCK)
    
    assert isinstance(df, pd.DataFrame)
    
    assert len(df) == 2

    assert "Moeda" in df.columns
    assert df.iloc[0]["Moeda"] == "Dólar Americano"
    assert df.iloc[0]["Valor de Compra (R$)"] == 5.05
    assert df.iloc[1]["Código"] == "EUR"

def test_processar_dados_vazio():
    df = processar_dados({})
    assert isinstance(df, pd.DataFrame)
    assert df.empty

def test_buscar_dados_api(requests_mock):
    moedas = ["Dólar Americano (USD)", "Euro (EUR)"]
    url_esperada = f"{API_BASE_URL}USD-BRL,EUR-BRL"
    
    requests_mock.get(url_esperada, json=DADOS_MOCK, status_code=200)
    
    resultado = buscar_dados_api(moedas)
    
    assert resultado == DADOS_MOCK
    assert "USDBRL" in resultado