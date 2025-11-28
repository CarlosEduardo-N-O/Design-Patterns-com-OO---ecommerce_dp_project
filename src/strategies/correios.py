from src.strategies.shipping_strategy import ShippingStrategy

class CorreiosStrategy(ShippingStrategy):
    def calculate(self, cart):
        peso = len(cart.products)
        return self.calculate_shipping(peso)

    def calculate_shipping(self, weight):
        return weight * 2  # R$2 por item (ou kg)
