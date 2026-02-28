# #Список - иожет хранить в себе все типы данных
# qwe = ["Kabo", 600, 32, ['бабочка', "керамбит", "генезиз"]]
# #1-НИК НЕЙМ, УРОВЕНЬ, ГОЛДА, 4 ИНВЕНТАРЬ
# print(qwe)
# #dict=Json=Словарь одно и тоже
# gamer_model = {
#     #Ключ : значение
#     'nickname': 'kabo',
#     "level": 32,
#     "gold": 600,
#     'inventory': ['бабочка графит', "керамбит голд", "генезиз ред"]
# }
# print()
# from multiprocessing.process import name

#Вещи, враги, комнаты нашей игры
# items = {
#     'potion':{'name': 'Зелье Хила',"heal": 15, 'type':"тратится"},
#     'sword': {'name': 'тупой меч', 'damage': 5, 'type': 'меч'},
#     'shield': {'name': 'деревянный щит', 'block': 3, 'type':'shield'},
#     'korona': {"name": "Золотая корона", "block": None, 'type': 'korona'}
# }
#
# enemy ={
#     "rat": {"name": "Крыса", "hp": 20, 'damage': (2,5),'drop':'potion'},
#     "goblin": {"name": "Гоблин", "hp": 30, 'damage': (12,15),'drop':"sword"},
#     "sceleton": {"name": "Скелет", "hp": 50 , 'damage': (15,25),'drop':'shield'},
#     'boss': {'name': "Крысиный король", 'hp': 100, "damage":(20, 30), 'drop': 'Korona'}
# }
#
# rooms = {
#    'entrance': {
#        "title": "Вход в ход",
#        "desc": "Герой, ты стоишь у входа в Замок",
#        "path": {'e': 'Войти в замок', 'o': 'Обойти замок'},
#        "loot": ["potion"],
#        'enemy': None
#    },
#     'hall':{
#         'title':"Холл",
#         'desc': 'Герой, на локации Холл',
#         #задание 1 написать еще пути откуда мы можем пойти с Холла  ---  Х
#         'path': {'b': 'Назад ко Входу в замок', "q": 'Пойти в другую комнату',
#                  "s": "Подняться на второй этаж"},
#         "loot": [],
#         'enemy': 'rat'
#     },
#     'kitchen': {
#         'title': "Кухня",
#         'desc': "Ты попоал на кухню",
#         'path': {'b': 'Назад в Холл'},
#         'loot': ['potion', 'sword', 'shield'],
#         'enemy': 'goblin'
#     },
#     'boss_room':{
#         'title': 'Покои босса',
#         'desc': "Ты попал в комнату с боссом",
#         'path': {'b': 'Назад на первый этаж'},
#         'loot': ['potion', 'sword', 'shield'],
#         "enemy": 'boss'
#     }
# }
#
# #===Создаем героя===
# name = input("Введите свое имя: ")
#
# player = {
#     "name": name,
#     'hp': 100,
#     'max_hp': 100,
#     'level': 1,
#     'weapon': None,
#     'armor': None,
#     'inventory': ['potion'],
#     'location': "entrance",
# }







# class Cat:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def say_meow(self):
#         print(f"{self.name} говорит: Мяу")
#
#     def sleep(self):
#         print(f"{self.name} спит... ✈️")
#
#     def celebrate_birthday(self):
#         self.age += 1
#         print(f"{self.name} Ден рождение! Теперь ему {self.age} лет! 🎂")
#
#
# my_cat = Cat("Мурзик", 3)
#
# my_cat.say_meow()
#
# my_cat.sleep()
#
# my_cat.celebrate_birthday()



# class Animal:
#     def __init__(self, name, age):
#
#         self.name = name
#         self.age = age
#
#     def eat(self):
#             print(f"{self.name} ест 🍖")
#
#     def sleep(self):
#             print(f"{self.name} спит ✈️")
#
#
# class Cat(Animal):
#     def meow(self):
#         print(f"{self.name} говорит: Мяу!")
#
#
# class Dog(Animal):
#     def bark(self):
#         print(f"{self.name} говорит: Гав!")
#
# my_cat = Cat("Мурзик", 3)
# my_cat .eat()
# my_cat.meow()
#
# my_dog = Dog("Шарик", 5)
# my_dog.sleep()
# my_dog.bark()



# class Toy:
#     def __init__(self, name):
#         self.name = name
#
#
#     def play(self):
#                 print(f"играемся с {self.name}")
#
#     def discard(self):
#                 print(f"Это {self.name}")
#
# my_toy = Toy("Liza")
# my_toy.play()
# my_toy.discard()



# class Superhero:
#     def __init__(self, name):
#         self.name = name
#     def introduce(self):
#         print(f"Я{self.name}!")
#
# class Spiderman(Superhero):
#     def weave_web(self):
#             print(f"{self.name} плетёт паутину")
#
# class Betmen(Superhero):
#     def web_gadjet(self):
#             print(f"{self.name} использует гаджеты")
#
# my_superhero = Superhero("Человек паук")
# spid = Spiderman()
# spid.weave_web()
#
# my_superhero2 = Betmen("Бетмен")
# bet = Betmen()
# bet.web_gadjet()



# s = input("Input data:")
# try:
#     s.index("hello")
# except ValueError:
#     print("No data found")
# finally:
#     print(s)
# l = input("Input data:")
# print(l)

# with open("test.txt","w") as file:
#     file.write(name)
# name1 = input("Enter your name: ")
#
# with open("test.txt", "a") as file:
#     file.write(name1)
#
# with open("test.txt", "r") as file:
#     data = file.read()
# print(data)



# data = input("enter data")
# list = []
# for i, ch in enumerate(data):
#     print(i, ch)
# if ch.isdigit():
#         list.append(int(ch))
# if not list:
#             print("no digits")
# else:
#         print(list)
# total = sum(list)
# count = len(list)
# avg = total / count
# print(f"avg={avg}")
# print(f"total={total}")
# print(f"count={count}")
# if count < 3:
#     print("low")
# elif count > 6:
#     print("high")
# elif count > 6:
#     print("medium")



# оценки в школе
# mark = 4
# if mark == 5:
#     print("Отлично!")
# elif mark == 4:
#     print("Хорошо!")
# elif mark == 3:
#     print("Удовлетворительно!")
# else:
#     print("Нужно подучиться!")



# Проверка на чётность

# number = 7 #% - остаток от деления
# if number % 2 == 0:
#     print("Чётное число")
# else:
#     print("Нечётное число")



# Температура на улице

# temp = 25
# if temp > 30:
#     print("Очен жарко!")
# elif temp > 20:
#     print("Тепло, можно на футболке")
# elif temp > 10:
#     print("Прохладно, нужна куртка")
# else:
#     print("Холодно, одевайся теплее!")


# import requests
# url ="https://api.open-meteo.com/v1/forecast?"
# params = {
#     'latitude': 41.31,
#     'longitude': 69.28,
#     'current_weather': True
# }
# response = requests.get(url, params=params)
# data = response.json()
#
# trmperature = data['current_weather']['temperature']
# windSpeed = data['current_weather']['windspeed']
#
# print("Температура", trmperature)
# print("Скорост ветра", windSpeed)






# s = input()
#
# digits = []
#
# for i, ch in enumerate(s):
#     if ch.isdigit():
#         digits.append((int(ch), i))
#
# if not digits:
#     print("NO DIGITS")
# else:
#     max_digit, index = max(digits, key=lambda x: x[0])
#
#     power = max_digit ** 2 + index
#
#     print(f"digit={max_digit}")
#     print(f"index={index}")
#     print(f"power={power}")
#
#     if power < 20:
#         print("LOW")
#     elif power <= 50:
#         print("MEDIUM")
#     else:
#         print("HIGH")




a = input("enter num: ")
b = int("enter another num: ")
list1 = []
with open("file.txt", "a") as f:
    f.write(a + "\n")
    f.write(b)
with open("file.txt", "r") as f:
    for line in f:
        list1.append(int(line))

print(sum(list1))