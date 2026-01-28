# Import timedelta and datetime for token expiry handling
from datetime import timedelta, datetime
# Import FastAPI router, dependency injection, and status codes
from fastapi import APIRouter, Depends, status
# Import HTTPException for error handling
from fastapi.exceptions import HTTPException
# Import request/response models
from .schemas import UserCreateModel, UserModel, UserLoginModel
# Import authentication service
from .service import AuthService
# Import async session for database operations
from sqlmodel.ext.asyncio.session import AsyncSession
# Import session dependency from db
from src.db.main import get_session
# Import token creation and password verification utilities
from .utils import create_access_token, verify_password
# Import JSONResponse for custom responses
from fastapi.responses import JSONResponse
# Import RefreshTokenBearer for refresh token validation (if used)
from .dependencies import RefreshTokenBearer

# Create API router for authentication endpoints
auth_router = APIRouter()
# Instantiate authentication service
auth_service = AuthService()

# Number of days for refresh token expiry
REFRESH_TOKEN_EXPIRE = 2

# Signup endpoint: create a new user account
@auth_router.post("/signup", response_model=UserModel, status_code=status.HTTP_201_CREATED)
async def create_user_account(user_data: UserCreateModel, session: AsyncSession = Depends(get_session)):
    email = user_data.email  # Extract email from request
    user_exists = await auth_service.user_exists(email, session)  # Check if user exists
    if user_exists:
        # If user exists, raise 400 error
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User with this email already exists.")
    new_user = await auth_service.create_user(user_data, session)  # Create new user
    return new_user  # Return created user

# Login endpoint: authenticate user and return tokens
@auth_router.post("/login")
async def login_user(login_data: UserLoginModel, session: AsyncSession = Depends(get_session)):
    email = login_data.email  # Extract email
    password = login_data.password  # Extract password

    user = await auth_service.get_user(email, session)  # Fetch user from DB

    if user is not None:
        is_password_valid = verify_password(password, user.hashed_password)  # Check password
        if is_password_valid:
            # Create access token (short-lived)
            access_token = create_access_token(
                user_data={
                    'email': user.email,
                    'user_uid': str(user.uid)
                }
            )

            # Create refresh token (longer-lived)
            refresh_token = create_access_token(
                user_data={
                    'email': user.email,
                    'user_uid': str(user.uid)
                },
                refresh=True,
                expiry=timedelta(days=REFRESH_TOKEN_EXPIRE)
            )

            # Return tokens and user info in JSON response
            return JSONResponse(
                content={
                    'message': "Login successful",
                    'access_token': access_token,
                    'refresh_token': refresh_token,
                    'user': {
                        "email": user.email,
                        "uid": str(user.uid)
                    }
                }
            )
    # If authentication fails, raise 401 error
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                        detail="Invalid email or password.")
                }
            )
       
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                        detail="Invalid email or password."
    )


@auth_router.post('/refresh_token')
async def get_new_access_token(token_details :dict = Depends(RefreshTokenBearer())):
    expiry_timestamp=token_details['exp']

    if datetime.fromtimestamp(expiry_timestamp) > datetime.now():
        new_access_token=create_access_token(
            user_data=token_details.get('user')
        )

        return JSONResponse(content={
            "access_token":new_access_token
        })
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Invalid Or expired token"
    )