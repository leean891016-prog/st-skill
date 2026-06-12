# st 技能 — 多媒体创作

图片生成、编辑和视频制作的 Claude 技能。

## 功能

- **图片理解** — 分析截图、提取文字
- **文生图** — 根据描述生成图片
- **图生图** — 编辑/转换已有图片风格
- **多图合成** — 将多张图片合成为一张
- **文生视频** — 根据描述生成视频
- **图生视频** — 让静态图片动起来
- **关键帧动画** — 多帧之间的平滑过渡

## 快速安装

### 1. 下载技能文件

点击绿色 **Code** → **Download ZIP**，解压后你会看到：

```
st/
├── SKILL.md          ← 技能说明文档（核心）
├── setup.sh          ← 一键配置脚本
└── evals/            ← 测试数据（可选）
```

### 2. 安装到 Claude

打开终端，运行：

```bash
mkdir -p ~/.claude/skills/st
# 把解压后的 SKILL.md、setup.sh、evals/ 复制到该目录
cp -r st/* ~/.claude/skills/st/
```

### 3. 配置 API Key

```bash
bash ~/.claude/skills/st/setup.sh
# 按提示粘贴你的 Agnes AI API Key
```

### 4. 重启 Claude

关闭并重新打开 Claude，技能自动生效。

## 使用示例

- "帮我生成一张图片：赛博朋克风格的城市夜景"
- "帮我分析这张截图，看看有什么可以优化的地方"
- "把这张图的风格改成水墨画"
- "帮我生成一个视频：海浪拍打着沙滩，夕阳西下"

## API 信息

- **Gateway**: `https://apihub.agnes-ai.com`
- **认证**: `Authorization: Bearer $ANGES_AI_API_KEY`
- 详细 API 调用方式见 `SKILL.md`

## 获取 API Key

访问 [agnes-ai.com](https://agnes-ai.com) 注册并获取。
