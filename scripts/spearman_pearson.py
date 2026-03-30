import pandas as pd
from scipy.stats import pearsonr, spearmanr

# Load the CSV files
exam1 = pd.read_csv('data/Examen_Parcial_1_Combined.csv')
exam2 = pd.read_csv('data/Examen_Parcial_2_Combined.csv')

def print_correlations(data, exam_name, by_model=False):
    """Calculate and print both Pearson and Spearman correlations"""
    print(f"\n{'='*70}")
    print(f"{exam_name}")
    print(f"{'='*70}")
    
    comparisons = [
        ('P1_real', 'P1_Copilot_5.4', 'P1: Real vs Copilot'),
        ('P1_real', 'P1_Copilot_5.4_Rub', 'P1: Real vs Copilot (with Rubric)'),
        ('P2_real', 'P2_Copilot_5.4', 'P2: Real vs Copilot'),
        ('P2_real', 'P2_Copilot_5.4_Rub', 'P2: Real vs Copilot (with Rubric)'),
        ('Total_real', 'Total_Copilot_5.4', 'Total: Real vs Copilot'),
        ('Total_real', 'Total_Copilot_5.4_Rub', 'Total: Real vs Copilot (with Rubric)'),
    ]
    
    for col1, col2, label in comparisons:
        # Remove NaN values for this comparison
        valid_data = data[[col1, col2]].dropna()
        
        if len(valid_data) < 2:
            print(f"\n{label}: Insufficient data (n={len(valid_data)})")
            continue
        
        # Pearson correlation
        pearson_corr, pearson_pval = pearsonr(valid_data[col1], valid_data[col2])
        
        # Spearman correlation
        spearman_corr, spearman_pval = spearmanr(valid_data[col1], valid_data[col2])
        
        print(f"\n{label} (n={len(valid_data)}):")
        print(f"  Pearson:  r = {pearson_corr:7.4f}, p-value = {pearson_pval:.4f}")
        print(f"  Spearman: ρ = {spearman_corr:7.4f}, p-value = {spearman_pval:.4f}")

# Print correlations for both exams
print_correlations(exam1, "EXAM 1 (Examen_Parcial_1_Combined)")
print_correlations(exam2, "EXAM 2 (Examen_Parcial_2_Combined)")

print(f"\n{'='*70}\n")

# By model

print("\n" + "="*70)
print("BY MODEL BREAKDOWN")
print("="*70)

models_exam1 = sorted(exam1['Modelo'].unique())
models_exam2 = sorted(exam2['Modelo'].unique())

for model in models_exam1:
    exam1_model = exam1[exam1['Modelo'] == model]
    print_correlations(exam1_model, f"EXAM 1 - Model {model}")

for model in models_exam2:
    exam2_model = exam2[exam2['Modelo'] == model]
    print_correlations(exam2_model, f"EXAM 2 - Model {model}")

print(f"\n{'='*70}\n")