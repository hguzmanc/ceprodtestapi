"""
Modelos base para todas las respuestas de API.
"""
from typing import Any, Dict, Optional, Generic, TypeVar
from pydantic import BaseModel, Field, validator
from datetime import datetime

T = TypeVar('T')


class BaseAPIResponse(BaseModel, Generic[T]):
    """
    Modelo base para todas las respuestas de API.
    """
    status: int = Field(..., description="Código de estado HTTP")
    message: Optional[str] = Field(None, description="Mensaje de respuesta")
    timestamp: Optional[datetime] = Field(None, description="Timestamp de la respuesta")
    
    class Config:
        """Configuración del modelo."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
        validate_assignment = True
        extra = "forbid"  # No permitir campos adicionales


class APIError(BaseModel):
    """
    Modelo para errores de API.
    """
    error: str = Field(..., description="Tipo de error")
    message: str = Field(..., description="Mensaje de error")
    details: Optional[Dict[str, Any]] = Field(None, description="Detalles adicionales del error")
    field_errors: Optional[Dict[str, list]] = Field(None, description="Errores de validación por campo")
    
    class Config:
        validate_assignment = True
        extra = "forbid"


class ValidationError(BaseModel):
    """
    Modelo para errores de validación.
    """
    field: str = Field(..., description="Campo que falló la validación")
    message: str = Field(..., description="Mensaje de error específico")
    value: Any = Field(None, description="Valor que causó el error")
    
    class Config:
        validate_assignment = True
        extra = "forbid"


class PaginationInfo(BaseModel):
    """
    Información de paginación para respuestas con múltiples elementos.
    """
    page: int = Field(..., ge=1, description="Página actual")
    page_size: int = Field(..., ge=1, le=100, description="Tamaño de página")
    total_items: int = Field(..., ge=0, description="Total de elementos")
    total_pages: int = Field(..., ge=0, description="Total de páginas")
    has_next: bool = Field(..., description="Indica si hay página siguiente")
    has_previous: bool = Field(..., description="Indica si hay página anterior")
    
    @validator('total_pages', always=True)
    def calculate_total_pages(cls, v, values):
        """Calcula automáticamente el total de páginas."""
        if 'total_items' in values and 'page_size' in values:
            total_items = values['total_items']
            page_size = values['page_size']
            if page_size > 0:
                return (total_items + page_size - 1) // page_size
        return v
    
    class Config:
        validate_assignment = True
        extra = "forbid"
