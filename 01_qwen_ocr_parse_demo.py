import os
import dashscope # 阿里sdk，云端大模型，额外的工具， 可以替代openai库

# https://bailian.console.aliyun.com/?tab=doc#/doc/?type=model&url=2860683
api_key = "sk-7e12cf8185f043bca47c89a17d68b29f"

messages = [{
    "role": "user",
    "content": [
        {
            "image": "file://" + os.path.abspath("./demo.png"), # 本地的图的地址
            "min_pixels": 32 * 32 * 3,
            "max_pixels": 32 * 32 * 8192,
            "enable_rotate": False
        }
    ]
}]

response = dashscope.MultiModalConversation.call(
    api_key=api_key,
    model='qwen-vl-ocr-latest', # 基于qwen-vl 进行微调后的ocr模型，不是原始qwen-vl模型
    messages=messages,
    ocr_options={"task": "advanced_recognition"} # 指令
)
print("\n\n\n高精度识别：")
# 位置 + 简单的内容识别
print(response["output"]["choices"][0]["message"].content[0]["text"])


# 文档解析 -》 用处更大
response = dashscope.MultiModalConversation.call(
    api_key=api_key,
    model='qwen-vl-ocr-latest',
    messages=messages,
    ocr_options={"task": "document_parsing"}
)
print("\n\n\n文档解析：")
# 标题、段落、计算公式
print(response["output"]["choices"][0]["message"].content[0]["text"])

