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

print(f"VAT added to sell price: {ShopUtility.add_vat(10)}")
print(f"VAT is {ShopUtility.VAT}%")

ShopUtility.update_vat(22)
print(f"VAT added to sell price: {ShopUtility.add_vat(10)}")
print(f"VAT is {ShopUtility.VAT}%")

