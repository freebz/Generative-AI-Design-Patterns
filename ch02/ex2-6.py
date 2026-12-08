# 시 생성

def write_acrostic(animal: str, max_iter=10, num_sequences_per_iter=10):
    allowed_start_words = get_potential_starts(animal, 10)
    start_word, poem_so_far, prev_start_poem = None, None, None
    for iter in range(max_iter):
        # 특정 시작점에서 멈춘 경우 재초기화한다.
        if poem_so_far is None or poem_so_far == prev_start_poem:
            start_word, poem_so_far = initialize_poem(animal,allowed_start_words)
        prev_start_poem = poem_so_far # 다음 반복을 위해



# 시 생성
inputs = pipe.tokenizer('\n'.join(
    get_input_prompts(animal, '\n'.join(poem_so_far), start_word)),
    return_tensors="pt").to("cuda")

results = pipe.model.generate(
    **inputs,
    max_new_tokens=16,
    num_beams=num_sequences_per_iter,
    output_scores=True,
    renormalize_logits=True,
    return_dict_in_generate=True,
)