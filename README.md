# Employee Salary Analysis Project

This project analyzes employee data to identify salary trends across departments and determine the correlation between experience, performance, and pay.

### 1. Setup & Installation
Open your terminal in VS Code and run the following command to install the necessary libraries:

pip install pandas matplotlib seaborn

### 2. Running the Script
Execute the analysis script using Python:

python analysis.py


## Expected Results

When you run the script, you will get two types of output:

### 1. Console Output (Text)
The terminal will display the following calculations:

** Data loaded successfully!**

**---  ANALYSIS RESULTS ---**
**Overall Average Salary:** $85,850.00

**Average Salary by Department:**
. **Engineering:** $106,428.57
. **Sales:** $78,857.14
. **Marketing:** $70,000.00

** Success! Charts saved as 'analysis_results.png'**


### 2. Visual Output (`analysis_results.png`)
A file named `analysis_results.png` will be created. It contains three key visualizations:

1.  **Bar Chart (Avg Salary by Dept):** Shows Engineering as the highest paying department and Marketing as the lowest.
2.  **Scatter Plot (Experience vs Salary):** Shows a clear upward diagonal line, proving that salary increases as years of experience increase.
3.  **Correlation Heatmap:** A color-coded grid showing a very strong positive correlation (approx **0.98**) between Experience and Salary.


## Final Insights
- **Primary Driver:** Years of experience is the strongest predictor of salary in this dataset.
- **Department Gap:** There is a significant pay gap between technical roles (Engineering) and administrative/creative roles (Marketing).
- **Performance:** Performance scores show a positive correlation with salary, though it is less dominant than tenure (experience).


## Project Files
- `data.csv` - The raw data source.
- `analysis.py` - The Python logic.
- `analysis_results.png` - The final visual report.
- `README.md`-  This documentation.
