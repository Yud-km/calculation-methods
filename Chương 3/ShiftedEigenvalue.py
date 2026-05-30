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

print("ma tran A:")
print(A)
print()
'''

A = [[2, 1, 2],
     [1, 1, 3],
     [1, 1, 1]]
print('A = ')
print(A)
print()
size = len(A)

eps = 0.0001
count = 0 #dem so buoc lap
#chon vector rieng ban dau 
x = np.ones(size)

print('chon vector rieng ban dau: ')
print(x)
print()


# s depends on the largest/smallest eigenvalue of the matrix
s = 4.12489424 # find the smallest eigenvalue
#s = 0.6366560774860108 #find the largest eigenvalue


#___________________________________________________________________________________________




#______________________________________Progress shifting____________________________________


#Step 1: creating a shifted matrix (A_shifted = A - sI)
def Shifting():
    global A
    for i in range(size):
        A[i][i] = A[i][i] - s


#step 2: using the power method to find the largest/smallest eigenvaluedef powerMethod(A, x):
def powerMethod(A, x):
    error = 1
    lambda_cur = 0
    lambda_next = 0
    while error > eps:
        x = np.dot(A, x)
        #chon vector cuoi lam chuan 
        lambda_next = x[size - 1]
        for i in range(size):
            x[i] = x[i] / x[size - 1]
        
        error = abs(lambda_next - lambda_cur)
        lambda_cur = lambda_next

    #in ket qua 
    #lambda_cur = lambda_shifted
    #lambda = lambda_shifted + s
    print('the smallest eigenvalues of the matrix A: ', end = " ")
    print(lambda_cur + s)
    print()
    print('the private vector with eigenvalue = ', x)



if __name__ == '__main__':
    Shifting()
    powerMethod(A, x)