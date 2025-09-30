"""
Modelos Pydantic para endpoints de Business Units.
"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, validator
from datetime import datetime
from .base_models import PaginationInfo


class BusinessUnit(BaseModel):
    """
    Modelo para una unidad de negocio.
    """
    id: int = Field(..., ge=1, description="ID único de la unidad de negocio")
    name: str = Field(..., min_length=1, max_length=255, description="Nombre de la unidad de negocio")
    code: Optional[str] = Field(None, max_length=50, description="Código único de la unidad")
    description: Optional[str] = Field(None, max_length=1000, description="Descripción de la unidad")
    is_active: Optional[bool] = Field(True, description="Indica si la unidad está activa")
    created_at: Optional[datetime] = Field(None, description="Fecha de creación")
    updated_at: Optional[datetime] = Field(None, description="Fecha de última actualización")
    
    @validator('name')
    def validate_name(cls, v):
        """Validar que el nombre no esté vacío."""
        if not v or v.isspace():
            raise ValueError('El nombre de la unidad de negocio no puede estar vacío')
        return v.strip()
    
    @validator('code')
    def validate_code(cls, v):
        """Validar formato del código."""
        if v is not None:
            v = v.strip().upper()
            if not v:
                return None
        return v
    
    class Config:
        validate_assignment = True
        extra = "forbid"
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Amarket",
                "code": "AMKT",
                "description": "Unidad de negocio Amarket",
                "is_active": True,
                "created_at": "2024-01-15T10:30:00Z",
                "updated_at": "2024-01-15T10:30:00Z"
            }
        }


class BusinessUnitsResponse(BaseModel):
    """
    Modelo para la respuesta de la lista de business units.
    """
    bussinesUnits: List[BusinessUnit] = Field(..., description="Lista de unidades de negocio")
    
    @validator('bussinesUnits')
    def validate_business_units(cls, v):
        """Validar que la lista no sea None."""
        if v is None:
            return []
        return v
    
    class Config:
        validate_assignment = True
        extra = "forbid"
        json_schema_extra = {
            "example": {
                "bussinesUnits": [
                    {
                        "id": 1,
                        "name": "Amarket",
                        "code": "AMKT",
                        "description": "Unidad de negocio Amarket",
                        "is_active": True
                    },
                    {
                        "id": 2,
                        "name": "Brands",
                        "code": "BRND",
                        "description": "Unidad de negocio Brands",
                        "is_active": True
                    }
                ]
            }
        }


class BusinessUnitRequest(BaseModel):
    """
    Modelo para crear o actualizar una unidad de negocio.
    """
    name: str = Field(..., min_length=1, max_length=255, description="Nombre de la unidad de negocio")
    code: Optional[str] = Field(None, max_length=50, description="Código único de la unidad")
    description: Optional[str] = Field(None, max_length=1000, description="Descripción de la unidad")
    is_active: Optional[bool] = Field(True, description="Indica si la unidad está activa")
    
    @validator('name')
    def validate_name(cls, v):
        """Validar que el nombre no esté vacío."""
        if not v or v.isspace():
            raise ValueError('El nombre de la unidad de negocio no puede estar vacío')
        return v.strip()
    
    @validator('code')
    def validate_code(cls, v):
        """Validar formato del código."""
        if v is not None:
            v = v.strip().upper()
            if not v:
                return None
        return v
    
    class Config:
        validate_assignment = True
        extra = "forbid"
        json_schema_extra = {
            "example": {
                "name": "Nueva Unidad",
                "code": "NEWU",
                "description": "Descripción de la nueva unidad",
                "is_active": True
            }
        }


class BusinessUnitDetailResponse(BaseModel):
    """
    Modelo para la respuesta detallada de una unidad de negocio.
    """
    id: int = Field(..., ge=1, description="ID único de la unidad de negocio")
    name: str = Field(..., description="Nombre de la unidad de negocio")
    code: Optional[str] = Field(None, description="Código único de la unidad")
    description: Optional[str] = Field(None, description="Descripción de la unidad")
    is_active: bool = Field(..., description="Indica si la unidad está activa")
    created_at: datetime = Field(..., description="Fecha de creación")
    updated_at: Optional[datetime] = Field(None, description="Fecha de última actualización")
    created_by: Optional[str] = Field(None, description="Usuario que creó la unidad")
    updated_by: Optional[str] = Field(None, description="Usuario que actualizó la unidad")
    
    class Config:
        validate_assignment = True
        extra = "forbid"


class BusinessUnitsPaginatedResponse(BaseModel):
    """
    Modelo para respuesta paginada de business units.
    """
    bussinesUnits: List[BusinessUnit] = Field(..., description="Lista de unidades de negocio")
    pagination: PaginationInfo = Field(..., description="Información de paginación")
    
    class Config:
        validate_assignment = True
        extra = "forbid"


class BusinessUnitSearchRequest(BaseModel):
    """
    Modelo para búsqueda de business units.
    """
    query: Optional[str] = Field(None, max_length=255, description="Término de búsqueda")
    is_active: Optional[bool] = Field(None, description="Filtrar por estado activo")
    page: Optional[int] = Field(1, ge=1, description="Número de página")
    page_size: Optional[int] = Field(10, ge=1, le=100, description="Tamaño de página")
    
    class Config:
        validate_assignment = True
        extra = "forbid"
