"""
st skill — Image Understanding API Demo
Model: agnes-2.0-flash

This demonstrates the API request structure for image understanding.
No real API key is needed — this is a structural demo.
"""

import json

# ── API Configuration ──────────────────────────────────────────────
API_GATEWAY = "https://apihub.agnes-ai.com/agnesapi"
MODEL = "agnes-2.0-flash"
AUTH_HEADER = "Bearer $ANGES_AI_API_KEY"  # From environment variable

# ── Request Payload ───────────────────────────────────────────────
request_payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": (
                "你是一个专业的 UI/UX 分析助手。"
                "擅长分析截图中的界面设计，识别布局问题、交互缺陷、"
                "视觉不一致性、可访问性问题，并提供具体的优化建议。"
            ),
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "帮我分析这张截图，看看有什么可以优化的地方",
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://example.com/ui-screenshot.png"
                    },
                },
            ],
        },
    ],
}


def print_request():
    """Print the formatted API request."""
    print("=" * 60)
    print("  st skill — Image Understanding API Request Demo")
    print("=" * 60)
    print()
    print(f"  Method:    POST")
    print(f"  URL:       {API_GATEWAY}")
    print(f"  Model:     {MODEL}")
    print(f"  Auth:      {AUTH_HEADER}")
    print()
    print("  Headers:")
    print("    Content-Type: application/json")
    print(f"    Authorization: {AUTH_HEADER}")
    print()
    print("  Body (JSON):")
    print(json.dumps(request_payload, indent=4, ensure_ascii=False))
    print()
    print("  Note: image_url must be publicly accessible (HTTPS).")
    print("        If the URL requires auth, use Data URI Base64 instead.")
    print("=" * 60)


def print_multiconversation():
    """Show how to maintain context across multiple turns."""
    print()
    print("=" * 60)
    print("  Multi-turn Conversation Example")
    print("=" * 60)
    print()
    print("After receiving the assistant's response, preserve the")
    print("full messages array and append new exchanges:")
    print()

    extended_messages = list(request_payload["messages"])
    extended_messages.append({
        "role": "assistant",
        "content": "[假设的 AI 分析结果：建议将按钮颜色改为更高对比度的配色……]",
    })
    extended_messages.append({
        "role": "user",
        "content": "把按钮改成蓝色，整体风格更简洁",
    })

    second_turn_payload = {
        "model": MODEL,
        "messages": extended_messages,
    }

    print(json.dumps(second_turn_payload, indent=4, ensure_ascii=False))
    print()
    print("  This maintains context so the assistant knows the full")
    print("  conversation history when generating the follow-up response.")
    print("=" * 60)


if __name__ == "__main__":
    print_request()
    print_multiconversation()
