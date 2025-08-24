class Vehicle():
    def __init__(self,milege,cost):
        self.milege = milege
        self.cost = cost
    def show_vehicle_detl(self):
        print("i am vhicle")
        print("the milege is", self.milege)
        print("the cost is", self.cost)

class Car(Vehicle):
        def __init__(self, milege, cost,tyre,hp):
             super().__init__(milege, cost)
             self.tyre = tyre
             self.hp = hp
        def show_car_detl(self):
             print("i am selling car")
             print("car have tyres ", self.tyre)
             print("car HP is", self.hp)
c1 = Car(30,5000,4,350)
c1.show_vehicle_detl()
c1.show_car_detl()    