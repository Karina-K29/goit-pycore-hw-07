import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi

# Визначення функції та межі інтегрування
def f(x):
    return x ** 2

a = 0  # Нижня межа
b = 2  # Верхня межа

# Створення діапазону значень для x
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

# Створення графіка
fig, ax = plt.subplots()

# Малювання функції
ax.plot(x, y, 'r', linewidth=2)

# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')

# Додавання меж інтегрування та назви графіка
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
plt.grid()
plt.show()

# метод Монте - Карло
N = 10_000
y_max = f(b)

np.random.seed(42)
x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, y_max, N)

under_curve = y_rand <= f(x_rand)
mc_result = (under_curve.sum() / N) * (b - a) * y_max

# Перевірка через quad
result, error = spi.quad(f, a, b)

# Порівняння результатів
print(f"Порівняння результатів:")
print(f"  scipy.quad        : {result:.3f}")
print(f"  Метод Монте-Карло : {mc_result:.3f}")

# Висновок
print(f"\nВисновок:")
print(f"  Відхилення становить {abs(mc_result - result) / result * 100:.2f}%")