from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()  # create the backend app

# allow the React app (port 5173) to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# sample data (later this comes from a database)
tasks = [
    {"id": 1, "title": "Learn Python OOP", "done": False},
    {"id": 2, "title": "Build FastAPI CRUD", "done": False},
    {"id": 3, "title": "Practice Git branching", "done": False},
]

# when someone visits /api/tasks, send back the tasks list
@app.get("/api/tasks")
def get_tasks():
    return tasks