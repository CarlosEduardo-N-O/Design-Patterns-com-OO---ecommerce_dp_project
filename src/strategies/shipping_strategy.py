from abc import ABC, abstractmethod

class ShippingStrategy(ABC):

    @abstractmethod
    def calculate(self, cart):
        pass

    @abstractmethod
    def calculate_shipping(self, weight):
        pass
