# FIRST TASK =================================================================
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
        
#     def info(self):
#         return f'{self.title} - {self.author} ({self.pages})'

#     def is_long(self):
#         if self.pages > 300:
#             return True
#         else:
#             return False

# book1 = Book("Python", "Ann", 300)
# book2 = Book("How to Mace", "Wemmbu", 31000)

# print(book1.info(), book1.is_long())
# print(book2.info(), book2.is_long())



# SECOND TASK =================================================================
# class Counter:
#     def __init__(self, start=0):
#         self.value = start

#     def increase(self, step=1):
#         self.value += step
#         return self.value

#     def reset(self):
#         self.value = 0

# k1 = Counter(10)
# k2 = Counter()

# print(k1.increase(3), k1.increase())
# print(k2.increase())
# k2.reset()
# print(k2.value)


# THIRD TASK =================================================================
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
        
#     def info(self):
#         return f'{self.title} - {self.author} ({self.pages})'

#     def is_long(self):
#         if self.pages > 300:
#             return True
#         else:
#             return False

# def long_titles(books):
#     result = []
#     for book in books:
#         if book.is_long():
#             result.append(book.title)
#     return result

# books = [
#     Book("A", "X", 300),
#     Book("B", "Y", 400)
# ]

# print(long_titles(books))
# print(long_titles([]))


# FOURTH TASK =================================================================
# class Pet:
#     def __init__(self, name, energy=50):
#         self.name = name
#         self._energy = max(0,(min(100,energy)))

#     @property
#     def energy(self):
#         return self._energy

#     def rest(self):
#         self._energy = min(100, self._energy+20)
#         return self._energy

#     def play(self):
#         self._energy = max(0, self._energy - 15)
#         return self._energy

# pet1 = Pet("Milo", 95)
# pet2 = Pet("Milo", 5)

# print(pet1.rest())
# print(pet2.play())
# print(pet1.energy)


# FIFTH TASK =================================================================
# class Wallet:
#     def __init__(self, balance=0):
#         self._balance = max(0, balance)

#     @property
#     def balance(self):
#         return self._balance

#     def deposit(self, amount):
#         if amount <= 0:
#             return False

#         self._balance += amount
#         return True

#     def withdraw(self,amount):
#         if amount <= 0 or amount > self._balance:
#             return False

#         self._balance -= amount
#         return True

# w = Wallet(100)

# print(w.withdraw(120))
# print(w.balance)
# print('----------')
# print(w.withdraw(30))
# print(w.balance)
# print('----------')
# print(w.deposit(50))
# print(w.balance)


# SIXTH TASK =================================================================
# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def info(self):
#         return f'{self.name}, {self.age}'

#     def make_sound(self):
#         return '...'

# class Dog(Animal):
#     def make_sound(self):
#         return 'Woof'

# class Cat(Animal):
#     def make_sound(self):
#         return 'Meow'

# class Bird(Animal):
#     def __init__(self, name, age, can_fly):
#         super().__init__(name, age)
#         self.can_fly = can_fly

#     def make_sound(self):
#         return 'Chirp'

#     def fly(self):
#         if self.can_fly:
#             return 'flying'
#         else:
#             return 'cannot fly'

# dog = Dog("cooldog", 3)
# cat = Cat("coolcat", 2)
# bird1 = Bird("Kiwi", 2, False)
# bird2 = Bird("Rio", 1, True)

# print(dog.info())
# print(dog.make_sound())

# print(cat.make_sound())

# print(bird1.make_sound())
# print(bird1.fly())
# print(bird2.fly())


# SEVENTH TASK =================================================================
# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def info(self):
#         return f'{self.name}, {self.age}'

#     def make_sound(self):
#         return '...'

# class Dog(Animal):
#     def make_sound(self):
#         return 'Woof'

# class Cat(Animal):
#     def make_sound(self):
#         return 'Meow'

# class Bird(Animal):
#     def __init__(self, name, age, can_fly):
#         super().__init__(name, age)
#         self.can_fly = can_fly

#     def make_sound(self):
#         return 'Chirp'

#     def fly(self):
#         if self.can_fly:
#             return 'flying'
#         else:
#             return 'cannot fly'

# def sound_report(animals):
#     result = []

#     for animal in animals:
#         result.append(f"{animal.name}: {animal.make_sound()}")

#     return result


# animals = [
#     Dog("Rex", 3),
#     Cat("Mia", 2),
#     Bird("Kiwi", 1, True)
# ]

# print(sound_report(animals))


# EIGHTH TASK =================================================================
# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def info(self):
#         return f'{self.name}, {self.age}'

#     def make_sound(self):
#         return '...'

# class Dog(Animal):
#     def make_sound(self):
#         return 'Woof'

# class Cat(Animal):
#     def make_sound(self):
#         return 'Meow'

# class Bird(Animal):
#     def __init__(self, name, age, can_fly):
#         super().__init__(name, age)
#         self.can_fly = can_fly

#     def make_sound(self):
#         return 'Chirp'

#     def fly(self):
#         if self.can_fly:
#             return 'flying'
#         else:
#             return 'cannot fly'

# # NEW
# class Shelter:
#     def __init__(self):
#         self._animals = []

#     def add(self, animal):
#         self._animals.append(animal)

#     def names(self):
#         result = []

#         for animal in self._animals:
#             result.append(animal.name)

#         return result

#     def sounds(self):
#         return sound_report(self._animals)

#     def remove(self, name):
#         for animal in self._animals:
#             if animal.name == name:
#                 self._animals.remove(animal)
#                 return f'Removed {name}'
#         return f'{name} was not removed'

# def sound_report(animals):
#     result = []

#     for animal in animals:
#         result.append(f"{animal.name}: {animal.make_sound()}")

#     return result

# shelter = Shelter()

# shelter.add(Dog("Rex", 3))
# shelter.add(Cat("Mia", 2))
# shelter.add(Bird("Kiwi", 1, True))

# print(shelter.names())
# print(shelter.sounds())

# print(shelter.remove("Rex"))
# print(shelter.names())
# print(shelter.remove("Tom"))


# NINTH TASK =================================================================
# from abc import ABC, abstractmethod
# import math

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return math.pi * self.radius ** 2

# def total_area(shapes):
#     total = 0

#     for shape in shapes:
#         total += shape.area()

#     return total

# rectangle = Rectangle(3, 4)
# circle = Circle(1)

# print(rectangle.area())
# print(circle.area())

# print(total_area([rectangle, circle]))
# print(total_area([]))


# LAST TASK =================================================================
# class Ticket:
#     total = 0

#     def __init__(self, name):
#         self.name = name
#         Ticket.total += 1

#     @classmethod
#     def from_text(cls, text):
#         return cls(text.strip())

#     @staticmethod
#     def valid_name(text):
#         return text.strip() != ""

# ticket1 = Ticket.from_text(" Mia ")
# ticket2 = Ticket("John")

# print(ticket1.name)
# print(ticket2.name)
# print(Ticket.total)

# print(Ticket.valid_name(" Mia "))
# print(Ticket.valid_name("   "))