import random

class Pet:

    def __init__(self, name):
        self.name = name
        self.satiety = 50
        self.health = 80
        self.alive = True

    def to_hunting(self):
        print("Time to hunting")
        self.health -= 12
        self.satiety += 5

    def to_sleep(self):
        print("I will sleep")
        self.health += 3

    def to_chill(self):
        print("Rest time")
        self.health +=5

    def is_alive(self):
        if self.satiety < -50:
            print("hungry")
            self.alive = False
        elif self.health <= -80:
            print("sick")
            self.alive = False

    def end_of_day(self):
        print(f"Satiety = {self.satiety}")
        print(f"Health = {round(self.health, 2)}")

    def live(self, day):
         day = "Day" + str(day) + "of" + self.name + "life"
         print(f"{day:=^50}")
         live_cube = random.randint(1, 3)
         if live_cube == 1:
             self.to_hunting()
         elif live_cube == 2:
             self.to_sleep()
         elif live_cube == 3:
             self.to_chill()
         self.end_of_day()
         self.is_alive ()
nick = Pet(name="Nick")