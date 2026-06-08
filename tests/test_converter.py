import pytest
from utils.converter import calcular_conversao

def test_conversao_real_para_dolar():
    resultado = calcular_conversao(valor=100.0, taxa_origem=1.0, taxa_destino=5.0)
    assert resultado == 20.0

def test_conversao_dolar_para_real():
    resultado = calcular_conversao(valor=10.0, taxa_origem=5.0, taxa_destino=1.0)
    assert resultado == 50.0

def test_conversao_cruzada_dolar_para_euro():
    resultado = calcular_conversao(valor=100.0, taxa_origem=5.0, taxa_destino=5.5)
    assert round(resultado, 2) == 90.91

def test_conversao_valor_zero():
    resultado = calcular_conversao(valor=0.0, taxa_origem=5.0, taxa_destino=5.5)
    assert resultado == 0.0