"""
style_recorder 的数据桥接层
由CowAgent在每次回复时调用，写入对话记录到JSON文件

用法：from recorder_bridge import write_conversation
      write_conversation(user_msg, bot_reply)
"""

import os
import json
import datetime

SAVE_DIR = "/root/cow/skills/style-assistant/data"

# 分类规则（与插件保持一致）
CATEGORY_RULES = [
    (["论文", "学习", "看书", "读书", "复习", "考试", "课程", "上课", "作业", "知识", "技能",
      "自学", "教程", "文档", "笔记", "知识库", "知识点", "记忆"], "study"),
    (["代码", "bug", "debug", "部署", "环境", "配置", "api", "接口", "函数", "变量",
      "github", "git", "commit", "push", "pull", "插件", "框架", "文件", "目录",
      "项目", "报错", "错误", "报错信息", "终端", "命令行", "python", "脚本",
      "改", "改了", "修改", "调试", "运行", "启动", "重启", "测试", "验证",
      "服务器", "部署"], "coding"),
    (["抖音", "短剧", "刷", "短视频", "红果", "app"], "entertainment"),
    (["狼人杀", "游戏", "打游戏", "开黑"], "game"),
    (["焦虑", "难受", "烦躁", "难过", "丧", "累", "疲惫", "压力", "迷茫", "担心",
      "害怕", "紧张", "emo", "不开心", "哭了", "失落"], "emotion_negative"),
    (["开心", "爽", "快乐", "兴奋", "激动", "高兴", "不错", "棒", "好开心", "舒服",
      "太好了", "牛逼", "帅", "厉害"], "emotion_positive"),
    (["抖音收藏", "抖音收藏夹", "自媒体", "直播", "短视频运营", "对标", "矩阵",
      "账号", "粉丝", "播放量", "流量"], "self_media"),
    (["以后", "将来", "计划", "目标", "打算", "方向", "选", "纠结", "选择",
      "工作", "实习", "公司", "就业", "毕业", "大三", "大四"], "future_plan"),
    (["杨治勇", "治勇", "我自己", "我的问题", "改变", "成长", "成为"], "self_growth"),
]

def _classify(text):
    tags = set()
    text_lower = text.lower()
    for keywords, tag in CATEGORY_RULES:
        for kw in keywords:
            if kw.lower() in text_lower:
                tags.add(tag)
                break
    return sorted(tags) if tags else ["general"]

def _write_single(role, content):
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    tags = _classify(content)

    record = {
        "time": time_str,
        "role": role,
        "content": content,
        "tags": tags,
        "length": len(content)
    }

    file_path = os.path.join(SAVE_DIR, f"{date_str}.json")
    os.makedirs(SAVE_DIR, exist_ok=True)

    records = []
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                records = json.load(f)
                if not isinstance(records, list):
                    records = []
        except json.JSONDecodeError:
            records = []

    records.append(record)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    # === 同步写入分类文件 ===
    if tags and "general" not in tags:
        for tag in tags:
            cat_dir = os.path.join(SAVE_DIR, "categories", tag)
            os.makedirs(cat_dir, exist_ok=True)
            cat_file = os.path.join(cat_dir, f"{date_str}.json")
            cat_records = []
            if os.path.exists(cat_file) and os.path.getsize(cat_file) > 0:
                try:
                    with open(cat_file, "r", encoding="utf-8") as f:
                        cat_records = json.load(f)
                        if not isinstance(cat_records, list):
                            cat_records = []
                except json.JSONDecodeError:
                    cat_records = []
            cat_records.append(record)
            with open(cat_file, "w", encoding="utf-8") as f:
                json.dump(cat_records, f, ensure_ascii=False, indent=2)


def write_conversation(user_msg: str = None, bot_reply: str = None):
    """由CowAgent在每次回复后调用，同时记录用户消息和机器人回复"""
    if user_msg and len(user_msg) >= 5:
        _write_single("Master", user_msg)
    if bot_reply and len(bot_reply) >= 5:
        _write_single("Bot", bot_reply)
