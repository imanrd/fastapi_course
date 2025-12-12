from typing import Optional
from fastapi import FastAPI, Body, HTTPException, status
from fastapi.responses import JSONResponse, Response

app = FastAPI()

costList = [
    {"id": 1, "description": "grocery", "amount": 25.5},
    {"id": 2, "description": "rent", "amount": 30},
    {"id": 3, "description": "transfer", "amount": 15},
    {"id": 4, "description": "children registration", "amount": 6.8}
]


@app.get("/")
def retrieve_costs_list():
    return JSONResponse(
        content=costList,
        status_code=status.HTTP_200_OK
    )


@app.get("/{idNumber}")
def retrieve_cost_by_id(idNumber: int):
    for item in costList:
        if item["id"] == idNumber:
            return JSONResponse(content=item, status_code=status.HTTP_200_OK)
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Cost not found"
    )


@app.post("/newcost")
def post_new_cost(idNumber: int = Body(), description: str = Body(), amount: float = Body()):
    for item in costList:
        if item["id"] == idNumber:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Cost with ID {idNumber} already exists"
            )
    new_item = {"id": idNumber, "description": description, "amount": amount}
    costList.append(new_item)
    return JSONResponse(content=new_item, status_code=status.HTTP_201_CREATED)


@app.put("/editcost")
def update_cost(idNumber: int = Body(), description: Optional[str] = Body(None), amount: Optional[float] = Body(None)):
    for item in costList:
        if item["id"] == idNumber:
            if description is not None:
                item["description"] = description
            if amount is not None:
                item["amount"] = amount
            return JSONResponse(content={"message": f"Cost with ID {idNumber} updated successfully"},
                                status_code=status.HTTP_200_OK)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")


@app.delete("/delete/{idNumber}")
def post_new_cost(idNumber: int):
    for item in costList:
        if item["id"] == idNumber:
            costList.remove(item)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cost not found")
