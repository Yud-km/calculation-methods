import numpy as np

print('Find the largest eigenvalue using the inverse power method.')



#___________________________________KHOI TAO_______________________________________________
'''
#khoi tao ma tran vuong 
row_A = int(input("Enter the number of row of the matrix: "))
col_A = int(input("Enter the number of col of the matrix: "))
if(row_A != col_A):
    print("This is not a square matrix.")
    exit()


A = np.zeros((row_A, col_A))
for i in range(row_A):
    for j in range(col_A):
        element = float(input(f'Enter the element A[{i}][{j}]:'))
       # element = random.randint(1, 10)
        A[i][j] = (float)(element)
'''
A = [[2,1,2],
     [1,1,3],
     [1,1,1]]

row_A , col_A = 3, 3
print("ma tran A:")
print(A)
print()


L = np.zeros((row_A, col_A))
U = np.zeros((row_A, col_A))


eps = 0.0001
count = 0 #dem so buoc lap
#chon vector rieng ban dau 
x = np.zeros(row_A)
x[1] = 1

print('chon vector rieng ban dau: ')
print(x)
print()


#___________________________________________________________________________________________


#________________________________Inverse Power Method_______________________________________



#tao ma tran L U
def LU_decomposition(A):
    global L
    global U
    for i in range(row_A):
 
        # Upper Triangular
        for k in range(i, row_A):
 
            # Summation of L(i, j) * U(j, k)
            sum = 0
            for j in range(i):
                sum += (L[i][j] * U[j][k])
 
            # Evaluating U(i, k)
            U[i][k] = A[i][k] - sum
 
        # Lower Triangular
        for k in range(i, row_A):
            if (i == k):
                L[i][i] = 1  # Diagonal as 1
            else:
 
                # Summation of L(k, j) * U(j, i)
                sum = 0
                for j in range(i):
                    sum += (L[k][j] * U[j][i])
 
                # Evaluating L(k, i)
                L[k][i] = ((A[k][i] - sum) / U[i][i])

LU_decomposition(A)
print('L = ')
print(L)
print('U = ')
print(U)   



#giai xuoi Lx_ = x
def slove(L, x):
    x_ = np.zeros(row_A)
    x_[0] = x[0]
    for i in range(1, row_A):
        for j in range(i):
            x[i] -= x_[j] * L[i][j]
        x_[i] = x[i]

    return x_



#giai nguoc Uy = x_
def reversallySlove(U, x_):
    y = np.zeros(row_A)
    for i in range(row_A - 1, -1, -1):
        for j in range (row_A - 1, i - 1, -1):
            if i == j:
                y[i] = x_[i] / U[i][i]
            else:
                x_[i] -= y[j] * U[i][j]

    return y



def inversePowerMethod():
    lambda_cur, lambda_next = 0 , 0
    error = 1

    while error > eps:
        #giai xuoi Lx_ = x
        x_ = slove(L, x)

        #giai nguoc Uy = x_
        y = reversallySlove(U, x_)

        #chuan hoa x1 = 1
        lambda_next = y[0]
        for i in range (row_A):
            x[i] = y[i] / y[0]


        error = abs(lambda_next - lambda_cur)
        lambda_cur = lambda_next


    print('the smallest eigenvalues of the matrix A(according to absolute value): ', end = " ")
    print(1 / lambda_cur)
    print('the private vector with eigenvalue = ', x)




if __name__ == '__main__':
    inversePowerMethod()
