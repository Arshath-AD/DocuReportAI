from fastapi import FastAPI, File, UploadFile, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import shutil
import os

app = FastAPI()

# LOGIN & LOGOUT (Token Based)

# This tells Swagger UI where to send the username/password to get a token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# MOCK DATABASE (For testing only)
fake_users_db = {
    "arshath": "secret123" 
}

@app.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    ENDPOINT: Login
    - Receives: username & password (from form data)
    - Returns: A 'bearer' token if credentials are correct
    """
    user_password = fake_users_db.get(form_data.username)
    
    if not user_password or user_password != form_data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # For this demo, we return a simple fake token instead of JWT string here.
    return {"access_token": f"token-for-{form_data.username}", "token_type": "bearer"}

@app.post("/logout")
async def logout(token: str = Depends(oauth2_scheme)):
    """
    ENDPOINT: Logout
    - Note: In Token-based auth, 'Logout' is usually handled by the Frontend 
      simply deleting the token. The server just says 'Goodbye'.
    """
    return {"message": "Logged out successfully. Please delete the token from your client storage."}


# FILE UPLOAD (Local Storage)

# Create a folder to save files if it doesn't exist
UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload-file")
async def upload_file(file: UploadFile = File(...), token: str = Depends(oauth2_scheme)):
    """
    ENDPOINT: Upload
    - Requires: A valid login token (the 'Depends' part locks this endpoint)
    - Action: Saves the uploaded file to the 'uploaded_files' folder
    """
    file_location = f"{UPLOAD_DIR}/{file.filename}"
    
    # Save the file locally
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    return {"info": f"file '{file.filename}' saved at '{file_location}'"}