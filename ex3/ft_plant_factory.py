class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age
        self.daily_growth_rate = height / age
        self.last_height = height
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


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 25, 30)
    oak = Plant("oak", 200, 365)
    cactus = Plant("cactus", 5, 90)
    sunflower = Plant("sunflower", 80, 45)
    fern = Plant("fern", 15, 120)
