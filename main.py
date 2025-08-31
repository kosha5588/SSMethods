import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def objective_function(x, y, A=2, B=6):
    return (x**2 + y**2) / A - B * (np.cos(x) + np.cos(y))

x = np.linspace(-8, 8, 200)
y = np.linspace(-8, 8, 200)
X, Y = np.meshgrid(x, y)
Z = objective_function(X, Y)

fig = plt.figure(figsize=(16, 6))

ax1 = fig.add_subplot(121, projection='3d')
surf = ax1.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
ax1.contour(X, Y, Z, zdir='z', offset=np.min(Z)-2, cmap='coolwarm')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('F(x, y)')
ax1.set_title('3D график функции')
fig.colorbar(surf, ax=ax1, shrink=0.5)

ax2 = fig.add_subplot(122)
contour = ax2.contourf(X, Y, Z, 20, cmap='viridis')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Контурный график')
fig.colorbar(contour, ax=ax2, shrink=0.5)

plt.tight_layout()
plt.show()

def simple_stochastic_search(N, bounds, A=2, B=6):
    samples = np.column_stack([
        np.random.uniform(b[0], b[1], N) for b in bounds
    ])
    values = objective_function(samples[:,0], samples[:,1], A, B)
    min_idx = np.argmin(values)
    return samples[min_idx], values[min_idx]

bounds = [(-8, 8), (-8, 8)]
N = 100000

point_ss, value_ss = simple_stochastic_search(N, bounds)
print(f'''
Простой стохастический поиск:
- Точка минимума: ({point_ss[0]:.5f}, {point_ss[1]:.5f})
- Значение функции: {value_ss:.5f}
''')

def simulated_annealing(bounds, T_init=100, T_min=1e-5, cooling_rate=0.95, max_iter=5000, A=2, B=6):
    current = np.array([
        np.random.uniform(b[0], b[1]) for b in bounds
    ])
    current_val = objective_function(*current, A, B)
    best = current.copy()
    best_val = current_val
    T = T_init
    
    trajectory = [current.copy()]
    
    for _ in range(max_iter):
        new = current + np.random.randn(2) * T
        new = np.clip(new, [b[0] for b in bounds], [b[1] for b in bounds])
        new_val = objective_function(*new, A, B)
        
        delta = new_val - current_val
        
        if delta < 0 or np.exp(-delta / T) > np.random.rand():
            current = new
            current_val = new_val
            if current_val < best_val:
                best = current.copy()
                best_val = current_val
        
        T *= cooling_rate
        if T < T_min:
            break
        
        trajectory.append(current.copy())
    
    return best, best_val, np.array(trajectory)


point_sa, value_sa, trajectory = simulated_annealing(bounds)
print(f'''
Метод имитации отжига:
- Точка минимума: ({point_sa[0]:.5f}, {point_sa[1]:.5f})
- Значение функции: {value_sa:.5f}
''')


fig = plt.figure(figsize=(12, 6))
ax = fig.add_subplot(111)
contour = ax.contourf(X, Y, Z, 20, cmap='viridis', alpha=0.6)
ax.plot(trajectory[:,0], trajectory[:,1], 'r-', lw=0.5, alpha=0.5)
ax.scatter(*point_sa, c='red', s=100, label='Отжиг')
ax.scatter(*point_ss, c='blue', s=100, label='Стохастический')
ax.set_xlim(-8, 8)
ax.set_ylim(-8, 8)
ax.legend()
plt.title('Траектория поиска минимума')
plt.colorbar(contour)
plt.show()

print(f'''
Сравнение результатов:
{'Метод':<25} | {'Координаты (x, y)':<25} | {'Значение F(x,y)'}
{'-'*65}
{'Простой поиск':<25} | ({point_ss[0]:.5f}, {point_ss[1]:.5f}) | {value_ss:.5f}
{'Метод отжига':<25} | ({point_sa[0]:.5f}, {point_sa[1]:.5f}) | {value_sa:.5f}
Теоретический минимум | (0.00000, 0.00000)          | -12.00000
''')