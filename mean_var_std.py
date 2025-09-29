import numpy as np

def calculate(lst):
    if len(lst) != 9:
        raise ValueError("List must contain nine numbers.")

    arr = np.array(lst).reshape(3, 3)

    def tolist(x):
        return x.tolist() if isinstance(x, np.ndarray) else x

    return {
        'mean': [tolist(np.mean(arr, axis=0)), tolist(np.mean(arr, axis=1)), tolist(np.mean(arr))],
        'variance': [tolist(np.var(arr, axis=0)), tolist(np.var(arr, axis=1)), tolist(np.var(arr))],
        'standard deviation': [tolist(np.std(arr, axis=0)), tolist(np.std(arr, axis=1)), tolist(np.std(arr))],
        'max': [tolist(np.max(arr, axis=0)), tolist(np.max(arr, axis=1)), tolist(np.max(arr))],
        'min': [tolist(np.min(arr, axis=0)), tolist(np.min(arr, axis=1)), tolist(np.min(arr))],
        'sum': [tolist(np.sum(arr, axis=0)), tolist(np.sum(arr, axis=1)), tolist(np.sum(arr))]
    }
