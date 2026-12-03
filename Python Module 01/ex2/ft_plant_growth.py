
class Plant:
    name: str
    height: float
    days_old: int
    growth_value: float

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

    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.days_old = 30
    rose.growth_value = 0.8

    sunflower = Plant()
    sunflower.name = "Sunflower"
    sunflower.height = 80
    sunflower.days_old = 45
    sunflower.growth_value = 0.3

    cactus = Plant()
    cactus.name = "Cactus"
    cactus.height = 15
    cactus.days_old = 120
    cactus.growth_value = 1.7

    rose.time()
    sunflower.time()
    cactus.time()
