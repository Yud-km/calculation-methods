#tinh dinh thuc 
print('Program to calculate determinant of matrix') 

import numpy as np
import random


#khoi tao ma tran vuong 
rows, cols = map(int, input("Enter the number of row and col of the matrix: ").split())
if(rows != cols):
    print("This is not a square matrix.")
    exit()


A = np.zeros((rows, cols))
for i in range(rows):
    for j in range(cols):
        element = float(input(f'Enter the element A[{i}][{j}]:'))
        #element = random.randint(1, 10)
        A[i][j] = element

print('A = ')
print(A)


#tinh ma tran bang pp ohan bu dai so 
def Det_isdigit(A):
    n = len(A)

    #dieu kien dung
    if(n == 1):
        return A[0][0]

    if(n == 2):
        return A[0][0]*A[1][1] - A[0][1]*A[1][0]

    res = 0
    #co dinh i cho j chay 
    #det(A) = xichma(A[1,j]*(-1)^(1+j)*M[i,j])  j = 1 ... cols
    for j in range(cols):
        B = []
        for i in range(1,rows):
            row = []
            for k in range(cols):
                if k != j:
                    row.append(A[i][k])
            B.append(row)
        res += A[0][j] * ((-1)** j) * Det_isdigit(B)

    return res



#tinh dinh thguc bang tich duong cheo chinh
#khu gauss
#ktra A[0,0] phai != 0
swaped = 0
#qua trinh khu
ok = True
def Gauss_elimination(A):
    for j in range(cols):
        if A[j][j] == 0:
            global ok
            global swaped
            ok = False
            for i in range(rows):
                if A[i][j] != 0:
                    ok = True
                    for k in range(cols):
                        A[j][k], A[i][k] = A[i][k], A[j][k]
                    ++swaped
                    break
        if(ok == False):
            return
        for i in range(j + 1, rows):
            em = A[i][j] / A[j][j]
            for k in range(cols):
                A[i][k] = A[i][k] - A[j][k] * em


def Det_gauss(A): 
    Gauss_elimination(A)
    if(ok == False):
        return 0
    res = 1
    for i in range(rows):
        res *= A[i][i]
    if swaped % 2 == 1:
        return -res
    return res




if __name__ == '__main__':
    if(len(A) < 4):
        det = Det_isdigit(A)
        print('det(A) = ', det)
    else:
        det = Det_gauss(A)
        print('det(A) =', det)
