import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV file
df = pd.read_csv('data.csv')

# 1. Basic Data Analysis
print("--- Basic Data Analysis ---")
average_salary = df['Salary'].mean()
print(f"Average Salary: ${average_salary:.2f}")

# Group by Department and calculate average salary
dept_avg_salary = df.groupby('Department')['Salary'].mean().sort_values(ascending=False)
print("\nAverage Salary by Department:")
print(dept_avg_salary)

# 2. Visualizations
plt.figure(figsize=(15, 5))

# Bar Chart: Average Salary by Department
plt.subplot(1, 3, 1)
dept_avg_salary.plot(kind='bar', color='skyblue')
plt.title('Avg Salary by Department')
plt.ylabel('Salary')
plt.xticks(rotation=45)

# Scatter Plot: Experience vs Salary
plt.subplot(1, 3, 2)
plt.scatter(df['Experience'], df['Salary'], color='green', alpha=0.6)
plt.title('Experience vs Salary')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.grid(True, linestyle='--', alpha=0.7)

# Heatmap: Correlation between numerical columns
plt.subplot(1, 3, 3)
# Only numerical columns for correlation
numerical_df = df[['Salary', 'Experience', 'PerformanceScore']]
correlation_matrix = numerical_df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap')

plt.tight_layout()
plt.savefig('analysis_visuals.png')
print("\nVisualizations saved as 'analysis_visuals.png'")

# Summary for insights
print("\n--- Insights ---")
correlation_exp_salary = correlation_matrix.loc['Experience', 'Salary']
print(f"Correlation between Experience and Salary: {correlation_exp_salary:.2f}")
print(f"Highest paying department: {dept_avg_salary.idxmax()}")
print(f"Lowest paying department: {dept_avg_salary.idxmin()}")
