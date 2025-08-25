# Aku52
# class_lz (Octagon)
# Написать класс октагон, атрибуты: сторона и постоянные угол,к.
# Находим параметры: радиус/площать вписанной/описанной окружности, 
                                      # площадь и периметр октага
# Фигуры разных цветов на координатной плоскости

# ИЗМЕНЕНИЯ:
# Окружности касаются 8-ми угольника (В первоначальной лабе была допущена ошибка)
# Добавила вершины для удобства построения октагона
# Добавила название 
# Обработала ошибки



from math import pi
from math import sqrt
from math import radians
from math import cos, sin
from math import tan

import matplotlib.pyplot as plt

class Octagon:
    def __init__(self, side):
        self.side = side
        self.corner_deg = 45
        self.k = 1 + sqrt(2)  # Константа k
        self.fig, self.ax = plt.subplots()

    # Радиус описанной окружности (через вершины)
    def circum_r(self):
        return self.side / (2 * sin(pi / 8))
    
    # Радиус вписанной окружности (касается сторон)
    def inscr_r(self):
        return self.side / (2 * tan(pi / 8))
    
    # Площадь описанной окружности
    def circum_s(self):
        r = self.circum_r()
        return pi * r**2
    
    # Площадь вписанной окружности
    def inscr_s(self):
        r = self.inscr_r()
        return pi * r**2

    # Площадь октагона
    def oct_s(self):
        return 2 * self.side**2 * self.k  # Используем k

    # Периметр октагона
    def oct_p(self):
        return 8 * self.side
    
    # Рисуем описанную окружность
    def circum_r_ax(self, center=(0, 0), color='green'):
        radius = self.circum_r()
        circle = plt.Circle(center, radius, color=color, fill=False)
        self.ax.add_artist(circle)

    # Рисуем вписанную окружность
    def inscr_r_ax(self, center=(0, 0), color='red'):
        radius = self.inscr_r()
        circle = plt.Circle(center, radius, color=color, fill=False)
        self.ax.add_artist(circle)

    # Рисуем октагон
    def draw_octagon(self, color='blue'):
        radius = self.circum_r()
        vertices = []
        for i in range(8):
            angle = radians(i * self.corner_deg)
            x = radius * cos(angle)
            y = radius * sin(angle)
            vertices.append((x, y))

        for i in range(8):
            x_vals = [vertices[i][0], vertices[(i + 1) % 8][0]]
            y_vals = [vertices[i][1], vertices[(i + 1) % 8][1]]
            self.ax.plot(x_vals, y_vals, color=color)

    def show(self):
        self.ax.set_xlim(-40, 40)
        self.ax.set_ylim(-40, 40)
        self.ax.set_aspect('equal')
        plt.grid()
        plt.title('Октагон')
        plt.show()

    def display_metrics(self):
        print(f'Сторона: {self.side}')
        print(f'Константа k: {self.k:.5f}')
        print(f'Радиус описанной окружности: {self.circum_r():.2f}')
        print(f'Площадь описанной окружности: {self.circum_s():.2f}')
        print(f'Радиус вписанной окружности: {self.inscr_r():.2f}')
        print(f'Площадь вписанной окружности: {self.inscr_s():.2f}')
        print(f'Площадь октагона: {self.oct_s():.2f}')
        print(f'Периметр октагона: {self.oct_p():.2f}')


if __name__ == "__main__":
    print('Введите длину стороны октагона (до 33 больше не считаю):')
    try:
        side = int(input())
        if side > 33:
            print("Слишком большая сторона для отображения.")
        else:
            drawer = Octagon(side)
            drawer.display_metrics()
            drawer.draw_octagon()
            drawer.inscr_r_ax()
            drawer.circum_r_ax()
            drawer.show()
    except ValueError:
        print("Ошибка: введите целое число.")
