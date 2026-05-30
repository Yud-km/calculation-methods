# y' = 1000(y-(t+2)) + 1 y0 = 1

import numpy as np
import matplotlib.pyplot as plt


a = 0
b = 0.01
h = [0.0005, 0.001, 0.002, 0.0025]

y0 = 1

def f(t, y):
    return (-1000*(y - (t + 2)) + 1)
    #return t + y


def ExplicitEuler(h):
    y = []
    n = round((b-a)/h)
    t = np.zeros(n + 1)
    for i in range(1, n + 1):
        t[i] = t[i-1] + h
    for i in range(n + 1):
        if i == 0:
            y_i = y0 + h * f(t[0], y0)
            y.append(y_i)
        else:
            y_i = y[i-1] + h * f(t[i], y[i-1])
            y.append(y_i)

        #print(f'n = {i} -> y{i + 1} = ', y[i])

    res = y[-1]
    #xoa phan tu cuoi
    y = y[:-1]
    #them y0 vao dau 
    y.insert(0, y0)

    return t, y, res





if __name__ == '__main__':
    result = []
    for i in range(len(h)): 
        t, y, res = ExplicitEuler(h[i])
        result.append(res)
        plt.plot(t, y, label = f'h = {h[i]}')
    print(result)
    plt.xlabel('t')
    plt.ylabel('y')
    plt.legend()
    plt.show()


    