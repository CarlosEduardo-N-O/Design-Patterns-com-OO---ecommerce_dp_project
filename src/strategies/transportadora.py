from .shipping_strategy import ShippingStrategy

class TransportadoraStrategy(ShippingStrategy):
    def __init__(self, provider_service):
        self.provider_service = provider_service

    def calculate(self, cart, **kwargs):
        return self.provider_service.quote(cart)
