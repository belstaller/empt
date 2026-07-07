"""Global exception handlers for the FastAPI application.

Maps domain/application exceptions to appropriate HTTP responses.
This is the ONLY place that knows both about HTTP status codes and
domain exceptions — keeping that coupling contained in the interface layer.
"""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.domain.exceptions.domain_exceptions import (
    DomainException,
    ItemAlreadyExistsError,
    ItemNotFoundError,
    ItemValidationError,
)


def _error_body(message: str) -> dict[str, str]:
    return {"detail": message}


def register_error_handlers(app: FastAPI) -> None:
    """Attach all domain exception handlers to the given FastAPI app."""

    @app.exception_handler(ItemNotFoundError)
    async def handle_item_not_found(
        _request: Request, exc: ItemNotFoundError
    ) -> JSONResponse:
        return JSONResponse(status_code=404, content=_error_body(str(exc)))

    @app.exception_handler(ItemAlreadyExistsError)
    async def handle_item_already_exists(
        _request: Request, exc: ItemAlreadyExistsError
    ) -> JSONResponse:
        return JSONResponse(status_code=409, content=_error_body(str(exc)))

    @app.exception_handler(ItemValidationError)
    async def handle_item_validation_error(
        _request: Request, exc: ItemValidationError
    ) -> JSONResponse:
        return JSONResponse(status_code=422, content=_error_body(str(exc)))

    @app.exception_handler(DomainException)
    async def handle_generic_domain_exception(
        _request: Request, exc: DomainException
    ) -> JSONResponse:
        return JSONResponse(status_code=400, content=_error_body(str(exc)))

    @app.exception_handler(ValueError)
    async def handle_value_error(
        _request: Request, exc: ValueError
    ) -> JSONResponse:
        return JSONResponse(status_code=400, content=_error_body(str(exc)))
