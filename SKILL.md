---
name: st
description: 图片生成、编辑和视频制作技能。用户说"画一张"、"生成一张图片"、"做个视频"、"把这张图改成XX风格"、"帮我分析这张截图"、"识别这张图的文字"等需求时，使用此 skill。支持：文生图、图生图、多图合成、文生视频、图生视频、关键帧动画、图片理解与OCR。不要用 skill 处理编程、写作、数学、翻译、查天气等与图片/视频无关的任务。
---

# 多媒体创作 Skill

## 支持的模型

| 模型名称 | 用途 |
|----------|------|
| `agnes-2.0-flash` | 图片理解、多轮对话、工具调用、智能体工作流 |
| `agnes-image-2.0-flash` | 文生图、图生图、多图合成 |
| `agnes-video-v2.0` | 文生视频、图生视频、多图视频、关键帧动画 |

## 基础信息

- **API Gateway**: `https://apihub.agnes-ai.com`
- **认证**: `Authorization: Bearer $ANGES_AI_API_KEY`（自动从环境变量获取）

## 工作流

### 1. 图片理解（agnes-2.0-flash）

当用户需要分析图片内容、截图分析、信息提取时：

- 使用 `messages[].content` 数组格式，同时传入 `text` 和 `image_url`
- 图片 URL 必须可公网访问

```json
{
  "model": "agnes-2.0-flash",
  "messages": [
    {"role": "system", "content": "You are an image analysis assistant."},
    {
      "role": "user",
      "content": [
        {"type": "text", "text": "Describe this image in detail."},
        {"type": "image_url", "image_url": {"url": "USER_PROVIDED_URL"}}
      ]
    }
  ]
}
```

**多轮对话**: 保持完整的 messages 数组，在后续请求中追加历史对话，确保上下文连续性。

### 2. 文生图（agnes-image-2.0-flash）

当用户需要根据文本描述生成图片时：

- **不需要传 `image` 字段**
- 传入 `model`、`prompt`、`size`
- `response_format` 放在 `extra_body` 中

```json
{
  "model": "agnes-image-2.0-flash",
  "prompt": "清晰描述主体、场景、风格、光照、构图和质量要求",
  "size": "1024x768",
  "extra_body": {
    "response_format": "url"
  }
}
```

**返回结果**: `data[0].url` (URL 输出) 或 `data[0].b64_json` (Base64 输出)

### 3. 图生图（agnes-image-2.0-flash）

当用户需要编辑或转换已有图片时：

- **必须传 `image` 字段**（公网 URL 或 Data URI Base64）
- **不需要传 `tags`**

```json
{
  "model": "agnes-image-2.0-flash",
  "prompt": "明确描述需要改变的内容和需要保持不变的内容",
  "size": "1024x768",
  "extra_body": {
    "image": ["IMAGE_URL_OR_BASE64"],
    "response_format": "url"
  }
}
```

### 4. 多图合成（agnes-image-2.0-flash）

当用户需要将多张图片合成为一张时：

- `image` 数组中传入多个图片 URL

```json
{
  "model": "agnes-image-2.0-flash",
  "prompt": "描述不同输入图像之间的关系和合成方式",
  "size": "1024x768",
  "extra_body": {
    "image": ["URL1", "URL2"],
    "response_format": "url"
  }
}
```

### 5. 文生视频（agnes-video-v2.0）

当用户需要根据文本描述生成视频时：

- **只需要传 `model` 和 `prompt`**（image 是可选的）

```json
{
  "model": "agnes-video-v2.0",
  "prompt": "描述主体、动作、场景、镜头运动、光照、风格",
  "height": 768,
  "width": 1152,
  "num_frames": 121,
  "frame_rate": 24
}
```

### 6. 图生视频（agnes-video-v2.0）

当用户需要将静态图片动画化时：

- 通过 `image` 字段提供图片 URL

```json
{
  "model": "agnes-video-v2.0",
  "prompt": "描述需要运动的内容和需要保持稳定的主体",
  "image": "IMAGE_URL",
  "num_frames": 121,
  "frame_rate": 24
}
```

### 7. 多图视频（agnes-video-v2.0）

当用户需要通过多张图片指导视频生成时：

- 图片数组放在 `extra_body.image` 中

```json
{
  "model": "agnes-video-v2.0",
  "prompt": "描述输入图片之间的关系和画面过渡方式",
  "extra_body": {
    "image": ["URL1", "URL2"]
  },
  "num_frames": 121,
  "frame_rate": 24
}
```

### 8. 关键帧动画（agnes-video-v2.0）

当用户需要在多个关键帧之间生成平滑动画时：

- 需要设置 `extra_body.mode` 为 `keyframes`

```json
{
  "model": "agnes-video-v2.0",
  "prompt": "描述关键帧之间的过渡关系，保持角色身份和摄像机角度一致",
  "extra_body": {
    "image": ["KEYFRAME1_URL", "KEYFRAME2_URL"],
    "mode": "keyframes"
  },
  "num_frames": 121,
  "frame_rate": 24
}
```

### 视频参数说明

- **num_frames**: 必须 ≤ 441，且满足 `8n + 1`（如 81, 121, 161, 241, 441）
- **frame_rate**: 支持 1-60
- **时长公式**: `seconds = num_frames / frame_rate`
- **推荐设置**: width: 1152, height: 768, num_frames: 121, frame_rate: 24（约5秒）

## 视频生成是异步任务

1. 创建视频任务 → 返回 `video_id` 和 `task_id`
2. 使用 `video_id` 查询结果（推荐）或 `task_id`（兼容）
3. 轮询间隔建议 5 秒
4. 当 `status` 为 `completed` 时，`remixed_from_video_id` 为视频 URL

**查询视频结果（推荐）**:
```
GET https://apihub.agnes-ai.com/agnesapi?video_id=VIDEO_ID
Authorization: Bearer $ANGES_AI_API_KEY
```

**查询视频结果（兼容）**:
```
GET https://apihub.agnes-ai.com/v1/videos/TASK_ID
Authorization: Bearer $ANGES_AI_API_KEY
```

## 输出格式选择

用户可以自由选择返回 URL 或 Base64：

- **URL 输出**: `"extra_body": {"response_format": "url"}` → `data[0].url`
- **Base64 输出**: `"return_base64": true` → `data[0].b64_json`

视频生成仅在 `status: completed` 时返回视频 URL。

## Prompt 编写最佳实践

### 文生图 Prompt 结构
`[主体] + [场景/背景] + [风格] + [光照] + [构图] + [质量要求]`

### 图生图 Prompt 结构
`[编辑指令] + [需要保持不变的内容] + [目标风格/场景] + [光照] + [构图] + [质量要求]`

### 文生视频 Prompt 结构
`[主体] + [动作] + [场景] + [镜头运动] + [光照] + [风格]`

### 图生视频 Prompt 结构
`[运动描述] + [需要稳定的内容]`

### 关键帧动画 Prompt 结构
`[过渡关系] + [保持一致的元素] + [自然运动]`

## 对话式多轮创作流程

当用户需要多轮迭代优化生成结果时：

1. **理解用户意图**: 分析用户当前的修改需求
2. **结合上下文**: 参考之前生成的结果和用户反馈
3. **优化 Prompt**: 根据用户反馈调整提示词
4. **调用 API**: 使用优化后的 Prompt 重新生成
5. **展示结果**: 返回新结果，等待用户进一步反馈

在多轮对话中，保持完整的上下文，让用户可以自然地表达"换个风格"、"更亮一些"、"把主角换掉"等简化的修改指令。

## 注意事项

- 图片 URL 必须公网可访问（HTTPS）
- 如果图片 URL 需要登录或防盗链，可能无法读取，可改用 Data URI Base64
- 图片生成可能需要数秒到几十秒，建议设置较长超时（60s-360s）
- 视频生成是异步的，需要先创建任务再轮询查询
- `response_format` 必须放在 `extra_body` 中，放在顶层会返回 400 错误
- 图生图不需要传 `tags` 字段
- 文生图不需要传 `image` 字段
