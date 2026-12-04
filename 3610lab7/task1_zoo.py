from abc import ABC, abstractmethod


# PRODUCT: Every animal must know how to say something.
class Animal(ABC):
    @abstractmethod
    def say(self):
        pass


# CONCRETE PRODUCTS
class Lion(Animal):
    def say(self):
        return "Roaring!"


class Elephant(Animal):
    def say(self):
        return "Trumpet!"


class Penguin(Animal):
    def say(self):
        return "Squawk!"


class WhiteBear(Animal):
    def say(self):
        return "Growl!"


class GrizzlyBear(Animal):
    def say(self):
        return "Roar!"


class Moose(Animal):
    def say(self):
        return "Bellow!"


# CREATOR: The tour procedure is shared by every zoo.
class Zoo(ABC):
    @abstractmethod
    def create_animals(self):
        """Factory method implemented by each zoo."""
        pass

    def tour(self):
        lines = [self.itinerary]

        # The concrete zoo decides which animals are created.
        animals = self.create_animals()

        for animal in animals:
            name = type(animal).__name__
            lines.append(f"{name}: {animal.say()}")

        return lines


# CONCRETE CREATOR 1
class TorontoZoo(Zoo):
    itinerary = (
        "Welcome to the Toronto Zoo!\n"
        "1) African Savanna\n"
        "2) Tundra Trek"
    )

    def create_animals(self):
        return [Lion(), Elephant(), Penguin(), WhiteBear()]


# CONCRETE CREATOR 2
class CalgaryZoo(Zoo):
    itinerary = (
        "Welcome to the Calgary Zoo!\n"
        "1) Penguin Plunge\n"
        "2) Wild Canada"
    )

    def create_animals(self):
        return [GrizzlyBear(), Moose(), Penguin()]


# CLIENT: Test both zoos using the same tour method.
if __name__ == "__main__":
    for zoo in [TorontoZoo(), CalgaryZoo()]:
        for line in zoo.tour():
            print(line)
        print()