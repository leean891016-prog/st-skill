# st 技能安装与使用教程

> 适用于 Claude 桌面版（GUI）和命令行版均可

---

## 第一步：获取技能文件

### 从 GitHub 下载

1. 打开仓库：https://github.com/leean891016-prog/st-skill
2. 点击绿色 **Code** 按钮
3. 选择 **Download ZIP**
4. 解压下载的文件

解压后你会得到 `st-skill-main` 文件夹，包含：

```
st/
├── SKILL.md          ← 技能说明文档（核心）
├── setup.sh          ← 一键配置脚本
├── evals/            ← 测试数据（可选）
└── README.md         ← 快速上手指南
```

> **注意**：需要的是 `st/` 子文件夹里的内容（SKILL.md、setup.sh、evals/），不是整个仓库。

---

## 第二步：安装技能到 Claude

### 2.1 打开终端

- **macOS**：按 `Command + Space`，搜索"终端"，打开
- **Windows**：按 `Win + R`，输入 `cmd` 或 `PowerShell`

### 2.2 创建技能目录

在终端中运行以下命令：

```bash
mkdir -p ~/.claude/skills/st
```

> 如果提示"目录已存在"，说明之前装过其他技能，这是正常的，跳过即可。

### 2.3 把文件放进去

从解压后的文件夹中，把以下文件/文件夹复制到 `~/.claude/skills/st/`：

- `SKILL.md`
- `setup.sh`
- `evals/`

**检查是否放好**：在终端运行以下命令，应该能看到文件列表：

```bash
ls ~/.claude/skills/st/SKILL.md ~/.claude/skills/st/setup.sh
```

如果显示了文件路径，说明放对了。

---

## 第三步：配置 API Key（一键配置）

### 3.1 运行配置脚本

在终端中运行：

```bash
bash ~/.claude/skills/st/setup.sh
```

### 3.2 粘贴 API Key

终端会显示：

```
==========================================
  st 技能 — API Key 配置
==========================================

请输入你的 API Key：
（输入时不会显示，直接粘贴后回车即可）

API Key:
```

此时：

1. **找到你的 Agnes AI API Key**（格式类似 `sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`）
   - 在你的 Agnes AI 账户面板中复制
2. **粘贴到终端**：直接粘贴（`Command + V`），粘贴时**不会显示任何字符**，这是正常的
3. 按 **回车键（Enter）**

### 3.3 确认配置成功

终端会显示：

```
==========================================
  配置完成！
==========================================

下次启动 Claude 时会自动生效。
如果当前会话需要立即生效，请重启 Claude。

配置位置: /Users/xxx/.claude/settings.json
环境变量: ANGES_AI_API_KEY
```

---

## 第四步：重启 Claude

关闭 Claude 桌面版，然后重新打开。

> **这一步很重要！** 只有重启后 Claude 才能读取到新的技能配置。

---

## 第五步：开始使用

重启 Claude 后，直接对话即可。Claude 会自动识别并使用 st 技能。

### 5.1 图片理解

直接发一张截图给 Claude，说：

> "帮我分析这张截图"

或者发一个图片链接：

> "帮我分析这张截图，看看有什么可以优化的地方：https://example.com/image.png"

### 5.2 文生图

描述你想要的图片：

> "帮我生成一张图片：一只橘猫坐在窗台上看着窗外的雪，暖色调，温馨治愈风格"

### 5.3 图生图

告诉我你想要什么效果，并附上图片链接：

> "把这张图的风格改成水墨画：https://example.com/photo.png"

### 5.4 文生视频

描述你想要的视频：

> "帮我生成一个视频：海浪拍打着沙滩，夕阳西下，镜头缓慢推进"

### 5.5 图生视频

告诉我想要哪个图片动起来：

> "让这张图动起来：一只猫在走路，https://example.com/cat.png"

### 5.6 多图合成 / 关键帧动画

> "我有两张关键帧图片，帮我生成一个从第一帧到第二帧的平滑过渡视频，保持角色一致性：https://example.com/kf1.png, https://example.com/kf2.png"

---

## 常见问题

### Q1：重启 Claude 后没有识别到技能怎么办？

在终端中运行以下命令检查：

```bash
ls ~/.claude/skills/st/SKILL.md
```

如果提示"文件不存在"，说明第二步的文件复制没有成功，重新复制一遍。

### Q2：提示 API Key 无效怎么办？

1. 确认 API Key 格式是否正确（应该以 `sk-` 开头）
2. 在终端中运行 `bash ~/.claude/skills/st/setup.sh` 重新输入
3. 确认你的 Agnes AI 账户有可用余额

### Q3：我用的是 Claude 桌面版，但接了 DeepSeek 模型，有影响吗？

没有影响。st 技能调用的是 Agnes AI 自己的 API，跟 Claude 底层用的模型无关。

### Q4：图片生成很慢怎么办？

图片生成通常需要几秒到几十秒，视频生成可能需要更长时间。等待时不要重复发送请求，耐心等待即可。

### Q5：我只有 Agnes AI 的 API Key，怎么获取？

访问 [agnes-ai.com](https://agnes-ai.com) 注册并获取你的 API Key。

---

## 总结

整个安装过程只需要 **3 步**：

1. 从 GitHub 下载并解压，把文件放到 `~/.claude/skills/st/`
2. 运行 `bash ~/.claude/skills/st/setup.sh`，粘贴 API Key
3. 重启 Claude，直接用！
