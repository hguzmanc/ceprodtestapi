"""
Modelos Pydantic para endpoints de Categorías.
"""
from typing import List
from pydantic import BaseModel, Field

class Category(BaseModel):
    id: int = Field(..., ge=1, description="ID único de la categoría")
    name: str = Field(..., min_length=1, max_length=255, description="Nombre de la categoría")

    class Config:
        validate_assignment = True
        extra = "forbid"
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Categoria ejemplo"
            }
        }

class CategoriesResponse(BaseModel):
    categories: List[Category]

    class Config:
        validate_assignment = True
        extra = "forbid"
        json_schema_extra = {
            "example": {
                "categories": [
                    {"id": 1, "name": "Categoria ejemplo"},
                    {"id": 2, "name": "Otra categoria"}
                ]
            }
        }
