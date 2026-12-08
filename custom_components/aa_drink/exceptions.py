"""Exceptions for AA Drink."""


class AADrinkException(Exception):
    """Base exception for AA Drink."""


class BadCredentialsException(AADrinkException):
    """Invalid credentials."""


class AADrinkServiceException(AADrinkException):
    """Service error."""
