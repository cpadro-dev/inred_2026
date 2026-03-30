import pandas as pd
import pingouin as pg

# Create DataFrames
exam1 = pd.read_csv('data/Examen_Parcial_1_Combined.csv')
exam2 = pd.read_csv('data/Examen_Parcial_2_Combined.csv')

exam1 = exam1.drop(columns=[col for col in exam1.columns if 'Rub' in col])
exam2 = exam2.drop(columns=[col for col in exam2.columns if 'Rub' in col])

# Calculate ICC for each part of the exams and total
def calculate_icc_for_part(dataframe, part, exam_name):
    """
    Calculate ICC for a specific exam part (P1, P2, or Total).
    
    Parameters:
    -----------
    dataframe : pd.DataFrame
        The exam dataframe containing scored data
    part : str
        The exam part to analyze: 'P1', 'P2', or 'Total'
    exam_name : str
        Display name for the exam (e.g., 'EXAM 1')
    
    Returns:
    --------
    pd.DataFrame
        ICC calculation results
    """
    # Dynamically construct column names based on part parameter
    col_real = f'{part}_real'
    col_copilot = f'{part}_Copilot_5.4'
    
    # Reshape data for ICC calculation
    exam_part = dataframe[['ID', col_real, col_copilot]].copy()
    print(f"\n{part} Data (first few rows):")
    print(exam_part.head())
    
    # Convert to long format for ICC
    exam_part_long = exam_part.melt(id_vars=['ID'], var_name='rater', value_name='rating')
    exam_part_long['targets'] = 'student'
    
    # Calculate ICC scores
    icc_result = pg.intraclass_corr(data=exam_part_long.dropna(), targets='ID', raters='rater', ratings='rating', nan_policy='omit')
    print(f"\nICC Results for {part} Scores:")
    print(icc_result)
    
    return icc_result

# Exam 1
print("\n" + "="*60)
print("EXAM 1: Comparison (Real vs Copilot)")
print("="*60)

icc1_p1 = calculate_icc_for_part(exam1, 'P1', 'EXAM 1')
icc1_p2 = calculate_icc_for_part(exam1, 'P2', 'EXAM 1')
icc1_t = calculate_icc_for_part(exam1, 'Total', 'EXAM 1')

# Exam 2
print("\n" + "="*60)
print("EXAM 2: Comparison (Real vs Copilot)")
print("="*60)

icc2_p1 = calculate_icc_for_part(exam2, 'P1', 'EXAM 2')
icc2_p2 = calculate_icc_for_part(exam2, 'P2', 'EXAM 2')
icc2_t = calculate_icc_for_part(exam2, 'Total', 'EXAM 2')

# By Model
models = exam1['Modelo'].unique()

for model in models:
    exam1_model = exam1[exam1['Modelo'] == model]
    exam2_model = exam2[exam2['Modelo'] == model]
    
    print("\n" + "="*60)
    print(f"EXAM 1: Comparison (Real vs Copilot) - MODEL {model}")
    print("="*60)

    icc1_p1 = calculate_icc_for_part(exam1_model, 'P1', f'EXAM 1 MODEL {model}')
    icc1_p2 = calculate_icc_for_part(exam1_model, 'P2', f'EXAM 1 MODEL {model}')
    icc1_t = calculate_icc_for_part(exam1_model, 'Total', f'EXAM 1 MODEL {model}')

    print("\n" + "="*60)
    print(f"EXAM 2: Comparison (Real vs Copilot) - MODEL {model}")
    print("="*60)

    icc2_p1 = calculate_icc_for_part(exam2_model, 'P1', f'EXAM 2 MODEL {model}')
    icc2_p2 = calculate_icc_for_part(exam2_model, 'P2', f'EXAM 2 MODEL {model}')
    icc2_t = calculate_icc_for_part(exam2_model, 'Total', f'EXAM 2 MODEL {model}')

