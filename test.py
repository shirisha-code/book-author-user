class Car:
    def __init__(self, colour, brand, model):
        self.colour = colour
        self.brand = brand
        self.model = model
    
    def __str__(self):
        return f"{self.colour}, {self.brand}, {self.model}"
    

car = {'colour': 'black', 'model': 'nexon','brand': 'tata'}
car2 = {'brand': 'audi'}

car = {**car, **car2}
print(car)

# carObj = Car('black', 'audi', 'q5')
# print(carObj)

# carObj2 = Car(**car)
# print(carObj2)

# carOb = Car(colour='black', brand='tata', model='nexon')

# car1 = {'colour': 'green','colour': 'red','colour': 'blue'}
# print(car1)