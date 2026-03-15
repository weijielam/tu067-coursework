class ShopUtility:

    # Class Variable
    VAT = 21

    @classmethod
    def add_vat(cls, sell_price):
        rrp = sell_price * (1 +(cls.VAT /100))
        rrp = round(rrp,2)
        return rrp

    @classmethod
    def update_vat(cls, updated_vat):
        cls.VAT = updated_vat
    
    @classmethod
    def calculate_profit(cls, cost_price_in, rrp_price_in):
        profit = ((rrp_price_in / (100 + cls.VAT)) * 100) - cost_price_in
        profit = round(profit, 2)
        return profit

print(f"VAT added to sell price: {ShopUtility.add_vat(10)}")
print(f"Profit: {ShopUtility.calculate_profit(5,12.10)}")

print(f"VAT added to sell price: {ShopUtility.add_vat(82.64)}")
print(f"Profit: {ShopUtility.calculate_profit(50,99.99)}")