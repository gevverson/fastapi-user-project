from schemas import UserInDB

# --- Mock Database ---
# In a real application, this would be a connection to a SQL database
# (like PostgreSQL or MySQL) using SQLAlchemy, or a NoSQL database (like MongoDB).

# We'll use a simple list of dictionaries as our mock user database.
# We use the UserInDB schema to structure our mock data.
MOCK_DB_USERS = [
    UserInDB(
        id=1,
        username="johndoe",
        email="john.doe@example.com",
        hashed_password="fake_hashed_password_123"
    ),
    UserInDB(
        id=2,
        username="janeschmidt",
        email="jane.schmidt@example.com",
        hashed_password="another_fake_password_456"
    ),
    UserInDB(
        id=3,
        username="admin_user",
        email="admin@example.com",
        hashed_password="admin_pass_789"
    )
]

# --- Mock Database Dependency ---
async def get_db():
    """
    A FastAPI dependency that "yields" our mock database.
    In a real app, this would yield a SQLAlchemy Session.
    """
    try:
        yield MOCK_DB_USERS
    finally:
        # In a real app, you might close the session here.
        # For our mock DB, we don't need to do anything.
        pass