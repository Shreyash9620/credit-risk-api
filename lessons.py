from fastapi import FastAPI, HTTPException
# I define the expected data as a Pydantic model. 
# FastAPI checks every request against it and returns a 422 for bad input, before my code runs.
from pydantic import BaseModel, Field 
# purpose: str would accept anything, even "banana". Literal allows only the values you list.
from typing import Literal

# create the application
app = FastAPI(title = "my first API")

@app.get('/')
def home():
    return {"message":"hello"}

# when a GET request comes to /health, run the function below
@app.get('/health')
def health():
    return {"status":"ok"}

@app.get("/about")
def about():
    return {"name":"s", "course":"learning course"}


customers = {
    1: {"name":"Asha", "age":29, "limit":50000, "pan_last4":1234},
    2: {"name":"Ravi", "age":41, "limit":120000, "pan_last4": 5678},
    3: {"name":"Meera", "age":35, "limit":80000, "pan_last4": 9012}
}

class CustomerOut(BaseModel):
    name:str
    age:int
    limit:float

@app.get("/customers/{customer_id}", response_model = CustomerOut)
def get_customer(customer_id:int):
    if customer_id not in customers:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customers[customer_id]

@app.get("/customers", response_model=list[CustomerOut])
def list_customers(min_age: int = 0, limit: int = 10, max_limit: int = 10000000):
    result = [
        c for c in customers.values()
        if c["age"] >= min_age and c['limit']<=max_limit
    ]
    return result[:limit]


class LoanApplication(BaseModel):
    name: str
    age: int = Field(ge=18, le=100)
    income: float = Field(gt=0)
    loan_amount: float = Field(gt=0)
    employment_years: float = 0
    employment_type: Literal["salaried", "self_employed"]
    purpose: Literal["home", "car", "personal"]

@app.post("/apply")
def apply(app_data: LoanApplication):
    ratio = app_data.loan_amount/ app_data.income
    if ratio>10:
        raise HTTPException(status_code=400, detail="Loan amount cannot be more than 10 times income")
    return {
        "name":app_data.name, 
        "loan_to_income": round(ratio, 2), 
        "flag": "high" if ratio>4 else "normal", 
        "purpose":app_data.purpose
    }
