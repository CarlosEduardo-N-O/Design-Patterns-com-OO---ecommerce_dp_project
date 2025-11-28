from src.domain.product import Product
from src.domain.cart import Cart
from src.domain.order import Order
from src.infra.singleton import Logger, Config
from src.strategies.correios import CorreiosStrategy
from src.strategies.retirada import RetiradaStrategy
from src.strategies.transportadora import TransportadoraStrategy
from src.factory.transportadora_factory import TransportadoraFactory
from src.decorators.cart_decorator import BaseCartAdapter
from src.decorators.coupon_percent import PercentCoupon
from src.decorators.coupon_fixed import FixedCoupon

def show_menu():
    print("=== Carrinho E-commerce ===")
    print("1. Adicionar produto (R$100)")
    print("2. Cupom 10%")
    print("3. Cupom R$15")
    print("4. Frete Correios")
    print("5. Frete FastShip (Factory)")
    print("6. Retirada")
    print("7. Fechar pedido")
    print("0. Sair")
    print("\nDesenvolvido por: Carlos Eduardo Nogueira de Oliveira")

def main():
    cart = Cart()
    decorated = BaseCartAdapter(cart)
    shipping = CorreiosStrategy()
    
    while True:
        show_menu()
        op = input("Escolha: ")

        if op == "1":
            p = Product("SKU1", "Produto Exemplo", 100)
            cart.add(p)
            print("Adicionado.")
        elif op == "2":
            decorated = PercentCoupon(decorated, 10)
            print("Cupom 10% aplicado.")
        elif op == "3":
            decorated = FixedCoupon(decorated, 15)
            print("Cupom R$15 aplicado.")
        elif op == "4":
            shipping = CorreiosStrategy()
        elif op == "5":
            svc = TransportadoraFactory.create("fastship")
            shipping = TransportadoraStrategy(svc)
        elif op == "6":
            shipping = RetiradaStrategy()
        elif op == "7":
            shipping_cost = shipping.calculate(cart)
            discount = cart.total() - decorated.total()
            order = Order(cart, shipping_cost, discount)
            print(order.summary())
        elif op == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
