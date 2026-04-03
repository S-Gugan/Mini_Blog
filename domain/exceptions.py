
class BlogException(Exception):
    """Base exception for all our Mini Blog errors."""
    pass

class UserNotFoundException(BlogException):
    """Raised when a user cannot be found in the database."""
    pass

class InvalidCredentialsException(BlogException):
    """Raised when authentication fails (wrong password)."""
    pass

class UnauthorizedAccessException(BlogException):
    """Raised when a user tries to do something they don't have permission for."""
    pass