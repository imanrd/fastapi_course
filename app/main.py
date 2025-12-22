from typing import List
from fastapi import FastAPI, Body, HTTPException, status
from app.store import CostStore
from app.schemas import ExpenseResponseSchema, ExpenseCreateSchema, ExpenseUpdateSchema

app = FastAPI()

store = CostStore()


@app.get("/costs", status_code=status.HTTP_200_OK, response_model=List[ExpenseResponseSchema])
def retrieve_costs_list():
    return store.get_all()


@app.get("/costs/{cost_id}", status_code=status.HTTP_200_OK, response_model=ExpenseResponseSchema)
def retrieve_cost_by_id(cost_id: int):
    item = store.find(cost_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cost not found"
        )
    return item


@app.post("/costs", status_code=status.HTTP_201_CREATED, response_model=ExpenseResponseSchema)
def post_new_cost(expense: ExpenseCreateSchema):
    item_dict = expense.model_dump()
    item = store.add(item_dict)
    return item


@app.put("/costs/{cost_id}", status_code=status.HTTP_200_OK, response_model=ExpenseResponseSchema)
def update_cost(cost_id: int, expense: ExpenseUpdateSchema):
    item = store.update(cost_id, expense.model_dump())
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")
    return item


@app.delete("/delete/{cost_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cost(cost_id: int):
    if not store.delete(cost_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")
    return
