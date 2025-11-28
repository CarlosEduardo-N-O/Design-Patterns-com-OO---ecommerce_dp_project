from src.strategies.shipping_strategy import ShippingStrategy

class RetiradaStrategy(ShippingStrategy):
    def calculate(self, cart):
        return self.calculate_shipping(0)

    def calculate_shipping(self, weight):
        return 0  # retirada = grátis
