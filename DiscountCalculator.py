# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

from abc import ABC, abstractmethod

# ---------------------------------------------------------------------------
# Product: Represents an item for sale with a name and a price.
# When printed, it formats the price to two decimal places (e.g., "Mouse - $50.00").
# ---------------------------------------------------------------------------
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name} - ${self.price:.2f}'

# ---------------------------------------------------------------------------
# DiscountStrategy: A blueprint (abstract base class) for all discount rules.
# Any new discount type must implement two methods:
#   - is_applicable: checks if the discount can be used for this product/user.
#   - apply_discount: calculates and returns the new discounted price.
# ---------------------------------------------------------------------------
class DiscountStrategy(ABC):
    @abstractmethod
    def is_applicable(self, product, user_tier):
        pass

    @abstractmethod
    def apply_discount(self, product):
        pass

# ---------------------------------------------------------------------------
# PercentageDiscount: Takes a percentage off the product's price.
# Rule: Only applies if the discount is 70% or less.
# ---------------------------------------------------------------------------
class PercentageDiscount(DiscountStrategy):
    def __init__(self, percent):
        self.percent = percent

    def is_applicable(self, product, user_tier):
        return self.percent <= 70

    def apply_discount(self, product):
        return product.price * (1 - self.percent / 100)

# ---------------------------------------------------------------------------
# FixedAmountDiscount: Subtracts a flat dollar amount from the product's price.
# Rule: Only applies if the discount amount is less than 90% of the product's price
# (so the item doesn't become nearly free or negative).
# ---------------------------------------------------------------------------
class FixedAmountDiscount(DiscountStrategy):
    def __init__(self, amount):
        self.amount = amount

    def is_applicable(self, product, user_tier):
        return product.price * 0.9 > self.amount

    def apply_discount(self, product):
        return product.price - self.amount

# ---------------------------------------------------------------------------
# PremiumUserDiscount: Gives a flat 20% discount (pays 80% of the price).
# Rule: Only applies if the user's tier is "premium" (case-insensitive).
# ---------------------------------------------------------------------------
class PremiumUserDiscount(DiscountStrategy):
    def is_applicable(self, product, user_tier):
        return user_tier.lower() == 'premium'

    def apply_discount(self, product):
        return product.price * 0.8

# ---------------------------------------------------------------------------
# DiscountEngine: Evaluates a list of discount strategies and finds the best deal.
# It starts with the original price, checks each strategy to see if it applies,
# calculates the discounted price, and returns the lowest price found.
# ---------------------------------------------------------------------------
class DiscountEngine:
    def __init__(self, strategies):
        self.strategies = strategies

    def calculate_best_price(self, product, user_tier):
        prices = [product.price]

        for strategy in self.strategies:
            if strategy.is_applicable(product, user_tier):
                discounted = strategy.apply_discount(product)
                prices.append(discounted)
        return min(prices)

# ---------------------------------------------------------------------------
# Main execution: Creates a sample product, sets up three discount strategies,
# runs them through the DiscountEngine, and prints the lowest price for the user.
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    product = Product('Wireless Mouse', 50.0)
    user_tier = 'Premium'

    strategies = [
        PercentageDiscount(10),
        FixedAmountDiscount(5),
        PremiumUserDiscount()
    ]

    engine = DiscountEngine(strategies)
    best_price = engine.calculate_best_price(product, user_tier)
print(f"Best price for {product.name} for {user_tier} user: ${best_price:.2f}")   