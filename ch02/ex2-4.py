# 로짓 마스킹 적용

def evaluate(descr: str, positives, negatives) -> int:
    descr = descr.lower()
    num_positive = np.sum([1 for phrase in positives if phrase in descr])
    num_negative = np.sum([1 for phrase in negatives if phrase in descr])
    return int(num_positive - num_negative)



class BrandLogitsProcessor(LogitsProcessor):
    ...

    def __call__(
        self, input_ids: torch.LongTensor, input_logits: torch.FloatTensor
    ) -> torch.FloatTensor:
        output_logits = input_logits.clone()

        num_matches = [0] * len(input_ids)
        for idx, seq in enumerate(input_ids):
            # 시퀀스를 디코딩한다.
            decoded = self.tokenizer.decode(seq)
            # 긍정, 부정 단어 개수로 시퀀스를 평강한다.
            num_matches[idx] = evaluate(decoded, self.positives, self.negatives)
        max_matches = np.max(num_matches)

        # 로짓 값은 -inf에서 0 사이이다. 최댓값이 아닌 시퀀스는 마스킹 처리한다.
        # torch는 -np.inf 값을 허용하지 않으므로,
        # 대신 충분히 큰 값인 -10000을 사용한다.
        for idx in range(len(input_idx)):
            if num_matches[idx] != max_matches:
                output_logits[idx] = -10000

        return output_logits