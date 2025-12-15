from typing import Optional
from fastapi import FastAPI, Body, HTTPException, status

app = FastAPI()

costs_list = [

]


def generate_new_id():
    if len(costs_list) == 0:
        return 1
    return max(item["id"] for item in costs_list) + 1


@app.get("/costs", status_code=status.HTTP_200_OK)
def retrieve_costs_list():
    return costs_list


@app.get("/costs/{cost_id}", status_code=status.HTTP_200_OK)
def retrieve_cost_by_id(cost_id: int):
    for item in costs_list:
        if item["id"] == cost_id:
            return item
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Cost not found"
    )


@app.post("/costs", status_code=status.HTTP_201_CREATED)
def post_new_cost(description: str = Body(), amount: float = Body()):
    cost_id = generate_new_id()
    new_item = {"id": cost_id, "description": description, "amount": amount}
    costs_list.append(new_item)
    return new_item


@app.put("/costs", status_code=status.HTTP_200_OK)
def update_cost(cost_id: int = Body(), description: Optional[str] = Body(None), amount: Optional[float] = Body(None)):
    for item in costs_list:
        if item["id"] == cost_id:
            if description is not None:
                item["description"] = description
            if amount is not None:
                item["amount"] = amount
            return item
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")


@app.delete("/delete/{cost_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cost(cost_id: int):
    for item in costs_list:
        if item["id"] == cost_id:
            costs_list.remove(item)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")
