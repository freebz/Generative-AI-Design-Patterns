# 패턴 1: 로짓 마스킹

# 단계 1: 표집 과정 끼어들기

class MyRelesLogitsProcessor(LogitsProcessor):
    def __init__(self, tokenizer, rules):
        self.tokenizer = tokenizer
        self.rules = rules



from transformers import pipeline
pipe = pipeline(
    task="text-generation",
    model=MODEL_ID,
)



rules_processor = MyRulesLogitsProcessor(pipe.tokenizer, rules)
results = pipe(input_message,
                   max_new_tokens=256,
                   do_sample=True,
                   temperature=0.8,
                   num_beams=10,
                   logits_processor=[rules_processor])



# 단계 2: 유효하지 않은 시퀀스들의 확률을 0으로 설정

def __call__(
    self, input_ids: torch.LongTensor, input_logits: torch.FloatTensor
) -> torch.FloatTensor:
    output_logits = input_logits.clone()
    # ... 여기서 규칙들에 따라 output_logits의 로짓 값들을 변경한다.
    return output_logits



seq = self.tokenizer.decode(input_id)



output_logits[idx] = -np.inf



def __call__(
        self, input_ids: torch.LongTensor, input_logits: torch.FloatTensor
    ) -> torch.FloatTensor:
        output_logits = input_logits.clone()
        for idx, input_id in enumerate(input_ids):
             seq = self.tokenizer.decode(input_id)
             if not self.apply_rules(seq, self.rules):
                  output_logits[idx] = -np.inf # 확률을 0으로 설정
        return output_logits



# 단계 5: 역추적과 시퀀스 재생성

results = pipe.model.generate(
            **input_ids,
            max_new_tokens=16,
            num_beams=10,
            output_scores=True,
        )



input_ids = pipe.tokenizer(
        input_prompt + '\n'.join(text_so_far),
        return_tensors="pt").to("cuda")