from pydantic import BaseModel, Field, field_validator
from typing import Union, Optional


class ExpenseSchema(BaseModel):

    description: str = Field(...)
    amount: Union[float, int] = Field(..., gt=0)


class ExpenseResponseSchema(ExpenseSchema):
    id: int


class ExpenseUpdateSchema(BaseModel):
    description: Optional[str] = None
    amount: Optional[Union[float, int]] = Field(None, gt=0)
    @field_validator('description')
    @classmethod
    def description_must_at_least_have_three_letters(cls, v: str):
        if v is None:
            return v
        if len(v) < 3:
            raise ValueError('description must at least contain 3 characters')
        if not v.isalpha():
            raise ValueError('description must contain only alphabetical characters')
        return v


class ExpenseCreateSchema(ExpenseSchema):
    @field_validator('description')
    @classmethod
    def description_must_at_least_have_three_letters(cls, v: str):
        if len(v) < 3:
            raise ValueError('description must at least contain 3 characters')
        if not v.isalpha():
            raise ValueError('description must contain only alphabetical characters')
        return v

