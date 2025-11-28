class Order:
    def __init__(self, cart, strategy, shipping_cost=0.0, discount=0.0):
        self.cart = cart
        self.strategy = strategy
        self.shipping_cost = shipping_cost
        self.discount = discount

    def grand_total(self):
        return max(0, self.cart.total() + self.shipping_cost - self.discount)

    def summary(self):
        return {
            'subtotal': self.cart.total(),
            'shipping': self.shipping_cost,
            'discount': self.discount,
            'total': self.grand_total()
        }

    def total(self):
        # usado pelo teste test_checkout_integration
        return self.cart.total() + self.strategy.calculate(self.cart)
