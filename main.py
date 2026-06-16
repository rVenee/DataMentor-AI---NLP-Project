import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from core.graph import app as langgraph_app

load_dotenv(override=True)

app = FastAPI(title="Gamified Task Planner API")

app.mount("/static", StaticFiles(directory="static"), name="static")

class TaskRequest(BaseModel):
    task: str

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

@app.post("/api/plan")
async def plan_task(request: TaskRequest):
    initial_state = {"user_problem": request.task}
    
    result = langgraph_app.invoke(initial_state)
    
    return {
        "route_decision": result.get("route_decision"),
        "final_report": result.get("final_report")
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)