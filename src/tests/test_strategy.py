from src.strategies.correios import CorreiosStrategy
from src.strategies.retirada import RetiradaStrategy


def test_correios_strategy():
    strategy = CorreiosStrategy()
    assert strategy.calculate_shipping(10) == 10 * 2  # exemplo: 2 reais por kg


def test_retirada_strategy():
    strategy = RetiradaStrategy()
    assert strategy.calculate_shipping(10) == 0  # retirada na loja = grátis
