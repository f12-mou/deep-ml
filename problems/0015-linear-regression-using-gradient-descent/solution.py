import numpy as np

def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
    """
    Perform linear regression using gradient descent.

    Args:
        X: Feature matrix of shape (m, n) where first column is all ones (for intercept)
        y: Target vector of shape (m,)
        alpha: Learning rate
        iterations: Number of gradient descent iterations
    
    Returns:
        Learned weights as a 1D array of shape (n,)
    """
    n, d = X.shape
    y = y.reshape(-1, 1)  # Ensure y is a column vector
    theta = np.zeros((d, 1))  # Initialize weights to zeros

    for i in range(iterations):
        # calculating the predictions, h.  
        h = np.matmul (X, theta)
        error = h - y
        #print(error.shape)

        for j in range(d):
            curr_theta = theta[j][0]
            curr_x = X[:, [j]]
            minus_term = alpha * (1/n) * np.sum (np.multiply(error, curr_x))
            theta[j][0] = theta[j][0] - minus_term
        
        #print(theta)


    # Your code here: implement gradient descent

    return theta.flatten()

