"""Custom exceptions for EcoTwin."""


class EcoTwinError(Exception):
    """Base exception for EcoTwin domain errors."""


class ValidationError(EcoTwinError):
    """Raised when incoming data fails schema or domain validation."""


class DuplicateObservationError(EcoTwinError):
    """Raised when a duplicate observation is detected."""


class NotFoundError(EcoTwinError):
    """Raised when a requested entity does not exist."""


class AuthorizationError(EcoTwinError):
    """Raised when a user lacks permission for an operation."""


class IngestionError(EcoTwinError):
    """Raised when data ingestion fails."""
