
import numpy as np
import math

print('tinh [∫(1/x) dx] bang phuong phap tich phan Romberg.')

#can tich phan 
a = 3.1
b = 3.9

h = [0.8, 0.4, 0.2, 0.1]
def f(x):
    return 1 / x


#B1 dung ct hinh thang de tinh tich phan voi h tuong ung
# I = h(f0 + 2f1 + 2f2 +......+ 2f(n-1) + fn)
I = np.zeros(len(h))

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
       
            

    #in ket qua 
    print('h\tI')
    for k in range(len(h)):
        print(f'{h[k]}\t{I[k]}')



#B2 ngoai suy
def extrapolation(I, h):
    R = 2
    n = 2#vi dung ct hinh thang nen n ban dau = 2
    error = np.zeros(len(h)-1)
    extrapolationValue = np.zeros(len(h))
    for i in range(len(h)):
        extrapolationValue[i] = I[len(h) - i - 1]


    while True:
        for i in range(len(error),0,-1):
            error[i-1] = (extrapolationValue[i-1] - extrapolationValue[i])/(R**n - 1)
        for i in range(len(error)):
            extrapolationValue[i] += error[i]

        if len(error) == 1:
            break
        #xoa di phtu cuoi cung cua error
        error = error[:-1]
        n += 2

    
    print(f'[∫(1/x) dx] ({a}, {b}) = ', extrapolationValue[0])



if __name__ == '__main__':
    trapezoidRule(h)
    extrapolation(I, h)


        
        






  