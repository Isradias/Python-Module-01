class Plant:
    def __init__(self, name, height, age):
        if (height < 0):
            print(f"{name.capitalize()}: Error, height can't be negative")
            return
        if (age < 0):
            print(f"{name.capitalize()}: Error, age can't be negative")
            return
        self.name = name
        self.height = height
        self.age = age
        self.daily_growth_rate = height / age
        self.last_height = self.daily_growth_rate * (age - 7)
        self.day = 1
        print(f"Created: {name.capitalize()}: {self.height:.1f}cm, {self.age} days old")
    
    def show(self):
        print(f"== Day {self.day} ==")
        print(f"{self.name.capitalize()}: {self.height:.1f}cm, {self.age} days old")
        if (self.day % 7 == 0):
            print(f"Growth this week: {self. height - self.last_height:.1f}cm")
            self.last_height = self.height


    def grow(self):
        self.height += self.daily_growth_rate
        self.day += 1
        self.age += 1

    def set_height(self, new_height):
        if (new_height < 0):
            print(f"{self.name.capitalize()}: Error, height can't be negative")
            print("Height update rejected")
            return
        self.height = new_height
        print(f"Height updated: {self.height}cm")
        self.daily_growth_rate = self.height / self.age

    def set_age(self, new_age):
        if (new_age < 0):
            print(f"{self.name.capitalize()}: Error, age can't be negative")
            print("Age update rejected")
            return
        self.age = new_age
        print(f"Age updated: {self.age} days")
        self.daily_growth_rate = self.height / self.age


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 15, 10)
    print("")
    rose.set_height(25)
    rose.set_age(30)
    print("")
    rose.set_height(-30)
    rose.set_age(-30)
    print("")
    rose.show()
