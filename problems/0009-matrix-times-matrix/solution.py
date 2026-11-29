def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    row_a = len(a)
    col_a = len(a[0])
    row_b = len(b)
    col_b = len(b[0])
    # print (row_a , col_a, row_b, col_b)

    c = []

    if col_a != row_b:
        return -1

    for i in range (0, row_a):
        sub_list = []
        for j in range (0, col_b):
            sum = 0
            for k in range(0, col_a):
                sum += (a[i][k] * b[k][j])
            
            sub_list.append(sum)
        c.append(sub_list)
            



    return c