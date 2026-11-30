class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.data = {
            'n': n,
            'discount': (100 - discount) / 100,
            'products': {prod: price for prod, price in zip(products, prices)},
            'counter': 0,
        }

    def getBill(self, product: list[int], amount: list[int]) -> float:
        d = self.data
        d['counter'] += 1
        total = sum(d['products'][p] * a for p, a in zip(product, amount))
        return total if d['counter'] % d['n'] else total * d['discount']


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna