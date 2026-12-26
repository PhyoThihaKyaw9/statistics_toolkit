
from statistics import NormalDist


def calculate_z_score(x, mean, std):
    if std <= 0:
        raise ValueError("Standard deviation must be positive.")

    return (x - mean) / std


def probability_below(x, mean, std):
    if std <= 0:
        raise ValueError("Standard deviation must be positive.")

    normal = NormalDist(mu=mean, sigma=std)

    return normal.cdf(x)


def probability_above(x, mean, std):
    if std <= 0:
        raise ValueError("Standard deviation must be positive.")

    normal = NormalDist(mu=mean, sigma=std)

    return 1 - normal.cdf(x)


def probability_between(lower, upper, mean, std):
    if std <= 0:
        raise ValueError("Standard deviation must be positive.")

    if lower > upper:
        raise ValueError("Lower bound cannot exceed upper bound.")

    normal = NormalDist(mu=mean, sigma=std)

    return normal.cdf(upper) - normal.cdf(lower)
