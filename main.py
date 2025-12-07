class Phone:
    def __init__(self, brand: str, model: str, price: float, color: str, storage_gb: int, is_in_stock: bool):
        self.brand = brand
        self.model = model
        self.price = price
        self.color = color
        self.storage_gb = storage_gb
        self.is_in_stock = is_in_stock

    def get_full_name(self) -> str:
        return f"{self.brand} {self.model}"

    def apply_discount(self, discount_percent: float) -> None:
        if 0 <= discount_percent <= 100:
            discount = self.price * (discount_percent / 100)
            self.price -= discount
        else:
            print("Некорректный процент скидки!")

    def check_availability(self) -> str:
        return "В наличии" if self.is_in_stock else "Нет в наличии"

    def __str__(self) -> str:
        return f"{self.get_full_name()} - {self.color}, {self.storage_gb}GB, Цена: {self.price} руб., {self.check_availability()}"



phone1 = Phone("Apple", "iPhone 14", 89990, "Синий", 128, True)
phone2 = Phone("Samsung", "Galaxy S23", 79990, "Черный", 256, False)
phone3 = Phone("Xiaomi", "Redmi Note 12", 29990, "Белый", 128, True)


print(phone1)
phone1.apply_discount(10)
print("После скидки:", phone1)
print("-------------")
print(phone2)
print("Статус:", phone2.check_availability())
print("-------------")
print(phone3)
print("Полное имя телефона:", phone3.get_full_name())
