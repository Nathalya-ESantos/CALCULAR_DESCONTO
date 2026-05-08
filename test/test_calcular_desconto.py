import pytest
from desconto.desconto import calcular_desconto

@pytest.mark.parametrize("valor_total, desconto, esperado",
                         [
                             [200, 27, 146.00],
                             [100, 0, 100.00],
                             [200, 100, 0.00],
                             [0, 10, 0.00]
                         ])

def test_boletim_happy_patch(valor_total, desconto, esperado):
    assert calcular_desconto(valor_total, desconto) == esperado