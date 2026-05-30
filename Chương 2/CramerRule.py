#giai he pt voi cramer rule
print('Program to find solutions of a system of equations using the Cramer rule.')

import numpy as np
import Determinant 


#xj = det(Aj)/det(A)

rows = Determinant.rows
cols = Determinant.cols
matrix_A = Determinant.A


matrix_B = matrix_A.copy()

vector_b = []
for i in range(rows):
    element = float(input(f'Enter the element b[{i}]: '))
    vector_b.append(element)

print('b = ', vector_b)


x = []
det_A = Determinant.Det_gauss(matrix_B)
#giai cramer
def CramerRule(): 
    for j in range(cols):
        tmp = []
        tmp = matrix_A.copy()
        for i in range(rows):
            tmp[i][j] = vector_b[i]

        det_Aj = Determinant.Det_gauss(tmp)
        xj = det_Aj/det_A
        x.append(xj)
        




if __name__ == '__main__':
    CramerRule()
    print('x = ', x)