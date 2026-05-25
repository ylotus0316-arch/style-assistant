#!/bin/bash
# ===== 对话记录查询工具 =====
# 用法:
#   bash query_records.sh                    # 查看今天全部记录
#   bash query_records.sh --tag coding       # 按分类标签过滤
#   bash query_records.sh --date 2026-05-24  # 查看某天的
#   bash query_records.sh --tag emotion      # 情绪相关
#   bash query_records.sh --search 焦虑       # 关键词搜索
#   bash query_records.sh --stats            # 统计概览

DATA_DIR="/root/cow/skills/style-assistant/data"

# 解析参数
DATE=$(date +%Y-%m-%d)
TAG=""
SEARCH=""
STATS=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --date) DATE="$2"; shift 2 ;;
        --tag) TAG="$2"; shift 2 ;;
        --search) SEARCH="$2"; shift 2 ;;
        --stats) STATS=true; shift ;;
        *) echo "未知参数: $1"; exit 1 ;;
    esac
done

FILE="$DATA_DIR/$DATE.json"

if [ ! -f "$FILE" ]; then
    echo "⚠️  $DATE 没有记录"
    exit 0
fi

if $STATS; then
    echo "========== 📊 $DATE 统计 =========="
    TOTAL=$(python3 -c "import json; d=json.load(open('$FILE')); print(len(d))")
    echo "总对话数: $TOTAL"
    echo "---"
    python3 -c "
import json
from collections import Counter
d=json.load(open('$FILE'))
tag_count = Counter()
for r in d:
    for t in r['tags']:
        tag_count[t] += 1
for tag, cnt in sorted(tag_count.items(), key=lambda x:-x[1]):
    print(f'  {tag}: {cnt}条')
"
    exit 0
fi

# 筛选并格式化输出
python3 -c "
import json
d=json.load(open('$FILE'))
tag_filter = '$TAG'
search_word = '$SEARCH'

for r in d:
    # 标签过滤
    if tag_filter and not any(tag_filter in t for t in r['tags']):
        continue
    # 关键词搜索
    if search_word and search_word not in r['content']:
        continue
    tag_str = ', '.join(r['tags'])
    emoji = '🧑' if r['role'] == 'Master' else '🤖'
    print(f\"{emoji} {r['time']} [{tag_str}]\")
    print(f\"   {r['content']}\")
    print()
" 2>/dev/null || echo "⚠️  JSON解析失败"
