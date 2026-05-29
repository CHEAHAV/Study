from fastapi import BackgroundTasks, FastAPI
import asyncio

app = FastAPI()

db_connection = None

@app.on_event("startup")
async def startup_event():
    global db_connection
    print("App starting : Connecting to database...!")
    await asyncio.sleep(1)
    db_connection = "Connected to database"
    print("database connected")
    
@app.on_event("shutdown")
async def shutdown_event():
    global db_connection
    print("App shutting down : Closing database...!")
    await asyncio.sleep(1)
    db_connection = None
    print("database disconnected")
    
@app.get("/")
async def root(name : str ,):
    return{
        "message" : "App is running",
        "db_status" : db_connection or "Disconnected"
    }
    
def write_notification(email: str, message = ""):
    with open("log.txt", mode = "a") as log:
        content = f"notification for {email}: {message}\n"
        log.write(content)
        
@app.post("/send-notification/{email}")
async def send_notification(
    email: str,
    background_tasks : BackgroundTasks
):
    background_tasks.add_task(write_notification, email, message= "some notification")
    return {"message" : "Notification send in background...!"}