# 시 생성을 위한 초기화

system_prompt=f""" 당신은 유의어 사전에 접근할 수 있는 단어 전문가입니다.
"'{animal}'처럼 ___한"이라는 구문을 완성할 수 있는 영어 형용사 목록을 생성하세요.
예를 들어 토끼의 경우 다음과 같은 형용사들을 생성하면 됩니다:
quick, fast, gentle, playful
서론이나 다른 말 없이 단어 목록만으로 출력하세요.
"""
user_prompt=f"""'{animal}'처럼 ___한'이라는 구문을 완성할 수 있는 최고의 형용사를
{num_words*3}개 알려줘.
"""



def get_phrase_that_starts_with(animal: str, letter: str):
    system_prompt=f"""
    당신은 어린이책을 만드는 중입니다. {animal}에 대해 {letter}로 시작하는
    구문을 작성하세요.
    서론이나 다른 말 없이 구문만 출력하세요.
    """
    user_prompt=f"""{animal}에 대해 {letter}로 시작하는 구문을 작성하세요.
    """
    input_message = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    result = pipe(input_message, max_new_tokens=256)
    phrase = result[0]['generated_text'][-1]['content']
    return ' '.join(phrase.split()[:3]) # max 3 words



def initialize_poem(animal: str, allowed_start_words: [str]):
    # 단어의 가중치는 길이에 반비례한다.
    lengths = [1.0*len(w) for w in allowed_start_words]
    max_len = np.max(lengths)
    weights = (max_len - lengths)
    weights = weights / np.sum(weights)

    start_word = random.choices(population=allowed_start_words, weights=weights,
                                k=1)[0].lower()
    start_letter = start_word[0].upper()
    return start_word, [get_phrase_that_starts_with(animal, start_letter)]