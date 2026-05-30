import numpy as np
import matplotlib.pyplot as plt

# Định nghĩa hàm số f(x)
def f(x):
    return x**3 - x**2 - 15*x + 1

#do thi 
def graph ():
    plt.xlim(-10, 10)
    plt.ylim(-30, 30)
    x = np.linspace(-10, 10, 500)
    #ve do thi
    plt.plot(x, f(x), label = 'f(x) = x^3 - x^2 - 15x + 1')
    # Tìm điểm giao điểm với trục Ox
    intersection_x = np.roots(np.array([1, -1, -15, 1]))
    intersection_y = np.zeros_like(intersection_x)
    # Vẽ điểm giao điểm
    plt.plot(intersection_x, intersection_y, 'ro', label='ngiem pt f(x) = 0')
    #hien thi do thi va chu thich
    plt.legend()
    plt.grid(True)
    plt.show()



if __name__ == '__main__':
    graph()