class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self._height = height
        self._age = age
        if 0 in (height, age):
            self.daily_growth_rate = 0.5
        else:
            self.daily_growth_rate = height / age
        self.last_height = height
        self.day = 1
        print(f"Created: {name}: {self._height:.1f}cm, {self._age} days old")

    def show(self):
        print(f"== Day {self.day} ==")
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
        if (self.day % 7 == 0):
            print(f"Growth this week: {self._height - self.last_height:.1f}cm")
            self.last_height = self._height

    def grow(self):
        self._height += self.daily_growth_rate

    def age(self):
        self.day += 1
        self._age += 1


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 25, 30)
    oak = Plant("oak", 200, 365)
    cactus = Plant("cactus", 5, 90)
    sunflower = Plant("sunflower", 80, 45)
    fern = Plant("fern", 15, 120)
