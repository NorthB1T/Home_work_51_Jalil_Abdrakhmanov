import random

class CatDB:
    def __init__(self, name):
        self.name = name
        self.age = 1
        self.satiety = 40
        self.happiness = 40
        self.sleeping = False
        self.avatar = "img/2.jpg"

    def update_avatar(self):
        if self.happiness > 50:
            self.avatar = "img/1.jpg"
        elif self.happiness < 20:
            self.avatar = "img/3.jpg"
        else:
            self.avatar = "img/2.jpg"

    def feed(self):
        if self.sleeping:
            return
        self.satiety += 15
        self.happiness -= 5
        if self.satiety > 100:
            self.satiety = 70
            self.happiness -= 30
        self._normalize()
        self.update_avatar()

    def play(self):
        if self.sleeping:
            return
        if random.randint(1, 3) == 1:
            self.happiness = 0
        else:
            self.happiness += 15
        self.satiety -= 10
        self._normalize()
        self.update_avatar()

    def give_fish(self):
        if self.sleeping:
            return
        if random.randint(1, 3) == 1:
            self.happiness = 0
        elif random.randint(1, 3) == 3:
            self.happiness += 25
            self.satiety += 5
        else:
            self.happiness += 50
            self.satiety += 10
        self._normalize()
        self.update_avatar()

    def sleep(self):
        self.sleeping = not self.sleeping
        if self.sleeping:
            self.happiness -= 5
        self._normalize()
        self.update_avatar()

    def _normalize(self):
        self.happiness = max(0, min(100, self.happiness))
        self.satiety = max(0, min(100, self.satiety))