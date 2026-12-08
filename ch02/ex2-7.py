# 로짓 마스킹 패턴 적용

candidate_starts = ''.join([line[0] for line in candidate_poem]).lower()
continue_seq = False
found_poem = False
if len(start_word) >= len(candidate_starts) and 
    start_word[:len(candidate_starts)] == candidate_starts:
    continue_seq = True
    if len(start_word) == len(candidate_starts):
        found_poems.append({
                      "poem": candidate_poem,
                      "prob": float(np.exp(seq_prob.cpu())),
                      "word": start_word
        }) # 찾았음!
    if continue_seq:
        if seq_prob > best_porb_in_iter:
            best_prob_in_iter = seq_prob
            # 유효한 이합체시를 찾았다고 해도 마지막 행은 미완성일 수
            # 있으므로 시퀀스를 계속 생성한다.
            best_prob_in_iter = candidate_poem