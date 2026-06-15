from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import pandas as pd
import random

app = FastAPI()

# Load dataset
df = pd.read_csv("data.csv")
df["closing_rank"] = pd.to_numeric(
    df["closing_rank"],
    errors="coerce"
)

df["opening_rank"] = pd.to_numeric(
    df["opening_rank"],
    errors="coerce"
)

# Templates
templates = Jinja2Templates(directory="templates")

# Static
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# Input schema
class StudentInput(BaseModel):

    rank: int
    category: str
    quota: str


@app.post("/predict")
async def predict(data: StudentInput):

    rank = data.rank
    category = data.category
    quota = data.quota

    possible = df[

    (df["category"].astype(str).str.upper() == category.upper()) &
    (df["quota"].astype(str).str.upper() == quota.upper())

    ]

    # If no exact match
    if len(possible) == 0:

        possible = df.copy()

    # Find nearest colleges
    possible["rank_difference"] = abs(
    possible["closing_rank"] - rank
    )

    possible = possible.sort_values(
    by="rank_difference"
    )

    possible = possible.head(5)

   

    predicted_college = possible.iloc[0]["institute_short"]

    predicted_branch = possible.iloc[0]["program_name"]

    opening_rank = int(possible.iloc[0]["opening_rank"])

    closing_rank = int(possible.iloc[0]["closing_rank"])

    available_colleges = (
        possible["institute_short"]
        .unique()
        .tolist()
    )

    if rank <= opening_rank:
        chance = "HIGH"

    elif rank <= closing_rank:
        chance = "MEDIUM"

    else:
        chance = "LOW"

    return {

        "college": predicted_college,

        "branch": predicted_branch,

        "chance": chance,

        "opening_rank": opening_rank,

        "closing_rank": closing_rank,

        "cutoff": f"{opening_rank} - {closing_rank}",

        "available_colleges": available_colleges

    }