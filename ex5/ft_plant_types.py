class Plant:
    def __init__(self, _name: str, _height: int, _age: int) -> None:
        if (_height < 0):
            print(f"{_name}: Error, height can't be negative")
            return
        if (_age < 0):
            print(f"{_name}: Error, age can't be negative")
            return
        self._name = _name.capitalize()
        self._height = _height
        self._age = _age
        self._daily_growth_rate = _height / _age
        self._last_h = self._daily_growth_rate * (_age - 7)
        self._day = 1
        print(f"Created: {_name}: {self._height:.1f}cm, {self._age} days old")

    def show(self) -> None:
        print(f"== Day {self._day} ==")
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        if (self._day % 7 == 0):
            print(f"Growth this week: {self._height - self._last_h:.1f}cm")
            self._last_h = self._height

    def grow(self) -> None:
        self._height += self._daily_growth_rate
        self._day += 1
        self._age += 1

    def set_height(self, new_height) -> None:
        if (new_height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = new_height
        print(f"Height updated: {self._height}cm")
        self.daily_growth_rate = self._height / self._age

    def set_age(self, new_age) -> None:
        if (new_age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = new_age
        print(f"Age updated: {self._age} days")
        self._daily_growth_rate = self._height / self._age

class Flower(Plant):
    def __init__(self, _name: str, _height: int, _age: int, _color: str) -> None:
        super().__init__(name, height, agr)
        self._color = _color
        self.bloom = FALSE

    def bloom(self) -> None:
        self.bloom = TRUE
        print(f"[Asking the {self.name}] to bloom")

    def show(self) -> None:
        print(f"== Day {self._day} ==")
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        if (self._day % 7 == 0):
            print(f"Growth this week: {self._height - self._last_h:.1f}cm")
            self._last_h = self._height
        print(f" Color: {self._color}")
        if (self.bloom == TRUE)
        print(f" Color: {self._color}")

if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rosa = Flower("rosa", 12, 25, "vermelha")
