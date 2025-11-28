from src.domain.cart import Cart
from src.domain.product import Product
from src.domain.order import Order
from src.strategies.correios import CorreiosStrategy


def test_checkout_integration():
    cart = Cart()
    cart.add_product(Product("Celular", 2000))
    cart.add_product(Product("Cabo USB", 50))

    strategy = CorreiosStrategy()

    order = Order(cart, strategy)
    total = order.total()

    expected_products_total = 2050
    expected_shipping = strategy.calculate_shipping(2)  # Exemplo: peso = quantidade de itens = 2
    expected_total = expected_products_total + expected_shipping

    assert total == expected_total
