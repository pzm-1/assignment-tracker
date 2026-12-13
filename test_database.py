import pytest
import sqlite3
from pathlib import Path
import database
from database import init_db, add_assignment, list_assignments, add_course, mark_done, delete_assignment

# 每次测试前，把数据库路径强制指向临时目录，绝不污染真实数据
@pytest.fixture(autouse=True)
def use_temp_db(tmp_path, monkeypatch):
    temp_db_path = tmp_path / "test.db"
    monkeypatch.setattr(database, "DB_PATH", temp_db_path)
    init_db()

def test_add_and_list_normal():
    add_course("高等数学")
    add_assignment(1, "微积分", "2026-12-15")
    tasks = list_assignments()
    assert len(tasks) == 1
    assert tasks[0][1] == "高等数学"
    assert tasks[0][4] == 0 # 0表示未完成

def test_mark_done():
    add_course("大学英语")
    add_assignment(1, "四级听力", "2026-12-20")
    mark_done(1)
    tasks = list_assignments()
    assert tasks[0][4] == 1 # 变成1表示已完成

def test_delete_assignment():
    add_course("线性代数")
    add_assignment(1, "矩阵习题", "2026-12-18")
    delete_assignment(1)
    tasks = list_assignments()
    assert len(tasks) == 0 # 删完变空

def test_empty_database():
    tasks = list_assignments()
    assert len(tasks) == 0 # 查空库不崩溃

def test_mark_done_invalid_id():
    mark_done(999) # 试图操作不存在的ID，程序不能崩
    tasks = list_assignments()
    assert len(tasks) == 0