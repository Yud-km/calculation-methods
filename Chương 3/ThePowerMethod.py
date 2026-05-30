import numpy as np

print('Find the largest eigenvalue using the power method.')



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


eps = 0.0001
count = 0 #dem so buoc lap
#chon vector rieng ban dau 
x = np.ones((row_A, 1))
print('chon vector rieng ban dau: ')
print(x)
print()


#___________________________________________________________________________________________




#___________________________________The Power Method_________________________________________


def powerMethod(A, x):
    error = 1
    lambda_cur = 0
    lambda_next = 0
    while error > eps:
        x = np.dot(A, x)
        #chon vector cuoi lam chuan 
        lambda_next = x[row_A - 1].copy()
        for i in range(row_A):
            x[i] = x[i] / x[row_A - 1]
        
        error = abs(lambda_next - lambda_cur)
        lambda_cur = lambda_next

    #in ket qua 
    print('the largest eigenvalues of the matrix A: ', end = " ")
    print(lambda_cur)
    print('the private vector with eigenvalue = ')





if __name__ == '__main__':
    powerMethod(A, x)