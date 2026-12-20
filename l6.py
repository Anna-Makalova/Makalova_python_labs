from abc import ABC, abstractmethod


class Book(ABC):
    pages = 0
    time = 0
    pics = 0

    def __init__(self, pages, time, pics):
        self.pages = pages
        self.time = time
        self.pics = pics

    
    def time_total(self):
        return self.time * self.pages

    
    @abstractmethod
    def items_per_page(self):
        pass
        
    def __gt__(self, other):
        
        if type(self) is not type(other):         #оба объекта должны быть одного класса
            raise TypeError(
                f"Нельзя сравнить {type(self).__name__} и {type(other).__name__}"
            )
        return self.time_total() > other.time_total()

    def __str__(self):
        return (
            f"{type(self).__name__}(pages={self.pages}, "
            f"time={self.time}, pics={self.pics})"
        )


class Encyclopedia(Book):
    def __init__(self, pages, time, pics, art_count):
        super().__init__(pages, time, pics)
        self.art_count = art_count  #количество статей

    def items_per_page(self):
        if self.pages == 0:
            return 0
        return self.art_count / self.pages

    def __str__(self):
        return (
            f"Encyclopedia(pages={self.pages}, time={self.time}, "
            f"pics={self.pics}, art_count={self.art_count})"
        )


class Telephone(Book):
    def __init__(self, pages, time, pics, number_count):
        super().__init__(pages, time, pics)
        self.number_count = number_count #количество номеров

    def items_per_page(self):
        if self.pages == 0:
            return 0
        return self.number_count / self.pages

    def __str__(self):
        return (
            f"Telephone(pages={self.pages}, time={self.time}, "
            f"pics={self.pics}, number_count={self.number_count})"
        )


if __name__ == "__main__":
    e1 = Encyclopedia(500, 2, 100, 400)
    e2 = Encyclopedia(300, 3, 50, 100)
    t1 = Telephone(200, 1, 10, 5000)

    
    print(e1)
    print(e2)
    print(t1)

    print(f"e1.time_total() = {e1.time_total()}")
    print(f"e2.time_total() = {e2.time_total()}")
    print(f"t1.time_total() = {t1.time_total()}")

    print(f"e1.items_per_page() = {e1.items_per_page():.3f}")
    print(f"e2.items_per_page() = {e2.items_per_page():.3f}")
    print(f"t1.items_per_page() = {t1.items_per_page():.3f}")


    print(f"e1 > e2 : {e1 > e2}")
    print(f"e2 > e1 : {e2 > e1}")


    try:
        print(e1 > t1)
    except TypeError as err:
        print(f"Ожидаемая ошибка: {err}")