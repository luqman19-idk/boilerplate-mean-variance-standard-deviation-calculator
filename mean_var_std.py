import numpy as np

def calculate(list):
    if len(list)!=9:
        raise ValueError("List must contain nine numbers.")

    mat = np.array(list)
    mat = mat.reshape((3,3))
    mat1 = mat.flatten()
    calculations = {
        'mean' : [
            mat.mean(axis = 0).tolist(),
            mat.mean(axis = 1).tolist(),
            mat1.mean().item()
        ],
        'variance' : [
            mat.var(axis = 0).tolist(),
            mat.var(axis = 1).tolist(),
            mat1.var().item()
        ],
        'standard deviation' : [
            mat.std(axis = 0).tolist(),
            mat.std(axis = 1).tolist(),
            mat1.std().item()
        ],
        'max' : [
            mat.max(axis = 0).tolist(),
            mat.max(axis = 1).tolist(),
            mat1.max().item()
        ],
        'min' : [
            mat.min(axis = 0).tolist(),
            mat.min(axis = 1).tolist(),
            mat1.min().item()
        ],
        'sum' : [
            mat.sum(axis = 0).tolist(),
            mat.sum(axis = 1).tolist(),
            mat1.sum().item()
        ]
    }

    return calculations