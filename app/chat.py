import os

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI

load_dotenv()

api_key = os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    raise RuntimeError("没有找到 DASHSCOPE_API_KEY，请检查 .env 文件")

client = OpenAI(
    api_key = api_key,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

def ask_llm(messages:list[dict[str: str]]) -> str:
    
        response = client.chat.completions.create(
            model="qwen-plus",
            messages=messages,
            temperature = 0.2,
        )
        return response.choices[0].message.content

def main() -> None:
    messages = [
        {"role": "system","content": "你是一位摄影史助手，回答简洁准确。"},
    ]

    print("摄影史助手已启动，输入 exit 退出,输入clear清空对话历史。")

    while True:
        question = input("\n你：").strip()

        if not question:
            continue

        if question.lower() in ("exit", "quit", "q"):
            print("再见。")
            break
        if question.lower() == "clear":
            messages = [messages[0]]  # 保留系统消息，清空用户和助手的对话历史   
            print("对话历史已清空。")
            continue

        messages.append({"role": "user", "content": question})

        try:
            answer = ask_llm(messages)
        except APIConnectionError:
            print("网络连接失败，请检查网络或代理设置。")
        except APIStatusError as error:
            print(f"API 返回错误，状态码：{error.status_code}")
        else:
            messages.append({"role": "assistant", "content": answer})
            print(f"\n助手：{answer}")

if __name__ == "__main__":
    main()






# response = client.chat.completions.create(
#     model="qwen-plus",
#     messages=[
#         {"role": "system","content": "你是一位摄影史助手，回答简洁准确。"},
#         {"role": "user", "content": "布列松的“决定性瞬间”是什么意思？"},
#     ],
#     temperature = 0.2,
# )

# print(response.choices[0].message.content)
