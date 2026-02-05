from pydantic import BaseModel, Field, field_validator

# constante PEP8
DIGIT_COLORS: dict[str, int] = {
    "black": 0,
    "brown": 1,
    "red": 2,
    "orange": 3,
    "yellow": 4,
    "green": 5,
    "blue": 6,
    "purple": 7,
    "grey": 8,
    "white": 0,  # exact ca în cerințe
}

MULTIPLIERS: dict[str, float] = {
    "black": 1,
    "brown": 10,
    "red": 100,
    "orange": 1_000,
    "yellow": 10_000,
    "green": 100_000,
    "blue": 1_000_000,
    "purple": 10_000_000,
    "grey": 100_000_000,
    "white": 1_000_000_000,
    "gold": 0.1,
    "silver": 0.01,
}

TOLERANCES: dict[str, float] = {
    "brown": 1.0,
    "red": 2.0,
    "green": 0.5,
    "blue": 0.25,
    "purple": 0.1,
    "grey": 0.05,
    "gold": 5.0,
    "silver": 10.0,
}


class ResistorInput(BaseModel):
    band1: str = Field(..., description="First digit color")
    band2: str = Field(..., description="Second digit color")
    band3: str = Field(..., description="Multiplier color")
    tolerance: str = Field(..., description="Tolerance color")

    @field_validator("band1", "band2")
    @classmethod
    def validate_digit_band(cls, v: str) -> str:
        v = v.strip().lower()
        if v not in DIGIT_COLORS:
            raise ValueError(f"Invalid digit color: {v}")
        return v

    @field_validator("band3")
    @classmethod
    def validate_multiplier_band(cls, v: str) -> str:
        v = v.strip().lower()
        if v not in MULTIPLIERS:
            raise ValueError(f"Invalid multiplier color: {v}")
        return v

    @field_validator("tolerance")
    @classmethod
    def validate_tolerance(cls, v: str) -> str:
        v = v.strip().lower()
        if v not in TOLERANCES:
            raise ValueError(f"Invalid tolerance color: {v}")
        return v


class ResistorOutput(BaseModel):
    value_ohms: float
    tolerance_percent: float
    min_ohms: float
    max_ohms: float
