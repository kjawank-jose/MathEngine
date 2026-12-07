# MathEngine — Developed by BoxStone
# Technical namespace: kjwank
# © 2026 BoxStone. Todos los derechos reservados.
# Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
# Consultar el archivo LICENSE en la raíz del repositorio.

"""
Configuración centralizada del backend de MathEngine.

Carga variables de entorno desde un archivo .env (si existe) y expone
un objeto `settings` con los valores de configuración del sistema.

Conforme a ME-007 sección 3.2 y ME-008 sección 5.1.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Configuración de la aplicación.

    Los valores pueden sobrescribirse mediante variables de entorno
    o mediante un archivo .env en la raíz de `backend/`.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # ------------------------------------------------------------------
    # Aplicación
    # ------------------------------------------------------------------
    app_name: str = "MathEngine API"
    app_version: str = "1.0.0"
    api_prefix: str = "/api/v1"
    debug: bool = False

    # ------------------------------------------------------------------
    # CORS — conforme a ME-009 sección 11 y ME-013 sección 8
    # ------------------------------------------------------------------
    allowed_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ]

    # ------------------------------------------------------------------
    # Límites de recursos — conforme a ME-010 sección 7
    # ------------------------------------------------------------------
    default_timeout_seconds: int = 10
    complex_timeout_seconds: int = 30
    max_expression_length: int = 10000
    max_variables: int = 20


settings = Settings()
