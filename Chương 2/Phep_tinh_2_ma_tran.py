import numpy as np


print("The program performs calculations between two matrices.")
print()


#khoi tao 2 ma tran
rows_A, cols_A = map(int, input("Enter the number of row and col of matrix A: ").split())
matrix_A = np.zeros((rows_A, cols_A))
print("Enter the elements of matrix A")
for i in range(rows_A):
    for j in range(cols_A):
        element = float(input(f"Enter elemene A[{i}][{j}]: "))
        matrix_A[i][j] = element

rows_B, cols_B = map(int, input("Enter the number of row and col of matrix B: ").split())
matrix_B = np.zeros((rows_B, cols_B))
print("Enter the elements of matrix B")
for i in range(rows_B):
    for j in range(cols_B):
        element = float(input(f"Enter elemene B[{i}][{j}]: "))
        matrix_B[i][j] = element




#tinh tong 2 ma tran 
#c[i,j] = a[i,j] + b[i,j]
matrixSum = np.zeros((rows_A, cols_A))
def sumAB():
    if rows_A != rows_B or cols_A != cols_B:
        print("the row or col of matrix A , B is unequal.")
        exit()
    else:
        for i in range(rows_A):
            for j in range(cols_A):
                matrixSum[i][j] = matrix_A[i][j] + matrix_B[i][j]




#hieu 2 ma tran
#c[i,j] = a[i,j] - b[i,j]
matrixSub = np.zeros((rows_A, cols_A))
def subAB():
    if rows_A != rows_B or cols_A != cols_B:
        print("the row or col of matrix A , B is unequal.")
        exit()
    else:      
        for i in range(rows_A):
            for j in range(cols_A):
                matrixSub[i][j] = matrix_A[i][j] - matrix_B[i][j]



# tich 2 ma tran
#c[i,j] = xichma(a[i][k] * b[k][j]) k = 1 ... cols_A
matrixMul = np.zeros((rows_A, cols_B))
def mulAB():
    if(cols_A != rows_B):
         print("the col of matrix A and col of matrix B are unequal.")
         exit()
    else:
        for i in range(rows_A):
            for j in range(cols_B):
                for k in range(rows_B):
                    matrixMul[i][j] += (matrix_A[i][k] * matrix_B[k][j])



#main function
if __name__ == '__main__':
    choice = input("Select your choice(+, -, x): ")
    if(choice == '+'):
        sumAB()
        print(matrixSum)
    elif(choice == '-'):
        subAB()
        print(matrixSub)
    elif(choice == 'x'):
        mulAB()
        print(matrixMul)
    else:
        print("Invalid")
