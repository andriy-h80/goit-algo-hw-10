
# 1. Обчисліть значення інтеграла функції за допомогою методу Монте-Карло,
# інакше кажучи, знайдіть площу під графіком (сіра зона).
# 2. Перевірте правильність розрахунків, щоб підтвердити точність методу Монте-Карло,
# шляхом порівняння отриманого результату та аналітичних розрахунків або результату виконання функції quad.
# Зробіть висновки.


import numpy as np
import scipy.integrate as spi

from task_2_grafik import func, a, b, y_min, y_max


def monte_carlo_integrate(func, a, b, y_min, y_max, num_points):
    x = np.random.uniform(a, b, num_points)
    y = np.random.uniform(y_min, y_max, num_points)
    under_curve = np.sum(y < func(x))
    area = (b - a) * (y_max - y_min) * (under_curve / num_points)
    return area


if __name__ == "__main__":
    result, err = spi.quad(func, a, b)
    mc_result = monte_carlo_integrate(func, a, b, y_min, y_max, 1_000_000)
    print("Інтеграл: ", result, err)
    print("Інтеграл Монте-Карло: ", mc_result)    
    