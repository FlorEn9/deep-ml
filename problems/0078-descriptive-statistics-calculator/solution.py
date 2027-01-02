import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    data=np.sort(data)
    mean=np.mean(data)
    if len(data)%2==0:
        median=(data[len(data)//2]+data[(len(data)//2)-1])/2
    else:
        median=data[len(data)//2]
    q2=median
    variance=np.var(data)
    std=np.std(data)
    q1=np.percentile(data, 25)
    q3 = np.percentile(data, 75)
    values, counts = np.unique(data, return_counts=True)
    mode = int(values[np.argmax(counts)])
    return {'mean':mean,'median':median, 'mode': mode,'variance':variance,'standard_deviation':std,'25th_percentile': q1,'50th_percentile': q2,'75th_percentile': q3,'interquartile_range': q3-q1}
    pass