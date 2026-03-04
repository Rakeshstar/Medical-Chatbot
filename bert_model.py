import pickle
import numpy as np

class DiseasePredictor:

    def __init__(self):
        self.model = pickle.load(open("model/bert_disease_model.pkl", "rb"))
        self.vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))
        self.encoder = pickle.load(open("model/encoder.pkl", "rb"))

    def predict(self, text):

        vec = self.vectorizer.transform([text])
        pred = self.model.predict(vec)
        prob = self.model.predict_proba(vec)

        disease = self.encoder.inverse_transform(pred)[0]
        probability = np.max(prob) * 100

        return disease, probability