#!/usr/bin/env bash
# st 技能 — API Key 一键配置脚本
# 使用说明：运行 bash setup.sh，按提示输入你的 API Key 即可

set -eu

SKILL_NAME="st"
ENV_VAR="ANGES_AI_API_KEY"
SETTINGS_FILE="$HOME/.claude/settings.json"

echo "=========================================="
echo "  st 技能 — API Key 配置"
echo "=========================================="
echo ""
echo "请输入你的 API Key："
echo "（输入时不会显示，直接粘贴后回车即可）"
echo ""

read -r -s -p "API Key: " API_KEY

if [ -z "$API_KEY" ]; then
  echo ""
  echo "错误：API Key 不能为空。"
  exit 1
fi

# 检查 settings.json 是否存在
if [ ! -f "$SETTINGS_FILE" ]; then
  echo '{}' > "$SETTINGS_FILE"
  echo "[+] 创建了配置文件: $SETTINGS_FILE"
else
  echo "[~] 配置文件已存在"
fi

# 检查是否已有该环境变量
if grep -q "\"$ENV_VAR\"" "$SETTINGS_FILE" 2>/dev/null; then
  echo "[+] 已更新 $ENV_VAR"
  # 使用 python3 更新 JSON（macOS 自带）
  python3 -c "
import json, sys
with open('$SETTINGS_FILE', 'r') as f:
    cfg = json.load(f)
if 'env' not in cfg:
    cfg['env'] = {}
cfg['env']['$ENV_VAR'] = sys.argv[1]
with open('$SETTINGS_FILE', 'w') as f:
    json.dump(cfg, f, indent=2, ensure_ascii=False)
" "$API_KEY"
else
  echo "[+] 已添加 $ENV_VAR"
  python3 -c "
import json
with open('$SETTINGS_FILE', 'r') as f:
    cfg = json.load(f)
if 'env' not in cfg:
    cfg['env'] = {}
cfg['env']['$ENV_VAR'] = sys.argv[1]
with open('$SETTINGS_FILE', 'w') as f:
    json.dump(cfg, f, indent=2, ensure_ascii=False)
" "$API_KEY"
fi

echo ""
echo "=========================================="
echo "  配置完成！"
echo "=========================================="
echo ""
echo "下次启动 Claude Code 时会自动生效。"
echo "如果当前会话需要立即生效，请重启 Claude Code。"
echo ""
echo "配置位置: $SETTINGS_FILE"
echo "环境变量: $ENV_VAR"
echo ""
