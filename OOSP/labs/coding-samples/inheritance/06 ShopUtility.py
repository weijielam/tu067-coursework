class ShopUtility:
    VAT = 21          # Class Variable

    @classmethod
    def add_vat(cls, sell_price):
        rrp = sell_price * (1 + (cls.VAT / 100))
        rrp = round(rrp, 2)
        return rrp

class PremiumShopUtility(ShopUtility):
    VAT = 25          # VAT is overridden for this subclass

print(ShopUtility.add_vat(100))
print(PremiumShopUtility.add_vat(100)) # Uses VAT = 25 from PremiumShopUtility