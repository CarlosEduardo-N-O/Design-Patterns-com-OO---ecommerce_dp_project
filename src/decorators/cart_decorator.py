class CartDecorator:
    def __init__(self, wrapped):
        self.wrapped = wrapped

    def total(self):
        return self.wrapped.total()
