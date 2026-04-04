class Plant:
    def __init__(self, _name: str, _height: float, _age: int) -> None:
        if (_height < 0):
            print(f"{_name}: Error, height can't be negative")
            return
        if (_age < 0):
            print(f"{_name}: Error, age can't be negative")
            return
        self._name = _name.capitalize()
        self._height = _height
        self._age = _age
        if 0 in (_height, _age):
            self._daily_growth_rate = 0.5
        else:
            self._daily_growth_rate = _height / _age
        self._last_h = self._daily_growth_rate * (_age - 7)
        self._day = 1
        print(f"Created: {_name}: {self._height:.1f}cm, {self._age} days old")

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        if (self._day % 7 == 0):
            print(f"Growth this week: {self._height - self._last_h:.1f}cm")
            self._last_h = self._height

    def grow(self):
        self._height += self.daily_growth_rate

    def age(self):
        self.day += 1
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
    def __init__(
        self,
        _name: str,
        _height: float,
        _age: int,
        color: str
    ) -> None:
        super().__init__(_name, _height, _age)
        self.color = color
        self._bloom_status = False

    def bloom(self) -> None:
        self._bloom_status = True

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        if (self._day % 7 == 0):
            print(f"Growth this week: {self._height - self._last_h:.1f}cm")
            self._last_h = self._height
        print(f" Color: {self.color}")
        if (self._bloom_status is False):
            print(f" {self._name} has not bloomed yet")
        else:
            print(f" {self._name} is blooming beautifully!")


class Tree(Plant):
    def __init__(
        self,
        _name: str,
        _height: float,
        _age: int,
        _trunk_diameter: int
    ) -> None:
        super().__init__(_name, _height, _age)
        self._trunk_diameter = _trunk_diameter

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        print(f" Trunk diameter: {self._trunk_diameter}cm")
        if (self._day % 7 == 0):
            print(f"Growth this week: {self._height - self._last_h:.1f}cm")
            self._last_h = self._height

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self._trunk_diameter:.1f} wide."
        )


class Vegetable(Plant):
    def __init__(
        self,
        _name: str,
        _height: float,
        _age: int,
        _harvest_season: str
    ) -> None:
        super().__init__(_name, _height, _age)
        self._harvest_season = _harvest_season
        self._nutritional_value = 0

    def grow(self) -> None:
        self._height += self._daily_growth_rate
        self._day += 1
        self._age += 1
        self._nutritional_value += 1

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutricional value: {self._nutritional_value}")
        if (self._day % 7 == 0):
            print(f"Growth this week: {self._height - self._last_h:.1f}cm")
            self._last_h = self._height


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    print("[Asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print("\n=== Tree")
    oak = Tree("oak", 200, 365, 5)
    oak.show()
    print("[Asking the oak to produce shade]")
    oak.produce_shade()
    print("\n=== Vegetable")
    tomato = Vegetable("tomato", 5, 10, "April")
    tomato.show()
    print("[Make tomato grow and age for 20 days]")
    for day in range(20):
        tomato.grow()
    tomato.show()
