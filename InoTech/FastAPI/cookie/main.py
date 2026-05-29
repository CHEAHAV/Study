from fastapi import FastAPI, Response, status
from fastapi.responses import JSONResponse

app = FastAPI()

# Endpoint with custom status code in decorator and headers in JSONResponse
@app.post("/create-item/", status_code=status.HTTP_201_CREATED)
async def create_item():
    content = {"message": "Item created"}
    return JSONResponse(
        content=content,
        headers={"X-Custom-Header": "CreationSuccess", "Location": "/items/1"}
    )

# Endpoint using Response dependency for cookies and dynamic status/headers
@app.get("/user-session/")
async def user_session(response: Response):
    # Set a cookie (e.g., for session tracking)
    response.set_cookie(
        key="session_id",
        value="abc123",
        max_age=3600,  # Expires in 1 hour
        httponly=True,  # Prevents JS access
        secure=False,  # Set to True in production (HTTPS)
        samesite="lax"  # Controls cross-site requests
    )
    
    # Add a custom header
    response.headers["X-User-Status"] = "LoggedIn"
    
    # Set status code dynamically
    response.status_code = status.HTTP_200_OK
    
    return {"message": "Session started"}

# Deleting a cookie (set max_age=0 or use delete_cookie)
@app.delete("/logout/")
async def logout(response: Response):
    response.delete_cookie("session_id")  # Removes the cookie
    response.headers["X-Logout-Status"] = "Success"
    return {"message": "Logged out"}, status.HTTP_200_OK  # Can return tuple for content and status