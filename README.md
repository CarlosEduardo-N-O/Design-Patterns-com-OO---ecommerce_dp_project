🎯 Título do trabalho

Sistema de E-commerce Aplicando Padrões de Projeto (Strategy, Decorator, Singleton e Factory) + Testes Unitários

📌 Descrição do projeto

Explique que o sistema simula:

Carrinho de compras

Cálculo de frete usando Strategy

Cupons usando Decorator

Criação de transportadoras com Factory

Garantia de instância única com Singleton

Testes unitários com Pytest comprovando o funcionamento

🧱 Arquitetura e Padrões de Projeto

Crie seções assim:

✔️ Strategy – Cálculo de frete

CorreiosStrategy

RetiradaStrategy

Interface ShippingStrategy

✔️ Decorator – Cupons de desconto

PercentCoupon

FixedCoupon

Estrutura CartDecorator

✔️ Factory + Singleton – TransportadoraFactory

Retorna implementações de Strategy

Factory é Singleton

🧪 Testes implementados

Liste os arquivos:

test_strategy.py

test_decorator.py

test_factory_singleton.py

test_integration_checkout.py

Explique brevemente o que cada um valida.

▶️ Como executar o projeto

No README, escreva:

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt

pytest -v