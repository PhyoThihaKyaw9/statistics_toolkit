def calculate_mean(data):
    if len(data) == 0:
        raise ValueError("Dataset cannot be empty.")

    return sum(data) / len(data)


def calculate_median(data):
    if len(data) == 0:
        raise ValueError("Dataset cannot be empty.")

    sorted_data = sorted(data)
    n = len(sorted_data)
    middle = n // 2

    if n % 2 == 1:
        return sorted_data[middle]

    return (sorted_data[middle - 1] + sorted_data[middle]) / 2

def calculate_variance(data):
    if len(data) ==0:
        raise ValueError("Dataset cannot be empty.")  
    
    mean = calculate_mean(data)
    
    squared_diff = []
    
    for value in data:
        difference= value - mean
        squared_diff.append(difference ** 2)
        
    return sum(squared_diff) / len(data)