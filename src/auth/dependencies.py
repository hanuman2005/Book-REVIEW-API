# Import HTTPAuthorizationCredentials for type hinting credentials
from fastapi.security.http import HTTPAuthorizationCredentials 
# Import HTTPBearer for Bearer token authentication
from fastapi.security import HTTPBearer
# Import Request and status codes from FastAPI
from fastapi import Request, status
# Import decode_token utility to decode JWTs
from .utils import decode_token
# Import HTTPException for raising API errors
from fastapi.exceptions import HTTPException

# Base class for Bearer token authentication
class TokenBearer(HTTPBearer):
    # Initialize with optional auto_error flag
    def __init__(self, auto_error=True):
        super().__init__(auto_error=auto_error)

    # Called when dependency is used in a route
    async def __call__(self, request: Request) -> HTTPAuthorizationCredentials | None:
        creds = await super().__call__(request)  # Get credentials from request

        token = creds.credentials  # Extract token string

        payload = decode_token(token)  # Decode JWT token

        if not payload:
            # If decoding fails, raise 403 error
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                                detail="Invalid or expired token")

        self.verify_token_data(payload)  # Custom validation for token type
        return payload  # Return decoded payload

    # Method to be overridden in subclasses for custom validation
    def verify_token_data(self, payload):
        raise NotImplementedError("Please Override this method in child classes")

# Bearer dependency for access tokens
class AccessTokenBearer(TokenBearer):
    # Only allow tokens that are not refresh tokens
    def verify_token_data(self, payload: dict) -> None:
        if payload and payload.get('refresh'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Please provide an access token"
            )

# Bearer dependency for refresh tokens
class RefreshTokenBearer(TokenBearer):
    # Only allow tokens that are refresh tokens
    def verify_token_data(self, payload: dict) -> None:
        if payload and not payload.get('refresh'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Please provide a refresh token"
            )