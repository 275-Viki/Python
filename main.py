from datetime import datetime
from models import Book

# Текущата година се взима автоматично от системата
CURRENT_YEAR = datetime.now().year

# Tuple (кортеж) с позволените жанрове
ALLOWED_GENRES = ("Фантастика", "Криминале", "Класика", "Наука", "История")

# List (списък) с първоначални обекти от клас Book
library = [
    Book("1984", "Джордж Оруел", "Класика", 1949),
    Book("Дюн", "Франк Хърбърт", "Фантастика", 1965),
    Book("Кратка история на времето", "Стивън Хокинг", "Наука", 1988),
    Book("Убийство в Ориент Експрес", "Агата Кристи", "Криминале", 1934),
    Book("Фондацията", "Айзък Азимов", "Фантастика", 1951),
    Book("Гордост и предразсъдъци", "Джейн Остин", "Класика", 1813),
    Book("Под игото", "Иван Вазов", "Класика", 1894),
    Book("И не остана никой", "Агата Кристи", "Криминале", 1939),
    Book("Сапиенс", "Ювал Ноа Харари", "История", 2011),
    Book("Космос", "Карл Сейгън", "Наука", 1980)
]

while True:
    print("\n=== СИСТЕМА ЗА УПРАВЛЕНИЕ НА БИБЛИОТЕКА ===")
    print("1. Покажи всички книги (подредени по заглавие)")
    print("2. Добави нова книга")
    print("3. Заеми книга")
    print("4. Върни книга")
    print("5. Статистика (уникални автори и брой книги по жанр)")
    print("6. Изход")

    choice = input("Изберете опция (1-6): ")

    # 1. Показване на книгите, подредени по заглавие
    if choice == "1":
        print("\nКаталог на библиотеката:")
        sorted_books = sorted(library, key=lambda book: book.title.lower())
        number = 1
        for book in sorted_books:
            print(number, ".", book.get_info())
            number = number + 1

    # 2. Добавяне на нова книга
    elif choice == "2":
        title = input("Заглавие: ").strip()
        author = input("Автор: ").strip()

        if title == "" or author == "":
            print("Заглавието и авторът не могат да са празни!")
        else:
            # Проверка дали книгата вече съществува
            duplicate = False
            for book in library:
                if book.title.lower() == title.lower() and book.author.lower() == author.lower():
                    duplicate = True

            if duplicate:
                print("Тази книга вече съществува в библиотеката!")
            else:
                # До 3 опита за въвеждане на валидна година (между 100 и текущата)
                year_attempts = 0
                year = 0
                while year_attempts < 3:
                    year_text = input("Година на издаване (100 - " + str(CURRENT_YEAR) + "): ")
                    if year_text.isdigit() and 100 <= int(year_text) <= CURRENT_YEAR:
                        year = int(year_text)
                        break
                    else:
                        year_attempts = year_attempts + 1
                        if year_attempts < 3:
                            print("Невалидна година! Оставащи опити:", 3 - year_attempts)

                if year_attempts == 3:
                    print("Позволените опити са превишени! Връщане към менюто.")
                else:
                    # До 3 опита за въвеждане на валиден жанр
                    print("Позволени жанрове:", ALLOWED_GENRES)
                    attempts = 0
                    genre = ""
                    while attempts < 3:
                        genre = input("Жанр: ").strip().capitalize()
                        if genre in ALLOWED_GENRES:
                            break
                        else:
                            attempts = attempts + 1
                            if attempts < 3:
                                print("Невалиден жанр! Оставащи опити:", 3 - attempts)

                    if attempts < 3:
                        library.append(Book(title, author, genre, year))
                        print("Книгата", title, "беше добавена успешно!")
                    else:
                        print("Позволените опити са превишени! Връщане към менюто.")

    # 3. Заемане на книга
    elif choice == "3":
        search = input("Въведете заглавие (или част от него): ").strip().lower()
        matches = []
        for book in library:
            if search != "" and search in book.title.lower():
                matches.append(book)

        chosen = None
        if len(matches) == 0:
            print("Не е намерена книга с такова заглавие.")
        elif len(matches) == 1:
            chosen = matches[0]
        else:
            print("Намерени са няколко книги:")
            number = 1
            for book in matches:
                print(number, ".", book.get_info())
                number = number + 1
            number_text = input("Изберете номер: ")
            if number_text.isdigit() and 1 <= int(number_text) <= len(matches):
                chosen = matches[int(number_text) - 1]
            else:
                print("Невалиден избор.")

        if chosen is not None:
            if chosen.borrow_book():
                print("Успешно заехте", chosen.title)
            else:
                print("Книгата", chosen.title, "не е налична в момента.")

    # 4. Връщане на книга
    elif choice == "4":
        search = input("Въведете заглавие (или част от него): ").strip().lower()
        matches = []
        for book in library:
            if search != "" and search in book.title.lower():
                matches.append(book)

        chosen = None
        if len(matches) == 0:
            print("Не е намерена книга с такова заглавие.")
        elif len(matches) == 1:
            chosen = matches[0]
        else:
            print("Намерени са няколко книги:")
            number = 1
            for book in matches:
                print(number, ".", book.get_info())
                number = number + 1
            number_text = input("Изберете номер: ")
            if number_text.isdigit() and 1 <= int(number_text) <= len(matches):
                chosen = matches[int(number_text) - 1]
            else:
                print("Невалиден избор.")

        if chosen is not None:
            if chosen.return_book():
                print("Успешно върнахте", chosen.title)
            else:
                print("Книгата", chosen.title, "вече е в библиотеката.")

    # 5. Статистика
    elif choice == "5":
        # Set (множество) с уникалните автори
        unique_authors = set()
        for book in library:
            unique_authors.add(book.author)
        print("\nУникални автори:", len(unique_authors))
        for author in sorted(unique_authors):
            print(" -", author)

        # Dict (речник) с броя книги по жанр
        genre_counts = {}
        for book in library:
            if book.genre in genre_counts:
                genre_counts[book.genre] = genre_counts[book.genre] + 1
            else:
                genre_counts[book.genre] = 1
        print("Брой книги по жанр:")
        for genre, count in genre_counts.items():
            print(" -", genre, ":", count)

    # 6. Изход
    elif choice == "6":
        print("Довиждане!")
        break

    else:
        print("Невалиден избор. Моля, въведете число от 1 до 6.")
