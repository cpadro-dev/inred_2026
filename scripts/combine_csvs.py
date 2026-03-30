import csv

# Column names to keep
columns_to_keep = [
    "Apellido",
    "Nombre",
    "Modelo",
    "P1_real",
    "P2_real",
    "Total",
    "P1_Copilot_5.4._Ajustado",
    "P2_Copilot_5.4_Ajustado",
    "Total_Copilot_5.4",
    "P1_Copilot_5.4_R",
    "P2_Copilot_5.4_R",
    "Total_Copilot_5.4_R"
]

input_files = [
    "/Users/chris/Desktop/inred/data/Examen_Parcial_1-Curso_2025_26 1c2.csv",
    "/Users/chris/Desktop/inred/data/Examen_Parcial_1-Curso_2025_26 INF+ADE.csv"
]

output_file = "/Users/chris/Desktop/inred/data/Examen_Parcial_1_Combined.csv"

all_rows = []

for input_file in input_files:
    with open(input_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            if any(row.get(col, '').strip() for col in columns_to_keep):
                all_rows.append(row)

with open(output_file, 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=columns_to_keep, delimiter=';')
    writer.writeheader()
    for row in all_rows:
        filtered_row = {col: row.get(col, '') for col in columns_to_keep}
        writer.writerow(filtered_row)

print(f"✓ Combined CSV created: {output_file}")
print(f"✓ Total rows written: {len(all_rows)}")
