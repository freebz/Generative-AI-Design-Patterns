# 모델 제공업체의 API 사용

import anthropic
client = anthropic.Anthropic(
    # 생략 시 os.environ.get("ANTHROPIC_API_KEY")가 적용된다.
    api_key="목차의 엔트로픽 API 키",
)

completion = client.messages.create(
    model="claude-sonnet-4-5",
    system="당신은 파이썬 프로그래밍 전문가입니다.",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": """
                    주어진 정수 목록의 중앙값을 구하는 코드를 작성하세요.
                    """
                }
            ]
        }
    ]
)

print(completion.content[0].text)