# import csv
import pandas as pd
class Customer:
    def __init__(self, name=None, surname=None, date_birthday=None, address=None, category_of_rights=None, color_car=None, age=None, car_age=None, vision=None, another_option=None,  selected_playlist=None):
        self.name = name
        self.surname = surname
        self.date_birthday = date_birthday
        self.address = address
        self.category_of_rights = category_of_rights
        self.color_car = color_car
        self.age = age
        self.car_age = car_age
        self.vision = vision
        self.another_option = another_option
        self.selected_playlist = selected_playlist
    def register(self, data):
        self.name = data.get("name")
        self.surname = data.get("surname")
        self.date_birthday = data.get("date_birthday")
        self.address = data.get("address")
        self.category_of_rights = data.get("category_of_rights")
        self.color_car = data.get("color_car")
        self.age = data.get("age")
        self.car_age = data.get("car_age")
        self.vision = data.get("vision")
        self.another_option = data.get("another_option")
        self.selected_playlist = data.get("selected_playlist")
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.is_available = True


    def rent(self):
        if self.is_available:
            self.is_available = False
            print(f"Вы уже успешно забронировали машину {self.make} {self.model}")
        else:
            print(f"Извини, но машина {self.make} {self.model} уже забронирована")


    def return_car(self):
        if not self.is_available:
            self.is_available = True
            print(f"Вы успешно вернули машину {self.make} {self.model}")

    def __str__(self):
        status = "Доступна" if self.is_available else "Забронирована"
        return f"{self.make} {self.model} - {status}"


class CarCatalog:
        def show_cars(self):
            choose = input("Продолжить программу? (Эти типо реклама): ").lower()
            if choose == "да":
                print("РЕКЛАМА")
                for car in cars:
                    print(car)
            elif choose == "нет":
                print("Реклама ну ты молодец")
                return
            

class CarBooking:
    def select_car(self):
        for car in cars:
            print(car)
        print("Внимание марка автомобился должна быть точная иначе наша програма её не разпозанет!")
        choice = input("Введите марку которую хотите выбрать: ").lower()
        found = False
        for car in cars:
            full_name = f"{car.make} {car.model}".lower()
            if full_name == choice:
                found = True
                if car.is_available:
                    car.rent()
                    save_cars.append(car)
                else:
                    print(f"Извини но {car.make} {car.model} уже забронирована")
                break
        if not found:
            print(f"Извините но {choice} нету в списке")

class PlaylistService:
    def __init__(self):
        self.play_lists = {
            "mood": {
                "chill-telax": "https://www.youtube.com/watch?v=5qap5aO4i9A",
                "energy-party": "https://www.youtube.com/watch?v=2g5xkLqIElU",
                "road-trip-classics": "https://www.youtube.com/watch?v=1V_xRb0x9aw",
            },
            "genre": {
                "hip-hop": "https://www.youtube.com/watch?v=Ksun-Vas0Yo",
                "lo-fi": "https://www.youtube.com/watch?v=n61ULEU7CO0",
                "pop hits": "https://www.youtube.com/watch?v=PABpxJnCGjM",
            },
        }
    def get_playlist(self, selected_playlist):
        if not selected_playlist:
            return None
        ptype = selected_playlist["type"]
        choice = selected_playlist["choice"]
        return self.play_lists.get(ptype, {}).get(choice)
class RentalConfirmation:
    def __init__(self, customer, car, playlist_service):
        self.customer = customer
        self.car = car
        self.playlist_service = playlist_service
        


    def show_contract(self):
        print("Ваш договор:")
        print(f"""1. Общая информация)

Название компании: Auto

Тип автомобиля: седан / кроссовер / внедорожник / минивэн
Имя клиента: {self.customer.name} {self.customer.surname}
Адрес: {self.customer.address}
Возраст: {self.customer.age}
Категория прав: {self.customer.category_of_rights}
Цвет (по выбору клиента): {self.customer.color_car}
Год машины: {self.customer.car_age}
Дополнительные пожелание клиента: {self.customer.another_option}
Спасибо {self.customer.name}!
Марка и модель: {self.car.make} {self.car.model}

ВСЁ О НАШЕМ ДОГОВОРЕ НА НАШЕМ СПЕЦАЛЬНОМ ОФИЦАЛЬНОМ САЙТЕ ПЕРЕД ТЕМ КАК АРЕНДОВАТЬ МАШИНУ ВНИМАТЕЛЬНО ЕГО ПРОЧИТАЙТЕ, НАШ САЙТ(WWW.SITE.COM)""") 
        selected = self.customer.selected_playlist
        if selected:
            link = self.playlist_service.get_playlist(selected)

            if link:
                print(f"Опция: Идеальный плейлист {selected['choice']}")
                print(f"Сссылка на плейлист: {link}")
        # playlist_service = PlaylistService()
        # if self.customer.play_list_of_travel:
        #     link = playlist_service.get_playlists_link("mood", self.customer.play_list_of_travel)
        #     if link:
        #         print(f"Опция: Идеальный плейлист ({self.customer.play_list_of_travel.title()})")
        #         print(f"Ссылка на плейлист: {link}")
        # elif self.customer.play_list_of_music:
        #     link = playlist_service.get_playlists_link("genre", self.customer.play_list_of_music)
        #     if link:
        #         print(f"Опция: Идеальный плейлист ({self.customer.play_list_of_music.title()})")
        #         print(f"Ссылка на плейлист: {link}")

# cars = []
# with open("D:\\Рабочий стол файлы\\Take_car\\Take_car\\cars.csv", newline="", encoding="utf-8") as file:
#     reader = csv.DictReader(file) 
#     for row in reader:
#         car = Car(row["make"], row["model"]) 
#         cars.append(car) 
# for c in cars:
#     print(c) 
cars = []
df = pd.read_csv("D:\\Рабочий стол файлы\\Take_car\\Take_car\\cars.csv", encoding="utf-8")
for i, row in df.iterrows():
    cars.append(Car(row["make"], row["model"]))
save_cars = []
save_your_information = []
playlist_service = PlaylistService()
while True:
    input("Добро пожаловать в компанию Auto, нажмите пробел чтобы продолжить!")
    print("Выберите действие")
    print("\n1. Просмотреть список автобилей \n2. Выбрать и забронировать авто \n3. Зарегестрироваться \n4. Договор аренды \n5.Просмотреть данные о вашей регистраций \n6.Вернуть машину \n7.Выйти из программы")
    autos = int(input("Выберите действие (1-7): "))
    if autos == 1:
        CarCatalog().show_cars()
    elif autos == 2:
        CarBooking().select_car()
    elif autos == 3:
            data = {}
            data["name"] = input("Введите ваше имя: ")
            data["surname"] = input("Введите вашу фамилию: ")
            data["date_birthday"] = input("Введите ваш год рождения: ")
            data["address"] = input("Введите адрес: ")
            data["category_of_rights"] = input("Введите категория прав: ")
            data["color_car"] = input("Введите цвет машины: ")
            data["age"] = int(input("Введите ваш возраст: "))

            if data["age"] < 21:
                print("Вам ещё рано водить машину!")
            else:
                data["car_age"] = int(input("Введите год вашей машины: "))
                data["vision"] = float(input("Введите зрение: "))
                data["another_option"] = input("Дополнительные пожелания: ")
                
                if input("Хотите идеальный плейлист? Да/Нет: ").lower() == "да":
                    print("Выберите категорию: \n1. Настроение поездки \n2. Жанр музыки")
                    category_of_options = input("Выберите опцию из категорий 1 или 2: ").strip()

                    if category_of_options == "1":
                        print("\nДоступные настроение:")
                        for mood in playlist_service.play_lists["mood"]:
                            print("-", mood.title())
                        choice = input("Введите настроение (в точности как указано): ").lower()
                        if choice in playlist_service.play_lists["mood"]:
                            data["selected_playlist"] = {"type": "mood", "choice": choice}
                        print("Ссылка:", playlist_service.play_lists["mood"][choice])
                    else:
                        print("Такого настроения нет!")

                elif category_of_options == "2":
                    print("\nДоступные жанры:")
                    for genre in playlist_service.play_lists["genre"]:
                        print("-", genre.title())
                    choice = input("Введите жанр (в точности как указано): ").lower().strip()
                    if choice in playlist_service.play_lists["genre"]:
                        data["selected_playlist"] = {"type": "genre", "choice": choice}
                        print("Ссылка:", playlist_service.play_lists["genre"][choice])
                else:
                    print("Такого жанра нет!")
                customer = Customer()
                customer.register(data)
                save_your_information.append(customer)
    elif autos == 4:
        if not save_your_information or not save_cars:
            print("Сначала зарегистрируйтесь и выберите автомобиль!")
        else:
            customer = save_your_information[-1]
            car = save_cars[-1]
            contract = RentalConfirmation(customer, car, playlist_service)
            contract.show_contract()
    elif autos == 5:
        for c in save_your_information:
            print(f"\nВаше Имя: {c.name} \nВаша Фамилия: {c.surname} \nВаш Возраст: {c.age} \nВаш цвет машины: {c.color_car} \nВаша категория прав {c.category_of_rights}")
    elif autos == 6:
        if not save_cars:
            print("Сначало выберите и забронируйте машину")
        else:
            car = save_cars[-1]
            car.return_car()
            save_cars.remove(car)
    elif autos == 7:
        input("Нажмите Enter чтобы выйти из программы")
        print("До встречи!")
        break