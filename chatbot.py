from bert_model import DiseasePredictor
from precautions import get_precautions

predictor = DiseasePredictor()

def get_response(user_text):

    disease, prob = predictor.predict(user_text)

    precautions = get_precautions(disease)

    response = f"""
Possible Disease: {disease}

Confidence: {prob:.2f}%

Precautions:
"""

    for p in precautions:
        response += f"\n- {p}"

    return response