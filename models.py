class Book:
    def __init__(self, title, author, genre, year):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.is_available = True  # по подразбиране книгата е налична

    # Заема книгата, ако е налична
    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            return True
        return False

    # Връща книгата в библиотеката, ако е била заета
    def return_book(self):
        if not self.is_available:
            self.is_available = True
            return True
        return False

    # Връща текст с информация за книгата
    def get_info(self):
        if self.is_available:
            status = "Налична"
        else:
            status = "Заета"
        return ("'" + self.title + "' от " + self.author + " (" + str(self.year) +
                " г.) | Жанр: " + self.genre + " | Статус: " + status)
