import pandas as pd

data = pd.read_csv("dataset/DiseaseAndSymptoms.csv")

rows = []

for i, row in data.iterrows():

    disease = row["Disease"]   # correct column name

    symptoms = []

    for col in data.columns[1:]:
        if pd.notna(row[col]):
            symptoms.append(str(row[col]))

    rows.append({
        "symptoms": " ".join(symptoms),
        "disease": disease
    })

df = pd.DataFrame(rows)

df.to_csv("dataset/medical_symptoms.csv", index=False)

print("Dataset Converted Successfully")