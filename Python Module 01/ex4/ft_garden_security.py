
class Plant:
    def __init__(self, name: str, height: float,
                 age: int, growth_value: float = 1) -> None:
        self.name = name.capitalize()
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
        total: float = 0
        initial_height = self._height
        print("=== Garden Plant Growth ===")
        self.show()
        for day in range(1, 8):
            print(f"=== Day {day} ===")
            self.grow()
            self.age()
            self.show()
        total = round(self._height - initial_height, 1)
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
            print(f"Age updated: {age} days")
        else:

            print(f"{self.name}: age can't be negative\n"
                  "Age update rejected")

    def get_age(self) -> int:
        return self._days_old

    def get_current_state(self) -> None:
        print(f"\nCurrent state: {self.name}: {self._height:.1f}cm,"
              f" {self._days_old} days old")


if __name__ == "__main__":

    print("=== Garden Security System ===")
    p1 = Plant("rose", 15, 10)
    print(f"Plant created: {p1.name}:"
          f" {p1._height:.1f}cm, {p1._days_old} days old")
    print("")
    p1.set_height(25)
    p1.set_age(30)
    print("")
    p1.set_height(-12)
    p1.set_age(-12)
    p1.get_current_state()
