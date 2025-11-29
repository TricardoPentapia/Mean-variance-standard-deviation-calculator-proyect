import numpy as np

data = [0,2,3,4,5,6,7,8,9]

def calculate(data):
    if len(data) != 9:
        raise ValueError("List must contain nine numbers.")
    
    matrix = np.array(data).reshape(3,3)
    
    col_means = matrix.mean(axis=0)
    row_means = matrix.mean(axis=1)
    col_variance = matrix.var(axis=0)
    row_variance = matrix.var(axis=1)
    col_std = matrix.std(axis=0)
    row_std = matrix.std(axis=1)
    col_max = matrix.max(axis=0)
    row_max = matrix.max(axis=1)
    col_min = matrix.min(axis=0)
    row_min = matrix.min(axis=1)
    col_sum = matrix.sum(axis=0)
    row_sum = matrix.sum(axis=1)
    matrix_mean = matrix.mean()
    matrix_variance = matrix.var()
    matrix_std = matrix.std()
    matrix_max = matrix.max()
    matrix_min = matrix.min()
    matrix_sum = matrix.sum()
        
    calculation = {
        "mean": [
            col_means.tolist(),
            row_means.tolist(),
            matrix_mean
        ],
        "variance": [
            col_variance.tolist(),
            row_variance.tolist(),
            matrix_variance
        ],
        "standard deviation": [
            col_std.tolist(),
            row_std.tolist(),
            matrix_std
        ],
        "max": [
            col_max.tolist(),
            row_max.tolist(),
            matrix_max
        ],
        "min": [
            col_min.tolist(),
            row_min.tolist(),
            matrix_min
        ],
        "sum": [
            col_sum.tolist(),
            row_sum.tolist(),
            matrix_sum
        ]
    }

    return calculation

print(calculate(data))
