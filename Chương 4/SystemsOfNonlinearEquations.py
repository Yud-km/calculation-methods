import numpy as np

print('Chuong trinh giai he phuong trinh tuyen tinh.')

#dieu kien dung 
eps = 1e-10


def f(x, y):
    z = x**3 + y**3 - 3*x*y
    return z

def g(x, y):
    z = x**2 + y**2 - 1
    return z

def derivative_to_xf(x, y):
    z = (f(x + eps, y) - f(x, y)) / eps
    return z

def derivative_to_yf(x, y):
    z = (f(x, y + eps)- f(x, y)) / eps
    return z

def derivative_to_xg(x, y):
    z = (g(x + eps, y) - g(x, y)) / eps
    return z

def derivative_to_yg(x, y):
    z = (g(x, y + eps) - g(x, y)) / eps
    return z


matrix_A = np.zeros((2,2))

vector_b = np.zeros(2)



#jacobi method


def Jacobi(matrix_A, vector_b):
    x_cur = np.zeros(2)
    x_next = np.zeros(2)
    R = np.zeros(2)
    error = 1
    while error > eps:
        new_error = 0
        for i in range(2):
            R[i] = vector_b[i]
            for j in range(2):
                R[i] -= matrix_A[i][j] * x_cur[j]
            x_next[i] = x_cur[i] + R[i] / matrix_A[i][i] 

            if new_error < abs(x_next[i] - x_cur[i]):
                new_error = abs(x_next[i] - x_cur[i])

            
        for i in range(2):
            x_cur[i] =x_next[i]
        
        error = new_error

    return x_cur



def slove():
    error_x, error_y, error_f, error_g = 1, 1, 1, 1
    x_cur = [0, 1] # chon cap nghiem ban dau cho he
    x_next = np.zeros(2)

    while (error_f > eps or error_g > eps) and (error_x > eps or error_y > eps):
        #B1 tao ma tran A va vector b
        matrix_A[0][0] = derivative_to_xf(x_cur[0], x_cur[1])
        matrix_A[0][1] = derivative_to_yf(x_cur[0], x_cur[1])
        matrix_A[1][0] = derivative_to_xg(x_cur[0], x_cur[1])
        matrix_A[1][1] = derivative_to_yg(x_cur[0], x_cur[1])


        vector_b[0] = -f(x_cur[0], x_cur[1])
        vector_b[1] = -g(x_cur[0], x_cur[1])


        #B2 su dung phuong phan jacobi giai he 
        delta_x = Jacobi(matrix_A, vector_b)


        #B3 tinh x_next = x_cur + delta_x
        x_next = list(map(lambda a, b: a + b , x_cur, delta_x))


        #cap nhat gia tri hoi tu
        error_f = abs(f(x_next[0], x_next[1]))
        error_g = abs(g(x_next[0], x_next[1]))
        error_x = abs(x_next[0] - x_cur[0])
        error_y = abs(x_next[1] - x_cur[1])

        x_cur = x_next.copy()


    print(x_cur)
    




if __name__ == '__main__':
    slove()