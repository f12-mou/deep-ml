import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    
    X = np.array(X)
    # print(X)
    Y = np.array([y])
    Y = np.transpose(Y)
    # print(Y)

    

    theta = np.linalg.pinv(np.matmul(np.transpose(X), X))
    theta = np.matmul(theta, X.T)
    theta = np.matmul(theta, Y)
    theta = np.round(theta, 4)
    theta = theta.T
    


    return theta.flatten().tolist()