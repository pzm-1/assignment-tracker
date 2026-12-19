#  智能作业提醒助手 (Homework Bot)

这是一个基于 Python 开发的命令行（CLI）待办事项管理工具。系统采用 SQLite 数据库进行数据持久化，支持课程与作业的关联存储，并可通过飞书 Webhook 自动推送当天的作业提醒，防止遗忘。

##  核心功能
- **双表关联设计**：底层使用 `courses`（课程表）与 `assignments`（作业表），通过外键连接，数据结构清晰。
- **自动初始化**：无论把项目放在哪个目录下运行，都会自动定位并创建数据库，绝不报错。
- **便捷录入与查看**：通过终端命令即可一键添加作业，并按截止日期升序展示清单。
- **飞书消息推送**：自动筛选当日到期的作业，通过第三方 API 推送到飞书群聊。
- **环境隔离**：使用 `.env` 文件保护敏感的 Webhook 密钥，确保代码开源安全。

##  技术栈
- **语言**：Python 3.x
- **数据库**：SQLite3 (`sqlite3` 模块)
- **网络请求**：Requests (`requests` 模块)
- **时间处理**：Datetime (`datetime` 模块)
- **路径处理**：Pathlib (`pathlib` 模块)

##  项目结构
```text
homework_bot/
├── main.py          # 命令行入口与业务调度
├── database.py      # 数据库建表（双表关联）、增查改删
├── bot.py           # 飞书机器人消息推送模块
├── .env             # 敏感密钥配置（不上传 GitHub）
├── requirements.txt # 依赖清单
└── README.md        # 项目说明文档
## 快速开始
1.安装依赖
请确保你已安装python 3.在终端中运行以下命令安装所需依赖:
pip install -r requirements.txt
2.初始化数据库
首次使用,需要初始化数据库
python main.py init
3.添加与查看作业
python main.py add <课程ID> "作业名" "YYYY-MM-DD"
python main.py list
4.飞书机器人配置与提醒
1.在飞书群聊中,添加自定义机器人,获取Webhook地址
2.在项目根目录下新建一个.env文件,并填入你的飞书机器人Webhook地址:
FEISHU_WEBHOOK_URL=你的真实飞书Webhook地址
3.运行提醒命令
python main.py remind

##  在线体验
https://homework.pzm-tracker.top/

##  已知边界
- 本项目当前运行在本地电脑，通过 Cloudflare Tunnel 临时暴露到公网。
- 数据保存在本地 SQLite (`data.db`)，关闭服务或换电脑后数据不会自动上云。
- 当前为演示版，无登录鉴权，所有人可见并可增改作业。

![手机端运行截图](screenshot.png)

