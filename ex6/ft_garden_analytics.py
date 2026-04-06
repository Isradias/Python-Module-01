class Plant:
    def __init__(self, name: str, _height: float, _age: int) -> None:
        if (_height < 0):
            print(f"{name}: Error, height can't be negative")
            return
        if (_age < 0):
            print(f"{name}: Error, age can't be negative")
            return
        self.name = name.capitalize()
        self._height = _height
        self._age = _age
        if 0 in (_height, _age):
            self.daily_growth_rate = 0.5
        else:
            self.daily_growth_rate = _height / _age
        self.status = self.Status()

    def show(self) -> None:
        self.status.increment_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self):
        self.status.increment_grow()
        self._height += self.daily_growth_rate

    def age(self):
        self.status.increment_age()
        self._age += 1

    def set_height(self, new_height) -> None:
        if (new_height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = new_height
        print(f"Height updated: {self._height}cm")

    def set_age(self, new_age) -> None:
        if (new_age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = new_age
        print(f"Age updated: {self._age} days")
        self.daily_growth_rate = self._height / self._age

    @staticmethod
    def older_than_year(days) -> bool:
        if (days <= 365):
            return False
        else:
            return True

    @classmethod
    def anonymous(cls):
        return cls("anonymous", 0, 0)

    class Status:
        def __init__(self) -> None:
            self._nb_grow = 0
            self._nb_age = 0
            self._nb_show = 0

        def display(self) -> None:
            print(
                f"Stats: {self._nb_grow} grow, "
                f"{self._nb_age} age, "
                f"{self._nb_show} show"
            )

        def increment_grow(self):
            self._nb_grow += 1

        def increment_age(self):
            self._nb_age += 1

        def increment_show(self):
            self._nb_show += 1


class Flower(Plant):
    def __init__(
        self,
        name: str,
        _height: float,
        _age: int,
        color: str
    ) -> None:
        super().__init__(name, _height, _age)
        self.color = color
        self.bloom_status = False

    def bloom(self) -> None:
        self.seeds = Seed(
            self.name,
            self._height,
            self._age,
            self.color,
            round(self._height / 2)
        )
        self.bloom_status = True

    def show(self) -> None:
        self.status.increment_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
        print(f" Color: {self.color}")
        if (self.bloom_status is False):
            print(f" {self.name} has not bloomed yet")
        else:
            print(f" {self.name} is blooming beautifully!")

    def show_seeds(self) -> None:
        self.status.increment_show()
        if (self.bloom_status is False):
            print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
            print(f" Color: {self.color}")
            print(f" {self.name} has not bloomed yet")
            print(" Seeds: 0")
        else:
            self.seeds.show()


class Seed(Flower):
    def __init__(
        self,
        name: str,
        _height: float,
        _age: int,
        color: str,
        nb_seeds: int
    ) -> None:
        super().__init__(name, _height, _age, color)
        self.nb = nb_seeds

    def show(self) -> None:
        self.status.increment_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
        print(f" Color: {self.color}")
        print(f" {self.name} is blooming beautifully!")
        print(f" Seeds: {self.nb}")


class Tree(Plant):
    def __init__(
        self,
        _name: str,
        _height: float,
        _age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(_name, _height, _age)
        self.trunk_diameter = trunk_diameter
        self.status: Tree.Status = Tree.Status()

    def show(self) -> None:
        self.status.increment_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self.status.increment_shade()
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self.trunk_diameter:.1f} wide."
        )

    class Status(Plant.Status):
        def __init__(self) -> None:
            super().__init__()
            self._nb_shade = 0

        def increment_shade(self):
            self._nb_shade += 1

        def display(self) -> None:
            print(
                f"Stats: {self._nb_grow} grow, "
                f"{self._nb_age} age, "
                f"{self._nb_show} show"
            )
            print(f" {self._nb_shade} shade")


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
        self._height += self.daily_growth_rate
        self._nutritional_value += 1

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutricional value: {self._nutritional_value}")


def display_statistics(plant) -> None:
    plant.status.display()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.older_than_year(400)}\n")

    print("=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    display_statistics(rose)
    rose.grow()
    rose.bloom()
    rose.show()
    display_statistics(rose)
    print("")

    print("=== Tree")
    oak = Tree("oak", 200, 365, 5)
    oak.show()
    display_statistics(oak)
    oak.produce_shade()
    display_statistics(oak)
    print("")

    print("=== Seed")
    sunflower = Flower("sunflower", 80, 45, "yellow")
    sunflower.show_seeds()
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show_seeds()
    display_statistics(sunflower)
    print("")

    print("=== Anonymous")
    unknow = Plant.anonymous()
    unknow.show()
    display_statistics(unknow)
