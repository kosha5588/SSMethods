# Function Optimization using Stochastic Search and Simulated Annealing

This project demonstrates optimization techniques for finding the minimum of a 2D function using both Stochastic Search and Simulated Annealing methods.

## 📊 Objective Function
The function being optimized:  
```math
F(x,y) = \frac{x^2 + y^2}{A} - B(\cos(x) + \cos(y))
```
- **A** = 2 
- **B** = 6
- Search space: `x,y ∈ [-8, 8]`

### Function Properties:
- Global minimum at (0, 0)
- Multiple local minima
- Symmetric about coordinate axes

## 🧪 Optimization Methods
The project implements two methods:

### 1. Simple Stochastic Search
- Random sampling within search space
- Selects point with minimum function value
- Parameters: `N = 100,000` points

### 2. Simulated Annealing
- Iterative optimization algorithm inspired by metallurgy
- Parameters:
  - Initial temperature (`T_init`): 100
  - Minimum temperature (`T_min`): 10<sup>-5</sup>
  - Cooling rate (`cooling_rate`): 0.95
  - Maximum iterations (`max_iter`): 5000

## 🚀 Getting Started
```bash
python main.py
```

## 📈 Visualizations
The program generates:
1. 3D surface plot of the function
2. Color-coded contour plot
3. Optimization trajectory for Simulated Annealing
4. Comparative result plot

## 📝 Results
Output includes:
- Optimization results for both methods
- Minimum point coordinates and function value
- Comparison with theoretical minimum at (0, 0)

### Sample Output
```
Simple Stochastic Search:
- Minimum at: (0.12345, -0.05678)
- Function value: -11.87654

Simulated Annealing:
- Minimum at: (0.00321, -0.00145)
- Function value: -11.99876

Results Comparison:
Method                 | Coordinates (x, y)    | Function Value
-------------------------------------------------
Stochastic Search       (0.12345, -0.05678)     -11.87654
Simulated Annealing     (0.00321, -0.00145)     -11.99876
Theoretical Minimum     (0.00000, 0.00000)      -12.00000
```
