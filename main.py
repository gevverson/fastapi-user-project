import uvicorn
from fastapi import FastAPI
from routers import users

# Create the main FastAPI application instance
app = FastAPI(
    title="User Management API",
    description="A recap project for FastAPI user routes.",
    version="1.0.0"
)

# Include the user router
# All routes defined in routers/users.py will be prefixed with /users
app.include_router(users.router)

@app.get("/", tags=["Root"])
async def read_root():
    """
    A simple root endpoint to confirm the API is running.
    """
    return {"message": "Welcome to the User Management API!"}

if __name__ == "__main__":
    # This allows you to run the app directly with `python main.py`
    uvicorn.run(app, host="127.0.0.1", port=8000)


"""

Assignment

Here is your opportunity to keep learning!

Recap what we have learned. We will be creating a new route that has a lot of functionality that we have learned thus far from FastAPI :)



Create a new route within the routers directory called users.py

Enhance users.py to be able to return all users within the application

Enhance users.py to be able to get a single user by a path parameter

Enhance users.py to be able to get a single user by a query parameter

Enhance users.py to be able to modify their current user's password, if passed by authentication

Enhance users.py to be able to delete their own user.


"""





















