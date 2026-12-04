from abc import ABC, abstractmethod


# Each product has a name that the client can display.
class Food(ABC):
    @abstractmethod
    def get_name(self):
        pass


# PRODUCT TYPES
class Burger(Food):
    pass


class Pizza(Food):
    pass


class Noodles(Food):
    pass


class Cutlet(Food):
    pass


# VEGETARIAN PRODUCT FAMILY
class VegBurger(Burger):
    def get_name(self):
        return "Veg Burger"


class VegPizza(Pizza):
    def get_name(self):
        return "Veg Pizza"


class VegNoodles(Noodles):
    def get_name(self):
        return "Veg Noodles"


# NON-VEGETARIAN PRODUCT FAMILY
class NonVegBurger(Burger):
    def get_name(self):
        return "Non-Veg Burger"


class NonVegPizza(Pizza):
    def get_name(self):
        return "Non-Veg Pizza"


class NonVegNoodles(Noodles):
    def get_name(self):
        return "Non-Veg Noodles"


class NonVegCutlet(Cutlet):
    def get_name(self):
        return "Non-Veg Cutlet"


# ABSTRACT FACTORY: Defines the creation methods both families support.
class FoodFactory(ABC):
    @abstractmethod
    def create_burger(self):
        pass

    @abstractmethod
    def create_pizza(self):
        pass

    @abstractmethod
    def create_noodles(self):
        pass

    def create_menu(self):
        return [
            self.create_burger(),
            self.create_pizza(),
            self.create_noodles()
        ]


# CONCRETE FACTORY 1
class VegetarianFactory(FoodFactory):
    def create_burger(self):
        return VegBurger()

    def create_pizza(self):
        return VegPizza()

    def create_noodles(self):
        return VegNoodles()


# CONCRETE FACTORY 2
class NonVegetarianFactory(FoodFactory):
    def create_burger(self):
        return NonVegBurger()

    def create_pizza(self):
        return NonVegPizza()

    def create_noodles(self):
        return NonVegNoodles()

    def create_cutlet(self):
        return NonVegCutlet()

    def create_menu(self):
        # The inherited method calls this factory's creation methods.
        menu = super().create_menu()
        menu.append(self.create_cutlet())
        return menu


# CLIENT: Display all products from both factories.
if __name__ == "__main__":
    factories = [
        ("Vegetarian Menu", VegetarianFactory()),
        ("Non-Vegetarian Menu", NonVegetarianFactory())
    ]

    for title, factory in factories:
        print(title)

        for food in factory.create_menu():
            print("-", food.get_name())

        print()