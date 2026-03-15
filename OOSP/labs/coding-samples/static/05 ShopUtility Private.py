class ShopUtility:

    # Private Class Variable
    __VAT = 21

    @classmethod
    def add_vat(cls, sell_price):
        rrp = sell_price * (1 +(cls.__VAT /100))
        rrp = round(rrp,2)
        return rrp

    @classmethod
    def update_vat(cls, updated_vat):
        cls.__VAT = updated_vat
    
    @classmethod
    def calculate_profit(cls, cost_price, rrp):
        price_before_vat = (rrp/(100 + cls.__VAT))*100
        profit = price_before_vat - cost_price
        return profit

    @classmethod
    def get_vat(cls):
        return cls.__VAT

print(f"VAT added to sell price: {ShopUtility.add_vat(10)}")
print(f"Profit: {ShopUtility.calculate_profit(5,12.10)}")
# print(ShopUtility.VAT) # no longer possible
print(f"VAT rate: {ShopUtility.get_vat()}%")

ShopUtility.update_vat(22)
print(f"VAT added to sell price: {ShopUtility.add_vat(10)}")
print(f"VAT rate: {ShopUtility.get_vat()}%")