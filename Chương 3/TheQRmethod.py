import numpy as np
import math 

print('Find the all of eigenvalue using the QR method.')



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

row_A, col_A = 3, 3
print("ma tran A:")
print(A)
print()


#creating the matrix of Q and R
Q = np.zeros((row_A, col_A))
R = np.zeros((row_A, col_A))


eps = 0.000001
count = 0 #dem so buoc lap
#chon vector rieng ban dau 
x = np.ones(row_A)
print('chon vector rieng ban dau: ')
print(x)
print()


#___________________________________________________________________________________________



#____________________________________Progress QR method_____________________________________


# function to calculate vector length
def length(vector_a):
    len = 0
    for i in range(row_A):
        len += vector_a[i] * vector_a[i]
    len = math.sqrt(len)
    return len

#function to calculate qT*a
def result(Q, k, vector_a):
    res = 0
    for i in range(row_A):
        res += Q[i][k] * vector_a[i]
    return res
    


#step 1: creating matrix Q and R using gram-schmidt
def GramSchmidt(A):
    global Q
    global R
    #creating the vector of q and r

    for j in range(col_A):
        vector_a = np.zeros(row_A)
        
        for i in range(row_A):
            vector_a[i] = A[i][j]

        for k in range(j):
            res = result(Q, k, vector_a)
            for i in range(row_A):
                vector_a[i] -= (res * Q[i][k])
            R[k][j] = res
        print('a = ',vector_a)
        len = length(vector_a) 
        print('len = ', len)
        for i in range(row_A):      
            Q[i][j] = vector_a[i] / len
        R[j][j] = len



#step 2: A(k+1) = R(k)*Q(k)
def Matrix_A(R, Q):
    global A
    A = np.dot(R, Q)

#step #: checking if matrix A(k + 1) equal the Upper Triangular matrix, we can return
def check(A):
    max_element = eps
    for i in range (1, row_A):
        for j in range(i):
            if A[i][j] > eps:
                max_element = A[i][j]
    if max_element == eps:
        return False
    return True
    

#_________________________________________________________________________________________________



#_________________________________________________________________________________________________

#bonous find the all of private vectors of the matrix A
#tao ma tran L U
L = np.zeros((row_A, col_A))
U = np.zeros((row_A, col_A))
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


def privateVectors(A, s):
    A_shifted = A.copy()
    LU_decomposition(A_shifted)
    #Lx_ = x
    x_ = np.zeros(row_A)
    x_[0] = x[0]
    for i in range(1, row_A):
        for j in range(i):
            x[i] -= x_[j] * L[i][j]
        x_[i] = x[i]
    #Uy = x_
    y = np.zeros(row_A)
    for i in range(row_A - 1, -1, -1):
        for j in range (row_A - 1, i - 1, -1):
            if i == j:
                y[i] = x_[i] / U[i][i]
            else:
                x_[i] -= y[j] * U[i][j]
    #normalize x[row_A - 1] equal 1
    for i in range (row_A):
            x[i] = y[i] / y[row_A - 1]

    return x

#_________________________________________________________________________________________________



if __name__ == '__main__':
    cnt = 0
    ok = True
    while cnt != 80 and ok:
        print('__________________________________________________________')
        print("Loop ", cnt + 1)
        GramSchmidt(A)
        print('Q = ')
        print(Q)
        print()
        print('R = ')
        print(R)
        Matrix_A(R, Q)
        print()
        print("A = ")
        print(A)
        print('__________________________________________________________')
        check(A)
        cnt += 1

    
    #print result
    print('the all of eigenvalues of the matrix A: ', end = " ")
    for i in range(row_A):
        print(A[i][i], end = " ")
    print()

    
    for i in range(row_A):
        x = privateVectors(A, A[i][i])
        print(f'the private vector with eigenvalue = {A[i][i]} : ', x)
    