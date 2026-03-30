class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age
        self.daily_growth_rate = height / age
        self.last_height = height
        self.day = 1
    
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


if __name__ == "__main__":
    rose = Plant("rose", 25, 30)
    print("=== Garden Plant Growth ===")
    for i in range(7):
        rose.show()
        rose.grow()
