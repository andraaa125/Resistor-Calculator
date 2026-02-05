from fastapi import FastAPI
from models import DIGIT_COLORS, MULTIPLIERS, TOLERANCES, ResistorInput, ResistorOutput

app = FastAPI(title="Resistor Calculator API", version="1.0")


@app.post("/resistor/4band", response_model=ResistorOutput)
def calc_4band(data: ResistorInput) -> ResistorOutput:
    d1 = DIGIT_COLORS[data.band1]
    d2 = DIGIT_COLORS[data.band2]
    multiplier = MULTIPLIERS[data.band3]
    tol_percent = TOLERANCES[data.tolerance]

    base_value = (d1 * 10 + d2) * multiplier
    min_value = base_value * (1 - tol_percent / 100)
    max_value = base_value * (1 + tol_percent / 100)

    return ResistorOutput(
        value_ohms=float(base_value),
        tolerance_percent=float(tol_percent),
        min_ohms=float(min_value),
        max_ohms=float(max_value),
    )
