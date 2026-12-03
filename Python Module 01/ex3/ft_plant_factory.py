
class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_value: float = 1):
        self.name = name.capitalize()
        self.height = height
        self.days_old = age
        self.growth_value = growth_value

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days_old} days old")

    def age(self) -> None:
        self.days_old += 1

    def grow(self) -> None:
        self.height = round(self.height + self.growth_value, 1)

    def time(self) -> None:
        total: float = 0
        initial_height = self.height
        print("=== Garden Plant Growth ===")
        self.show()
        for day in range(1, 8):
            print(f"=== Day {day} ===")
            self.grow()
            self.age()
            self.show()
        total = round(self.height - initial_height, 1)
        print(f"Growth this week: {total}cm\n")


if __name__ == "__main__":

    p1 = Plant("rose", 85, 120)
    p2 = Plant("cactus", 23, 45)
    p3 = Plant("sunflower", 68, 73)
    p4 = Plant("canabis", 127, 62)
    p5 = Plant("poppy", 47, 32)

    plants = [p1, p2, p3, p4, p5]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()
