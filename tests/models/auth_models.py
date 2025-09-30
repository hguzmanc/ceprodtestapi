"""
Modelos Pydantic para endpoints de autenticación.
"""
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field, validator
from datetime import datetime, timedelta
from .base_models import APIError


class LoginRequest(BaseModel):
    """
    Modelo para la petición de login.
    """
    username: str = Field(..., min_length=1, max_length=100, description="Nombre de usuario")
    password: str = Field(..., min_length=1, max_length=255, description="Contraseña")
    remember_me: Optional[bool] = Field(False, description="Recordar sesión")
    
    @validator('username')
    def validate_username(cls, v):
        """Validar formato del username."""
        if not v or v.isspace():
            raise ValueError('El username no puede estar vacío')
        return v.strip()
    
    @validator('password')
    def validate_password(cls, v):
        """Validar formato de la contraseña."""
        if not v or v.isspace():
            raise ValueError('La contraseña no puede estar vacía')
        return v
    
    class Config:
        validate_assignment = True
        extra = "forbid"
        json_schema_extra = {
            "example": {
                "username": "ceprod",
                "password": "CeprodAdmin2025",
                "remember_me": False
            }
        }


class UserInfo(BaseModel):
    """
    Información del usuario autenticado.
    """
    id: int = Field(..., description="ID del usuario")
    username: str = Field(..., description="Nombre de usuario")
    email: Optional[str] = Field(None, description="Email del usuario")
    full_name: Optional[str] = Field(None, description="Nombre completo")
    roles: list[str] = Field(default_factory=list, description="Roles del usuario")
    permissions: list[str] = Field(default_factory=list, description="Permisos del usuario")
    is_active: bool = Field(True, description="Indica si el usuario está activo")
    last_login: Optional[datetime] = Field(None, description="Último login")
    
    class Config:
        validate_assignment = True
        extra = "forbid"


class LoginResponse(BaseModel):
    """
    Modelo para la respuesta exitosa de login.
    """
    accessToken: str = Field(..., min_length=1, description="Token de acceso")
    token_type: Optional[str] = Field(None, description="Tipo de token")
    expires_in: Optional[int] = Field(None, description="Tiempo de expiración en segundos")
    refreshToken: Optional[str] = Field(None, description="Token de refresh")
    expirationTime: Optional[str] = Field(None, description="Tiempo de expiración ISO")
    user: Optional[UserInfo] = Field(None, description="Información del usuario")
    
    @validator('accessToken')
    def validate_access_token(cls, v):
        """Validar que el token no esté vacío."""
        if not v or v.isspace():
            raise ValueError('El access token no puede estar vacío')
        return v
    
    @validator('token_type')
    def validate_token_type(cls, v):
        """Validar tipo de token."""
        if v.lower() not in ['bearer', 'jwt']:
            raise ValueError('Tipo de token no válido')
        return v.title()
    
    class Config:
        validate_assignment = True
        extra = "forbid"
        json_schema_extra = {
            "example": {
                "accessToken": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "Bearer",
                "expires_in": 3600,
                "refreshToken": "refresh_token_here",
                "expirationTime": "2024-01-15T10:30:00Z",
                "user": {
                    "id": 1,
                    "username": "ceprod",
                    "email": "ceprod@farmacorp.com",
                    "full_name": "Usuario Ceprod",
                    "roles": ["admin"],
                    "permissions": ["read", "write"],
                    "is_active": True
                }
            }
        }


class AuthErrorResponse(BaseModel):
    """
    Modelo para errores de autenticación.
    """
    error: str = Field(..., description="Tipo de error")
    message: str = Field(..., description="Mensaje de error")
    error_code: Optional[str] = Field(None, description="Código de error específico")
    timestamp: Optional[datetime] = Field(default_factory=datetime.now, description="Timestamp del error")
    
    class Config:
        validate_assignment = True
        extra = "forbid"
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
        json_schema_extra = {
            "examples": [
                {
                    "error": "InvalidCredentials",
                    "message": "Credenciales inválidas",
                    "error_code": "AUTH_001",
                    "timestamp": "2024-01-15T10:30:00Z"
                },
                {
                    "error": "ValidationError",
                    "message": "Error de validación en los campos",
                    "error_code": "VALID_001",
                    "timestamp": "2024-01-15T10:30:00Z"
                }
            ]
        }


class RefreshTokenRequest(BaseModel):
    """
    Modelo para la petición de refresh token.
    """
    refresh_token: str = Field(..., min_length=1, description="Token de refresh")
    
    class Config:
        validate_assignment = True
        extra = "forbid"


class LogoutRequest(BaseModel):
    """
    Modelo para la petición de logout.
    """
    token: Optional[str] = Field(None, description="Token a invalidar")
    
    class Config:
        validate_assignment = True
        extra = "forbid"
