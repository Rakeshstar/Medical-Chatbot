from googletrans import Translator
import re

translator = Translator()

# -------- LANGUAGE DETECTION --------
def detect_language(text):

    text_lower = text.lower()

    if re.search('[\u0B80-\u0BFF]', text):
        return "tamil"

    tanglish_keywords = [
        "iruku","irukku","venum","illa",
        "enakku","ungalukku","ah","la"
    ]

    if any(word in text_lower for word in tanglish_keywords):
        return "tanglish"

    return "english"


# -------- TRANSLATE TO ENGLISH --------
def translate_to_english(text):
    try:
        return translator.translate(text, dest="en").text
    except:
        return text


# -------- FORMATTERS --------

def natural_medical_tanglish(disease, confidence, precaution):

    return f"""
ungalukku {disease} irukka chance irukku.

nambikkai level approx {confidence}%.

safety kaaga:
- {precaution}

serious symptoms irundha doctor ah kandippa consult pannunga.
"""


def chennai_slang_mode(disease, confidence, precaution):

    return f"""
dei bro, {disease} irukka maari theriyudhu da.

around {confidence}% chance irukku.

light ah eduthukaadha.
- {precaution}

serious aana situation na doctor kita po da 😎
"""


def professional_medical_mode(disease, confidence, precaution):

    return f"""
Based on your symptoms, the possible disease is: {disease}.

Prediction confidence: {confidence}%.

Recommended precaution:
- {precaution}

Kindly consult a medical professional for accurate diagnosis.
"""


# -------- MAIN TRANSLATE BACK --------
def translate_back(text, lang, mode="natural"):

    # extract data from model output
    disease = "unknown"
    confidence = "0"
    precaution = "consult a doctor"

    lines = text.lower().split("\n")

    for line in lines:
        if "possible disease" in line:
            disease = line.split(":")[-1].strip()
        if "confidence" in line:
            confidence = line.split(":")[-1].replace("%","").strip()
        if "consult" in line:
            precaution = line.strip()

    if lang == "english":
        return professional_medical_mode(disease, confidence, precaution)

    if lang == "tamil":
        tamil_text = professional_medical_mode(disease, confidence, precaution)
        return translator.translate(tamil_text, dest="ta").text

    if lang == "tanglish":

        if mode == "chennai":
            return chennai_slang_mode(disease, confidence, precaution)

        if mode == "professional":
            return professional_medical_mode(disease, confidence, precaution)

        return natural_medical_tanglish(disease, confidence, precaution)

    return text