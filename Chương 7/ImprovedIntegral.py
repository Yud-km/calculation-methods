import numpy as np

print('tinh [∫(1/x) dx] bang phuong phap cai tien.')

a = 0.5
b = 0.9
def f(x):
    return 1 / x

esp = 0.001




def trapezoidRule(h, n):
    x = np.zeros(n + 1)
    I = 0
    x[0] = a
    for i in range(1, n + 1):
        x[i] = x[i-1] + h
       
    for i in range(n + 1):
        if i == 0 or i == n:
            I += f(x[i])
        else:
            I += 2 * f(x[i])
            
    I = I * h / 2

    return I
    

def improvedIntegral():
    h = 0.8
    error = 1
    I = []
    idx = 0
    print('n\th\tI\t\t\tError')
    while abs(error) > esp:
        n = round((b-a)/h)
        res = trapezoidRule(h, n)
        I.append(res)
        

        if len(I) == 1:
            print(f'{n+1}\t{h}\t{I[idx]}')
        else:
            error = (I[idx]-I[idx-1])/3
            print(f'{n+1}\t{h}\t{I[idx]}\t{error}')

        idx += 1
        h /= 2

    print(f'[∫(1/x) dx] ({a}, {b}) = ', I[idx-1])




if __name__ == '__main__':
    improvedIntegral()