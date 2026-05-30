import numpy as np
import math

print('tinh [∫(1/x) dx] bang phuong phap hinh thang.')
#can tich phan 
a = 3.1
b = 3.9

def f(x):
    return 1 / x


h = [0.8, 0.4, 0.2, 0.1]


# I = h(f0 + 2f1 + 2f2 +......+ 2f(n-1) + fn)
I = np.zeros(len(h))
I_exact = math.log(b) - math.log(a)
Error = np.zeros(len(h))

def trapezoidRule(h):
    for k in range(len(h)):
        n = round((b-a)/h[k])
        x = np.zeros(n + 1)
        x[0] = a
        for i in range(1, n + 1):
            x[i] = x[i-1] + h[k]
        #eps = max(x, key = lambda num : 2/num**3)
        #error = -(x[-1] - x[0])*(h[k]**2)*(2/eps**3)/12

        for i in range(n + 1):
            if i == 0 or i == n:
                I[k] += f(x[i])
            else:
                I[k] += 2 * f(x[i])
        
        I[k] = I[k]*h[k]/2
        Error[k] = I_exact - I[k] #- error
            

    #in ket qua 
    print('h\tI\t\t\tError')
    for k in range(len(h)):
        print(f'{h[k]}\t{I[k]}\t{Error[k]}')


if __name__ == '__main__':
    trapezoidRule(h)
