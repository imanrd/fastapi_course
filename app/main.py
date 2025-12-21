from typing import List
from fastapi import FastAPI, Body, HTTPException, status
from app.data_store import costs_list, generate_new_id
from app.schemas import ExpenseResponseSchema, ExpenseCreateSchema, ExpenseUpdateSchema

app = FastAPI()


@app.get("/costs", status_code=status.HTTP_200_OK, response_model=List[ExpenseResponseSchema])
def retrieve_costs_list():
    return costs_list


@app.get("/costs/{cost_id}", status_code=status.HTTP_200_OK, response_model=ExpenseResponseSchema)
def retrieve_cost_by_id(cost_id: int):
    for item in costs_list:
        if item["id"] == cost_id:
            return item
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Cost not found"
    )


@app.post("/costs", status_code=status.HTTP_201_CREATED, response_model=ExpenseResponseSchema)
def post_new_cost(expense: ExpenseCreateSchema):
    cost_id = generate_new_id()
    new_item = {"id": cost_id, "description": expense.description, "amount": expense.amount}
    costs_list.append(new_item)
    return new_item


@app.put("/costs", status_code=status.HTTP_200_OK, response_model=ExpenseResponseSchema)
def update_cost(expense: ExpenseUpdateSchema,cost_id: int = Body()):
    for item in costs_list:
        if item["id"] == cost_id:
            if expense.description is not None:
                item["description"] = expense.description
            if expense.amount is not None:
                item["amount"] = expense.amount
            return item
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")


@app.delete("/delete/{cost_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cost(cost_id: int):
    for item in costs_list:
        if item["id"] == cost_id:
            costs_list.remove(item)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")
