from fastapi import Depends, HTTPException, status
from database import get_db, MOCK_DB_USERS
from schemas import UserInDB

# --- Mock Authentication Dependency ---

async def get_current_user(db: list = Depends(get_db)) -> UserInDB:
    """
    A mock dependency to simulate getting an authenticated user.
    
    In a real application, this would:
    1. Take a token (e.g., from an 'Authorization' header).
    2. Decode the JWT (JSON Web Token).
    3. Extract the user ID from the token.
    4. Fetch that user from the database.
    
    For this example, we'll just hardcode and return user ID 1.
    """
    user_id_to_simulate = 1  # Simulating 'johndoe' is logged in
    
    user = next((user for user in db if user.id == user_id_to_simulate), None)

    if user is None:
        # This should theoretically not happen in our mock setup
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Simulated user not found",
        )
    return user