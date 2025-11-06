from pydantic import BaseModel, Field

class User(BaseModel):
    """
    Pydantic model for returning user data.
    'password' field is excluded.
    """
    id: int
    username: str
    email: str

    class Config:
        # This allows the model to be created from ORM objects (like SQLAlchemy)
        # or in our case, from dictionaries.
        from_attributes = True

class PasswordUpdate(BaseModel):
    """
    Pydantic model for updating a user's password.
    """
    new_password: str = Field(..., min_length=8)

# This model is used internally in our mock DB and includes the password
class UserInDB(User):
    hashed_password: str