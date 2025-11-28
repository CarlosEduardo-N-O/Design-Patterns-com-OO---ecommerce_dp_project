class CouponFixed:
    def __init__(self, value):
        self.value = value

    def apply_discount(self, total):
        return max(0, total - self.value)
