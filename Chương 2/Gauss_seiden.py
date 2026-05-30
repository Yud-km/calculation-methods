# giai he phuong trinh su dung pp khu gauss
#dieu kien hoi tu dg cheo chinh troi
print('Program to solve system of equations Ax = b using gauss - seiden')



import numpy as np
import random



#_______________________________KHOI TAO_________________________________________

#khoi tao ma tran vuong 
rows, cols = map(int, input("Enter the number of row and col of the matrix: ").split())
if(rows != cols):
    print("This is not a square matrix.")
    exit()



matrix_A = np.zeros((rows, cols))
for i in range(rows):
    for j in range(cols):
        element = float(input(f'Enter the element A[{i}][{j}]:'))
        #element = random.randint(1, 10)
        matrix_A[i][j] = (float)(element)

print("ma tran A:")
print(matrix_A)
print()



#khoi tao vector b
vector_b = []
for i in range(rows):
    element = float(input(f'Enter the element b[{i}]: '))
    #element = random.randint(1,10)
    vector_b.append(float(element))

print("vector b : ")
print(vector_b)
print()


#dieu kien dung 
eps = 0.001
k = 0#dem so lan lap 


#luu phan du
R = np.zeros(rows)


#ma tran luu nghiem qua cac buoc lap
x_cur = np.zeros(rows)
x_next = np.zeros(rows)

#__________________________________________________________________________________


#_________________________________Gauss - seiden___________________________________



def Gauss_seiden(matrix_A):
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
            x_cur[i] = x_next[i]
        print(x_cur)
        k = k + 1
        error = new_error


#__________________________________________________________________________________



if __name__ == '__main__':
    print('Choose the original solution x = ',x_cur)
    Gauss_seiden(matrix_A)
    print('Solutions of the system of equation : ')
    print('x = ', x_cur)
    print("So buoc lap : ", k)
