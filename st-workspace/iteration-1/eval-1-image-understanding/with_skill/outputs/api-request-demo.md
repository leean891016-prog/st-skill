# Image Understanding Analysis — API Request Demo

## Scenario
User asks: "帮我分析这张截图，看看有什么可以优化的地方"
Image URL: https://example.com/ui-screenshot.png

## Skill Used
**st** — 多媒体创作技能
Model: `agnes-2.0-flash` (图片理解)

## API Endpoint
```
POST https://apihub.agnes-ai.com/agnesapi
Content-Type: application/json
Authorization: Bearer $ANGES_AI_API_KEY
```

## Request Body (JSON)

```json
{
  "model": "agnes-2.0-flash",
  "messages": [
    {
      "role": "system",
      "content": "你是一个专业的 UI/UX 分析助手。擅长分析截图中的界面设计，识别布局问题、交互缺陷、视觉不一致性、可访问性问题，并提供具体的优化建议。"
    },
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "帮我分析这张截图，看看有什么可以优化的地方"
        },
        {
          "type": "image_url",
          "image_url": {
            "url": "https://example.com/ui-screenshot.png"
          }
        }
      ]
    }
  ]
}
```

## cURL Command

```bash
curl -X POST "https://apihub.agnes-ai.com/agnesapi" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ANGES_AI_API_KEY" \
  -d '{
    "model": "agnes-2.0-flash",
    "messages": [
      {
        "role": "system",
        "content": "你是一个专业的 UI/UX 分析助手。擅长分析截图中的界面设计，识别布局问题、交互缺陷、视觉不一致性、可访问性问题，并提供具体的优化建议。"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "帮我分析这张截图，看看有什么可以优化的地方"
          },
          {
            "type": "image_url",
            "image_url": {
              "url": "https://example.com/ui-screenshot.png"
            }
          }
        ]
      }
    ]
  }'
```

## Key Points

1. **Model selection**: `agnes-2.0-flash` is the correct model for image understanding tasks.
2. **Message format**: Uses `messages[].content` array with mixed `text` and `image_url` types.
3. **System prompt**: Sets the assistant's role as a UI/UX analysis expert for more targeted feedback.
4. **Image URL**: Must be publicly accessible (HTTPS). If the URL requires auth or hotlink protection, use Data URI Base64 instead.

## Expected Response Structure

```json
{
  "id": "msg_xxx",
  "model": "agnes-2.0-flash",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "分析结果文本..."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 1200,
    "completion_tokens": 350,
    "total_tokens": 1550
  }
}
```

## Notes for Multi-turn Conversation

- Preserve the full `messages` array across requests to maintain context.
- The assistant's response should be appended as an `assistant` message.
- Subsequent user messages can be simplified (e.g., "换个风格", "更亮一些").
