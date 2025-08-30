# Base class
class Superhero:
    def __init__(self, name, power, origin):
        self._name = name                # Encapsulated attribute
        self._power = power
        self._origin = origin

    def introduce(self):
        print(f"I am {self._name} from {self._origin}, and I wield the power of {self._power}!")

    def use_power(self):
        print(f"{self._name} uses {self._power}!")

# Subclass with polymorphism
class FlyingHero(Superhero):
    def use_power(self):
        print(f"{self._name} takes off into the sky with {self._power}!")

class SpeedHero(Superhero):
    def use_power(self):
        print(f"{self._name} blurs past with lightning speed using {self._power}!")

# Instantiate objects
hero1 = FlyingHero("Skyblade", "Flight", "Cloud City")
hero2 = SpeedHero("Dashbolt", "Super Speed", "Metroville")

hero1.introduce()
hero1.use_power()

hero2.introduce()
hero2.use_power()