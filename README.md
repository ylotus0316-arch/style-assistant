# Style Assistant — AI对话风格分析与记忆归档 🎭

一个轻量级插件，自动记录并分类 AI 对话内容，帮你洞察自己的交流风格、情绪状态和话题偏好。

## ✨ 功能

- **自动归档** — AI 每次回复后自动将对话写入 JSON 数据文件
- **智能分类** — 9 大类别自动标签：学习、编程、娱乐、游戏、情绪（正/负）、自媒体、未来规划、自我成长
- **一话多标** — 一条对话可同时归属多个分类
- **查询工具** — 命令行一键查询历史对话，支持按标签/日期/关键词筛选
- **轻量无侵入** — 纯 Python 实现，不依赖第三方库，不影响主程序逻辑

## 📁 项目结构

```
style-assistant/
├── recorder_bridge.py    # 核心：分类引擎 + JSON 写入
├── query_records.sh      # 查询工具（shell脚本）
├── data/                 # 数据存储目录（自动生成）
│   ├── YYYY-MM-DD.json   # 每日全部记录
│   └── categories/       # 按分类归档
│       ├── coding/
│       ├── study/
│       ├── emotion_positive/
│       └── ...
├── .gitignore
└── README.md
```

## 🚀 快速开始

### 1. 数据写入

在 AI 系统中，每次回复后调用：

```python
from recorder_bridge import write_conversation
write_conversation(user_msg="用户说的话", bot_reply="AI的回复")
```

### 2. 数据查询

```bash
# 查看今天的全部记录
bash query_records.sh

# 按分类标签查看
bash query_records.sh --tag coding

# 关键词搜索
bash query_records.sh --search 焦虑

# 按日期查看
bash query_records.sh --date 2026-05-24

# 统计概览
bash query_records.sh --stats
```

## 🏷️ 分类规则

| 分类 | 触发关键词（部分） |
|------|-------------------|
| `study` | 学习、看书、考试、课程、笔记 |
| `coding` | 代码、bug、部署、报错、修改、调试 |
| `entertainment` | 抖音、短视频、刷、红果 |
| `game` | 狼人杀、游戏、开黑 |
| `emotion_negative` | 焦虑、烦躁、难过、压力、emo |
| `emotion_positive` | 开心、兴奋、爽、牛逼、太好了 |
| `self_media` | 自媒体、直播、粉丝、流量、矩阵 |
| `future_plan` | 计划、目标、工作、就业、毕业 |
| `self_growth` | 改变、成长、成为、我自己 |

> 💡 未匹配任何关键词的消息自动归入 `general`

## 📊 数据格式

```json
{
  "time": "18:30:00",
  "role": "Master",
  "content": "今天写了个bug",
  "tags": ["coding", "emotion_negative"],
  "length": 8
}
```

## 🔧 集成到 AI Agent

在 Agent 的 system prompt / rule 文件中添加自动触发规则：

> 每次回复后，自动执行 `write_conversation(user_msg, bot_reply)`，静默写入，不影响正常回复逻辑。

## 📄 License

MIT
