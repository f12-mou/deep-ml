def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    num_features = len(vectors)
    num_obs = len(vectors[0])
    # print(num_features, num_obs)

    avg_list = [0] * num_features

    for i in range(num_features):
        for j in range(num_obs):
            avg_list[i] += vectors[i][j]
        avg_list[i] = avg_list[i] / num_obs
    
    cov_matrix = [[0]*num_features for _ in range(num_features)]

    for i in range(num_features):
        for j in range(num_features):
            if (i==j) and cov_matrix[i][i]!=0:
                continue
            for k in range(num_obs):
                cov_matrix[i][j] += ((vectors[i][k]-avg_list[i])*(vectors[j][k]-avg_list[j]))
            cov_matrix[i][j] /= (num_obs-1) 

    return cov_matrix

    