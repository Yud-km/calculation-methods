# giai he phuong trinh su dung pp khu gauss
print('Program to solve system of equations Ax = b using Jacobi method')



import numpy as np
import random


#___________________________________KHOI TAO_______________________________________________

#khoi tao ma tran vuong 
rows, cols = map(int, input("Enter the number of row and col of the matrix: ").split())
if(rows != cols):
    print("This is not a square matrix.")
    exit()


matrix_A = np.zeros((rows, cols))
for i in range(rows):
    for j in range(cols):
        element = float(input(f'Enter the element A[{i}][{j}]:'))
       # element = random.randint(1, 10)
        matrix_A[i][j] = (float)(element)

print("ma tran A:")
print(matrix_A)


#khoi tao vector b
vector_b = []
for i in range(rows):
    element = float(input(f'Enter the element b[{i}]: '))
    #element = random.randint(1,10)
    vector_b.append(float(element))

print("vector b : ")
print(vector_b)


#dieu kien dung 
eps = 0.001
k = 0#dem so lan lap 


#luu phan du
R = np.zeros(rows)


#ma tran luu nghiem qua cac buoc lap
x_cur = np.zeros(rows)
x_next = np.zeros(rows)

#_______________________________________________________________________________________



#__________________________________QUA TRINH LAP JACOBI__________________________________

def Jacobi(matrix_A):
    global k
    error = 1
    print(x_cur)
    while(error > eps):
        new_error = 0
        for i in range(rows):
            R[i] = vector_b[i]
            for j in range(cols):
                R[i] -= matrix_A[i][j] * x_cur[j]
            x_next[i] = x_cur[i] + R[i] / matrix_A[i][i] 

            if new_error < abs(x_next[i] - x_cur[i]):
                new_error = abs(x_next[i] - x_cur[i])

            
        for i in range(rows):
            x_cur[i] =x_next[i]
        print(x_cur)
        #max_element = max(map(lambda a, b : abs(a - b), x_cur, x_next))
        #error = max_element

        k = k + 1#tang buoc lap
        
        error = new_error


#_________________________________________________________________________________________


if __name__ == '__main__':
    print('Choose the original solution x = ',x_cur)
    Jacobi(matrix_A)
    print('x = ', x_cur)
    print('so buoc lap : ', k)
