from src.factory.transportadora_factory import TransportadoraFactory
from src.strategies.correios import CorreiosStrategy
from src.strategies.retirada import RetiradaStrategy


def test_transportadora_factory_correios():
    strategy = TransportadoraFactory.get_transportadora("correios")
    assert isinstance(strategy, CorreiosStrategy)


def test_transportadora_factory_retirada():
    strategy = TransportadoraFactory.get_transportadora("retirada")
    assert isinstance(strategy, RetiradaStrategy)


def test_singleton_instance():
    s1 = TransportadoraFactory()
    s2 = TransportadoraFactory()
    assert s1 is s2  # Singleton funcionando
