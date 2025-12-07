from typing import Optional
from fastapi import FastAPI, Body

app = FastAPI()

costList = [
    {"id": 1, "description": "grocery", "amount": 25.5},
    {"id": 2, "description": "rent", "amount": 30},
    {"id": 3, "description": "transfer", "amount": 15},
    {"id": 4, "description": "children registration", "amount": 6.8}
]


@app.get("/")
def retrieve_costs_list():
    return costList


@app.get("/{idNumber}")
def retrieve_cost_by_id(idNumber: int):
    for item in costList:
        if item["id"] == idNumber:
            return item
    return {}


@app.post("/newcost")
def post_new_cost(idNumber: int = Body(), description: str = Body(), amount: float = Body()):
    for item in costList:
        if item["id"] == idNumber:
            return {}
    new_item = {"id": idNumber, "description": description, "amount": amount}
    costList.append(new_item)
    return new_item


@app.put("/editcost")
def update_cost(idNumber: int = Body(), description: Optional[str] = Body(None), amount: Optional[float] = Body(None)):
    for item in costList:
        if item["id"] == idNumber:
            if description is not None:
                item["description"] = description
            if amount is not None:
                item["amount"] = amount
            return item
    return {}
