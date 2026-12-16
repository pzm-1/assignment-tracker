from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from database import init_db, list_assignments, add_assignment, mark_done
from datetime import date
from pathlib import Path

app = FastAPI()

# 启动时确保表建好
init_db()

# 定义 POST 请求的 JSON 格式
class AssignmentCreate(BaseModel):
    course_id: int
    title: str
    due_date: str

@app.get("/api/ping")
def ping():
    return {"message": "pong"}

@app.get("/api/assignments")
def get_assignments():
    # list_assignments 返回的是元组，要转成字典给前端
    tasks = list_assignments()
    result = []
    for t in tasks:
        # 结构：id, course, title, due_date, done
        result.append({
            "id": t[0],
            "course": t[1],
            "title": t[2],
            "due_date": t[3],
            "done": bool(t[4])
        })
    return result

@app.post("/api/assignments")
def create_assignment(item: AssignmentCreate):
    add_assignment(item.course_id, item.title, item.due_date)
    return {"status": "ok", "message": "作业添加成功"}

@app.patch("/api/assignments/{assignment_id}/done")
def finish_assignment(assignment_id: int):
    mark_done(assignment_id)
    return {"status": "ok", "message": f"作业 {assignment_id} 已标记完成"}

BASE_DIR = Path(__file__).parent

app.mount("/", StaticFiles(directory=BASE_DIR / "static", html=True), name="static")