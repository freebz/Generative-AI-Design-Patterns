# 패턴 3: 스타일 전이

messages = [
    {'role': 'system',
     'content': """당신은 메모를 격식 있는 이메일로 변환하는 유능한 비서입니다."""},
    {'role': 'user',
     'content': """
긴급: {deadline}까지 회의록 필요
이해관계자 발표용 \n세부사항:
- 이해관계자 대상 발표에 필요함.
- 빨리 좀 처리해 줘
- 준비되면 바로 나한테 전송해.
"""}]



# 옵션 1: 퓨샷 학습

def generate_text(input_text: str) -> str:
    in_context_examples = [{
        "input_text": "영화 진짜 환상적임!",
        "output_text": """촬영 기법이 특히 뛰어났고, 빛과 그림자를 능숙하게
        사용해서 감정의 깊이를 전달했다.
        """
    },
    ... # 더 많은 예시들
    ]

    # 예시들을 프롬프트에 추가한다.
    prompt = "주어진 텍스트를 다음과 같은 스타일로 변환하세요.\n\n"

    for in_context_example in context_examples:
        prompt += f"""
        Input: {in_context_example['input_text']}
        Output: {in_context_example['output_text']}
        """

    # 변환할 새 텍스트를 프롬프트에 추가한다.
    prompt += f"""
    Input: {input_text}
    Output:
    """