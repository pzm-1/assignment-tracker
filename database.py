import sqlite3
import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent / "data.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER,
            title TEXT NOT NULL,
            due_date TEXT NOT NULL,
            done INTEGER DEFAULT 0,
            created_at TEXT,
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    """)
    
    conn.commit()
    conn.close()
    print(" 数据库及双表初始化成功！")

def add_assignment(course_id, title, due_date):
    conn = sqlite3.connect(DB_PATH)
    # 这句代码强制打开 SQLite 的外键检查保安！
    conn.execute("PRAGMA foreign_keys = ON;") 
    
    cursor = conn.cursor()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    try:
        cursor.execute(
            "INSERT INTO assignments (course_id, title, due_date, created_at) VALUES (?, ?, ?, ?)",
            (course_id, title, due_date, now)
        )
        conn.commit()
        print(f" 成功添加作业：{title}，截止日期：{due_date}")
    except sqlite3.IntegrityError:
        # 如果保安查出来课程 ID 不存在，就会跳到这里，温柔拦截
        print(f" 错误：课程 ID {course_id} 不存在！请先添加该课程。")
    finally:
        conn.close()

def list_assignments():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT assignments.id, courses.name, assignments.title, assignments.due_date, assignments.done 
        FROM assignments
        LEFT JOIN courses ON assignments.course_id = courses.id
        ORDER BY assignments.due_date ASC
    """)
    results = cursor.fetchall()
    conn.close()
    return results

def add_course(course_name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO courses (name) VALUES (?)", (course_name,))
    conn.commit()
    conn.close()
    print(f"成功添加课程：{course_name}")

def list_courses():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM courses")
    results = cursor.fetchall()
    conn.close()
    return results   

def mark_done(assignment_id):
    """将指定 ID 的作业标记为已完成 (done = 1)"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE assignments SET done = 1 WHERE id = ?", (assignment_id,))
    conn.commit()
    conn.close()
    
    if cursor.rowcount > 0:
        print(f" 作业 {assignment_id} 已标记为完成")
    else:
        print(f" 失败：找不到 ID 为 {assignment_id} 的作业")

def delete_assignment(assignment_id):
    """根据 ID 删除指定的作业"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM assignments WHERE id = ?", (assignment_id,))
    conn.commit()
    conn.close()
    
    if cursor.rowcount > 0:
        print(f" 作业 {assignment_id} 已被删除")
    else:
        print(f" 失败：找不到 ID 为 {assignment_id} 的作业")