class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.customer = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer += 1
        n = self.n
        result = 0
        
        for p, a in zip(product, amount):
            result += self.price_map[p] * a
        if self.customer % n == 0:
            return result*(1 - self.discount/100)
        return result


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

"""
    n = 3, discount = 50,
    pro = [1, 2, 3, 4, 5, 6, 7]
    pri = [100, 200, 300, 400, 300, 200, 100]

"""
