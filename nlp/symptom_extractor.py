import spacy

nlp = spacy.load("en_core_web_sm")

SYMPTOMS = [
"fever","cough","headache","fatigue","vomiting",
"nausea","chills","sweating","sneezing",
"runny nose","joint pain","stomach pain"
]

def extract_symptoms(text):

    doc = nlp(text.lower())

    found = []

    for token in doc:
        for symptom in SYMPTOMS:
            if symptom in token.text:
                found.append(symptom)

    return list(set(found))