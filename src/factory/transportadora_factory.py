from src.strategies.correios import CorreiosStrategy
from src.strategies.retirada import RetiradaStrategy

class TransportadoraFactory:
    _instance = None  # Singleton

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @staticmethod
    def get_transportadora(tipo):
        tipo = tipo.lower()
        if tipo == "correios":
            return CorreiosStrategy()
        elif tipo == "retirada":
            return RetiradaStrategy()
        else:
            raise ValueError("Transportadora inválida")
