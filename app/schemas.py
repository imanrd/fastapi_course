from pydantic import BaseModel, Field
from typing import Union, Optional


class ExpenseSchema(BaseModel):

    description: str = Field(...)
    amount: Union[float, int] = Field(..., gt=0)


class ExpenseResponseSchema(ExpenseSchema):
    id: int


class ExpenseUpdateSchema(ExpenseSchema):
    description: Optional[str] = None
    amount: Optional[Union[float, int]] = None


class ExpenseCreateSchema(ExpenseSchema):
    pass
