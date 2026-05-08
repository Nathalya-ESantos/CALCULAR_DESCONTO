import pytest
from desconto.desconto import calcular_desconto

def test_valor_negativo():
    with pytest.raises(ValueError, match="Erro: O valor do produto não pode ser negativo."):
        calcular_desconto(-5, -10)

def test_simbolo_sifrao():
    with pytest.raises(TypeError, match="Erro: O valor total e o desconto devem ser numéricos."):
        calcular_desconto("R$", "")

def test_string():
    with pytest.raises(TypeError, match="Erro: O valor total e o desconto devem ser numéricos."):
        calcular_desconto("ABCDEF", "")

def test_desc_maior_100():
    with pytest.raises(ValueError, match="Erro: O desconto deve estar entre 0 e 100."):
        calcular_desconto(100, 150)

def test_campo_branco():
    with pytest.raises(TypeError, match="Erro: O valor total e o desconto devem ser numéricos."):
        calcular_desconto("", "")

def test_desc_negativo():
    with pytest.raises(TypeError, match="Erro: O valor total e o desconto devem ser numéricos."):
        calcular_desconto("-20%", "")

def test_caracteres_especiais():
    with pytest.raises(TypeError, match="Erro: O valor total e o desconto devem ser numéricos."):
        calcular_desconto("!?%$#@", "")