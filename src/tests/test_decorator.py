from src.decorators.coupon_percent import CouponPercent
from src.decorators.coupon_fixed import CouponFixed
from src.domain.cart import Cart
from src.domain.product import Product


def test_coupon_percent():
    cart = Cart()
    product = Product("Notebook", 5000)
    cart.add_product(product)

    coupon = CouponPercent(10)  # 10%
    total = coupon.apply_discount(cart.total())

    assert total == 4500  # 5000 - 10%


def test_coupon_fixed():
    cart = Cart()
    product = Product("Mouse", 100)
    cart.add_product(product)

    coupon = CouponFixed(20)
    total = coupon.apply_discount(cart.total())

    assert total == 80  # 100 - 20
