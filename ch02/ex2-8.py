# 재생성 로직

# 이합체시에 맞지 않는 시행들을 제거하고 다시 시도한다.
while True:
    # 시행 하나를 제거하고 남은 마지막 시행이
    # 이합체시의 요건을 충족하는지 확인한다.
    best_bad_poem_in_iter = best_bad_poem_in_iter[:-1]
    if len(best_bad_poem_in_iter) == 0:
        # 다시 초기화한다(다른 시작 단어를 사용할 수도 있음).
        start_word, poem_so_far = initialize_poem(animal, allowed_start_words)
        break
    candidate_starts = ''.join([line[0] for line in
                                best_bad_poem_in_iter]).lower()
    if len(start_word) >= len(candidate_starts) and
        start_word[:len(candidate_starts)] == candidate_starts:
        poem_so_far = best_bad_poem_in_iter # 같은 시작 단어로 이 시행부터 시작한다.
        break