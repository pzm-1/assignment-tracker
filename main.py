import sys
import sqlite3
import datetime
from database import init_db, add_assignment, list_assignments, add_course, mark_done, delete_assignment
from bot import send_message

def show_help():
    print("""
 作业提醒助手
用法:
    python main.py init                                   # 初始化数据库
    python main.py add_course <课程名>                     #添加作业ID
    python main.py add <课程ID> <作业名> <日期>             # 添加作业
    python main.py list                                   # 查看所有作业
    python main.py done <作业ID>                          # 标记作业完成
    python main.py delete <作业ID>                        # 删除作业
    python main.py remind                                 # 推送今日到期作业
    """)

def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1]
    if command == "init":
        init_db()

    elif command == "add_course":
        if len(sys.argv) >= 3:
            course_name = sys.argv[2]
            add_course(course_name)
        else:
            print(" 错误：正确格式为 python main.py add_course <课程名>")    
    elif command == "add":
        if len(sys.argv) >= 5:
            course_id = sys.argv[2]
            task_name = sys.argv[3]
            due_date = sys.argv[4]
            add_assignment(course_id, task_name, due_date)
        else:
            print(" 错误：正确格式为 python main.py add <课程ID> <作业名> <日期>")
            
    elif command == "list":
        try:
            tasks = list_assignments()
            if not tasks:
                print("当前无作业")
            else:
                print("\n--- 作业清单 ---")
                for t in tasks:
                    task_id, course, title, due_date, done = t
                    status = "[x]" if done == 1 else "[ ]"
                    print(f"{task_id}. {status} [{course}] {due_date} | {title}")
                print("----------------------\n")
        except sqlite3.OperationalError:
            print(" 检测到数据库或表不存在！请先运行 python main.py init")

    elif command == "done":
        if len(sys.argv) >= 3:
            assignment_id = sys.argv[2]
            mark_done(assignment_id)
        else:
            print(" 错误：正确格式为 python main.py done <作业ID>")

    elif command == "delete":
        if len(sys.argv) >= 3:
            assignment_id = sys.argv[2]
            delete_assignment(assignment_id)
        else:
            print(" 错误：正确格式为 python main.py delete <作业ID>")

    elif command == "remind":
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        tasks = list_assignments()
        
        
        today_tasks = [t for t in tasks if t[3] == today and t[4] == 0]
        
        if len(today_tasks) > 0:
            msg = " 今天有以下作业要交：\n"
            for t in today_tasks:
                msg += f"- [{t[1]}] {t[2]}\n"
            msg += "别忘了"
            send_message(msg)
            print(" 飞书提醒已发送！")
        else:
            print(" 今天没有任何作业到期。")

    else:
        print(" 未知命令，请重新输入。")
        show_help()

if __name__ == "__main__":
    main()