precautions = {

    "Flu":[
        "Take rest",
        "Drink warm fluids",
        "Paracetamol if fever",
        "Consult doctor if severe"
    ],

    "Cold":[
        "Drink hot water",
        "Take steam",
        "Vitamin C",
        "Rest well"
    ],

    "Migraine":[
        "Avoid bright lights",
        "Sleep properly",
        "Reduce stress"
    ]
}

def get_precautions(disease):

    return precautions.get(disease, ["Consult a doctor"])