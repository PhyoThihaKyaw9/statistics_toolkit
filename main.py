
from pathlib import Path

from statistics_toolkit import (
    calculate_mean,
    calculate_median,
    calculate_variance,
    calculate_z_score,
    load_csv,
    probability_below,
)

# Find CSV file
file_path = Path(__file__).parent / "students.csv"

# Load CSV data
students = load_csv(file_path)

# Extract scores and convert to numbers
scores = [float(student["score"]) for student in students]

# Calculate statistics
mean = calculate_mean(scores)
median = calculate_median(scores)
variance = calculate_variance(scores)

# Calculate Z-score and probability for score 90
z_score = calculate_z_score(90, mean, variance ** 0.5)

probability = probability_below(90, mean, variance ** 0.5)


# Display results
print("Students:", students)
print("Scores:", scores)

print("\nStatistics Summary")
print("Mean:", mean)
print("Median:", median)
print("Variance:", variance)

print("\nNormal Distribution")
print("Z-score for 90:", z_score)
print("Probability below 90:", probability)
print("Percentage:", probability * 100, "%")
