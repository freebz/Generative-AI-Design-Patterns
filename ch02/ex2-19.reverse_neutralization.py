response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": """당신은 임원 간의 소통에 적합한
            편지를 작성하는 유능한 어시스턴트입니다."""
            },
            {"role": "user", "content": """그레텔(@Gretl)에게 2026년
            FIFA 월드컵 마케팅 캠페인에 관한 발표를 요청하는 짧은 이메일을
            작성하세요."""
            }]
)