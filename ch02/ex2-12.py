# JSON 출력 형식

def parse_book_info(paragraph: str) -> str:
    system_prompt = """
    책에 관한 짧은 텍스트가 주어집니다.
    책의 저자, 제목, 출판 연도를 추출하세요.
    결과를 저자 | 제목 | 출판 연도 형식으로 반환하세요.
    정보를 찾을 수 없는 경우 해당 위치를 NULL로 채우세요.
    """

    input_message = [
        {"role": "developer", "content": system_prompt},
        {"role": "user", "content": paragraph}
    ]

    response = client.chat.completions.create(
        model=MODEL_ID,
        messages=input_message,
        response_format={"type": "json_object"}
    )
    return response.choices[0].message.content