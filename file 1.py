class Smartphone:
    def __init__(self, brand, model):
         
        self.brand = brand
        self.model = model

    def call(self):
        print(f"{self.brand} {self.model} is making a call...")

    def info(self):
        print(f"This is a {self.brand} smartphone, model {self.model}.")


class Smartwatch(Smartphone):
    def __init__(self, brand, model, strap_color):
        super().__init__(brand, model)
        self.strap_color = strap_color

    def info(self):
        print(f"This is a {self.brand} smartwatch with {self.strap_color} strap.")

if __name__ == "__main__":
     
    phone = Smartphone("Samsung", "Galaxy A12")
    phone.info()
    phone.call()

    watch = Smartwatch("Apple", "Series 7", "black")
    watch.info()
