
# 7-m
class FoodOrder:
    def __init__(self, food, price, is_delivered=False):
        self.food = food
        self.price = price
        self.is_delivered = is_delivered

    def deliver(self):
        self.is_delivered = True
        print("Buyurtma yetkazildi")

    def status(self):
        if self.is_delivered:
            print("Buyurtma yetkazildi")
        else:
            print("Hali yetkazilmadi")


f = FoodOrder("Pizza", 50000)
f.status()
f.deliver()
f.status()


# 8-m
class UserLogin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, input_password):
        if input_password == self.password:
            print("Xush kelibsiz")
        else:
            print("Parol xato")


u = UserLogin("ali", "1234")
u.login("1111")
u.login("1234")
