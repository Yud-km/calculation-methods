import numpy as np
import math

print('tinh [∫(1/x) dx] bang phuong phap simpsom 1/3.')
#can tich phan 
a = 3.1
b = 3.9

def f(x):
    return 1 / x


h = [0.8, 0.4, 0.2, 0.1, 0.01]


# I = h(f0 + 2f1 + 2f2 +......+ 2f(n-1) + fn)
I = np.zeros(len(h))
#I_exact = math.log(b) - math.log(a)
#Error = np.zeros(len(h))


def SimpsonRule(h):
    for k in range(len(h)):
        n = round((b-a)/h[k])
        x = np.zeros(n + 1)
        x[0] = a
        for i in range(1, n + 1):
            x[i] = x[i-1] + h[k]
        #tinh sai so
        eps = max(x, key = lambda num : 24/num**5)
        error = -(x[-1] - x[0])*(h[k]**4)*(24/eps**5)/90

        I[k] = f(x[0])
        for i in range(1, n + 1):
            if i == n :
                if n < 2:
                    I[k] += 4  *f(x[i])
                else:
                    I[k] += f(x[i])
            else:
                if i % 2 == 0:
                    I[k] += 2 * f(x[i])
                else: 
                    I[k] += 4 * f(x[i])
    
        I[k] = I[k]*h[k]/3 + error
    
    #in ket qua 
    print('h\tI')
    for k in range(len(h)):
        print(f'{h[k]}\t{I[k]}')


if __name__ == '__main__':
    SimpsonRule(h)