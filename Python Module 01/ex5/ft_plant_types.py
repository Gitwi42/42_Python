
class Plant:
    def __init__(self, name: str, height: float,
                 age: int, growth_value: float = 1) -> None:
        self.name = name
        if height >= 0:
            self._height = height
        else:
            self._height = 0
            print("Invalid value... height set by default to 0")

        if age >= 0:
            self._days_old = age
        else:
            self._days_old = 0
            print("Invalid value... age set by default to 0")

        if growth_value >= 0:
            self._growth_value = growth_value
        else:
            self._growth_value = 1
            print("Invalid value... growth set by default to 1")

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._days_old} days old")

    def age(self) -> None:
        self._days_old += 1

    def grow(self) -> None:
        self._height = round(self._height + self._growth_value, 1)

    def time(self) -> None:
        initial_height = self._height
        print("=== Garden Plant Growth ===")
        self.show()
        for day in range(1, 8):
            print(f"=== Day {day} ===")
            self.grow()
            self.age()
            self.show()
        total: float = round(self._height - initial_height, 1)
        print(f"Growth this week: {total}cm\n")

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = height
            print(f"Height updated: {height:.1f}cm")
        else:
            print(f"{self.name}: height can't be negative\n"
                  "Height update rejected")

    def get_height(self) -> float:
        return self._height

    def set_age(self, age: int) -> None:
        if age >= 0:
            self._days_old = age
        else:
            print(f"{self.name}: age can't be negative\n"
                  "Age update rejected")

    def get_age(self) -> int:
        return self._days_old

    def get_current_state(self) -> None:
        print(f"\nCurrent state: {self.name}: {self._height:.1f}cm,"
              f" {self._days_old} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 age: int, color: str, bloom: bool = False,
                 growth_value: float = 1) -> None:
        super().__init__(name, height, age, growth_value)
        self._bloom = bloom
        self._color = color

    def set_bloom(self) -> None:
        self._bloom = True

    def bloom_statut(self) -> None:
        if not self._bloom:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully")

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        self.bloom_statut()


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float,
                 growth_value: float = 1) -> None:
        super().__init__(name, height, age, growth_value)
        self._produce_shade = False
        if trunk_diameter >= 0:
            self._trunk_diameter = trunk_diameter
        else:
            self._trunk_diameter = 1
            print("Invalid value... trunk diameter set by default to 1")

    def show_shade(self) -> None:
        if self._produce_shade:
            print("This tree produces shade!")
        else:
            print("This tree doesn't produce shade yet.")

    def set_shade(self) -> None:
        self._produce_shade = True
        print(f"Tree {self.name} now produces a shade of"
              f" {self._height:.1f}cm long and {self._trunk_diameter:.1f}"
              "cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}")


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 age: int, harvest_season: str, nutritional_value: float = 0,
                 growth_value: float = 1) -> None:
        super().__init__(name, height, age, growth_value)
        if nutritional_value >= 0:
            self._nutritional_value = nutritional_value
        else:
            self._nutritional_value = 0
            print("Invalid value... nutritional value set by default to 0")
        self.harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")

    def increase_nutrition(self) -> None:
        self._nutritional_value += 1

    def set_ageing(self, ageing: int) -> None:
        for _ in range(ageing):
            self.age()
            self.grow()
            self.increase_nutrition()


if __name__ == "__main__":

    print("=== Garden Plant Types ===")
    print("=== Flower")
    f1 = Flower("Rose", 15, 10, "red")
    f1.show()
    print("[asking the rose to bloom]")
    f1.set_bloom()
    f1.show()
    print("")
    print("=== Tree")
    t1 = Tree("Oak", 200, 365, 5)

    t1.show()
    print("[asking the oak to produce shade]")
    t1.set_shade()
    print("")
    print("=== Vegetable")
    v1 = Vegetable("Tomato", 5, 10, "april", growth_value=2.1)
    v1.show()
    print("[make tomato grow and age for 20 days]")
    v1.set_ageing(20)
    v1.show()
