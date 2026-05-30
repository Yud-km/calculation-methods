import numpy as np
import math

print('Chuong trinh giai nghiem phuong trinh f(x) = x^3 - x^2 - 15x + 1 = 0 bang da thuc.')

#______________________________________Khoi tao________________________________________

#[a, b] doan chua nghiem cua pt f(x) = 0
#f(x) = x^3 - x^2 - 15x + 1 = 0
a = 4
b = 5
#dieu kien dung 
eps = 1e-6

#he so cua da thuc
n = 3 # bac cua da thuc
P = [0, -15, -1, 1]


def f(x):
    y = 0
    for i in range(n, -1, -1):
        y += P[n] * x**n
    return y

def derivative_f(x):
    y = (f(x + eps) - f(x)) / eps
    return y

X = [] # luu nghiem

#_______________________________________________________________________________________


def P_1(P):
    global X
    x = -P[0] / P[1]
    X.append(x)

def P_2(P):
    global X
    delta = P[1] * P[1] - 4 * P[2] * P[0] 
    if delta > 0:
        x1 = (-P[1] + math.sqrt(delta)) / (2 * P[2])
        X.append(x1)
        x2 = (-P[1] - math.sqrt(delta)) / (2 * P[2])
        X.append(x2)


#Newton method
#chon nghiem ban dau
x = 4.5
def NewtonMethod(x):
    error1 , error2 = 1, 1
    x_next = None
    x_cur = x
    while error1 > eps and error2 > eps:
        x_next = x_cur - (f(x_cur) / derivative_f(x_cur))
        error1 = abs(x_next - x_cur)
        error2 = abs(f(x_next))
        x_cur = x_next


    return x_cur



def division(P, x, n):
    Q = np.zeros(n + 1)
    i = n - 1
    while i :
        if i == n - 1:
            Q[i] = P[n]
            i -= 1
            n -= 1
        else:
            Q[i] = P[n] + x * Q[i + 1]
            i -= 1
            n -= 1

    return Q




if __name__ == '__main__':
    Q = P.copy()
    while n:
        if n == 1:
            P_1(Q)
            print('nghiem cua da thuc : ', X) 
            break
        
        elif n == 2:
            P_2(Q)
            print('nghiem cua da thuc : ', X)
            break

        else:
            x = NewtonMethod(x)
            X.append(x)
            Q = division(Q, x, n)

            #tim khoang nghiem moi 
            if len(X) < 3:
                if f(x) * f(1e6) < 0:
                    x = (x + 1e6) / 2
                else:
                    x = (x + -1e6) / 2
        n -= 1


    

