from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List
from database import get_db
from schemas import User, PasswordUpdate, UserInDB
from auth import get_current_user

# Create a new APIRouter
# All routes in this file will be prefixed with /users
# and grouped under "Users" in the OpenAPI docs.
router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/", response_model=List[User])
async def get_all_users(db: list = Depends(get_db)):
    """
    Enhance users.py to be able to return all users within the application.
    
    We depend on `get_db` to get our mock user list.
    The `response_model=List[User]` ensures that passwords are
    not returned, as the `User` schema excludes the password field.
    """
    return db

@router.get("/{user_id}", response_model=User)
async def get_user_by_path(user_id: int, db: list = Depends(get_db)):
    """
    Enhance users.py to be able to get a single user by a path parameter.
    
    FastAPI automatically validates that `user_id` is an integer.
    """
    user = next((user for user in db if user.id == user_id), None)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    return user

@router.get("/query/", response_model=User)
async def get_user_by_query(
    user_id: int = Query(..., description="The ID of the user to retrieve."),
    db: list = Depends(get_db)
):
    """
    Enhance users.py to be able to get a single user by a query parameter.
    
    Example URL: /users/query/?user_id=2
    """
    user = next((user for user in db if user.id == user_id), None)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    return user

@router.put("/password", response_model=dict)
async def update_current_user_password(
    update_data: PasswordUpdate,
    current_user: UserInDB = Depends(get_current_user),
    db: list = Depends(get_db)
):
    """
    Enhance users.py to be able to modify their current user's password, 
    if passed by authentication.
    
    `get_current_user` dependency simulates an authenticated user.
    `update_data` is the request body, validated by `PasswordUpdate` schema.
    """
    # Find the user in our mock DB
    user_in_db = next((user for user in db if user.id == current_user.id), None)
    
    if user_in_db is None:
         raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Current user not found in database."
        )

    # In a real app, you would hash the new password here
    # new_hashed_password = get_password_hash(update_data.new_password)
    user_in_db.hashed_password = f"hashed_{update_data.new_password}"
    
    print(f"Updated password for user {user_in_db.username} to: {user_in_db.hashed_password}")
    
    return {"message": f"Password for user {current_user.username} updated successfully."}

@router.delete("/me", response_model=dict)
async def delete_current_user(
    current_user: UserInDB = Depends(get_current_user),
    db: list = Depends(get_db)
):
    """
    Enhance users.py to be able to delete their own user.
    
    This depends on `get_current_user` to identify who to delete.
    """
    user_to_delete = next((user for user in db if user.id == current_user.id), None)
    
    if user_to_delete is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Current user not found, cannot delete."
        )
        
    db.remove(user_to_delete)
    
    print(f"Deleted user: {user_to_delete.username}")
    print(f"Remaining users in DB: {[user.username for user in db]}")
    
    return {"message": f"User {current_user.username} deleted successfully."}