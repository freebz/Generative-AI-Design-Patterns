# 단계 2: 심판형 LLM을 이용한 광고 비교

@dataclass
class AdsComparison:
    ad_a_is_better_than_ad_b: bool
    reasoning: str



# 단계 3: 훈련 데이터셋 생성

def create_preference_example(item: str, price: str) -> dict:
    ad1 = create_classified_ad(item, price)
    ad2 = create_classified_ad(item, price)
    score = score_ad(ad1, ad2)

    preference_example = {
        "prompt": SYSTEM_PROMPT + f"""{item}을 {price} 가격으로 판매하는 광고를 작성하세요."""
    }

    if score.ad_a_is_better_than_ad_b:
        preference_example['chosen'] = ad1
        preference_example['rejected'] = ad2
    else:
        preference_example['chosen'] = ad2
        preference_example['rejected'] = ad1
    preference_example['score_reason'] = score.reasoning

    return preference_example



items_for_sale = [
    ("3년 된 스페셜라이즈드 로드 자전거", "$300"),
    ("어메이징 스파이더맨 361호", "$200"),
    ...
    ("빈티지 파이렉스 커피 머그 2개 세트(미개봉)", "$20"),
    ("수제 목각 서빙 스푼", "$15")
]

def write_json(num_examples: int, filename: str):
    examples = []
    for iter in range(num_examples):
        print(iter, end=" ... ")
        item, price = random.choice(items_for_sale)
        example = create_preference_example(item, price)
        examples.append(example)

    with open(filename, "w") as ofp:
        for example in examples:
            json.dump(example, ofp)
            ofp.write('\n')



# 단계 4: 선호도 조정 수행

train_dataset = load_dataset('json',
                             data_files="ad_preference_dataset.jsonl",
                             split='train')



model = AutoModelForCausalLM.from_pretrained(MODEL_ID)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)



trainer = DPOTrainer(model=model, ..., train_dataset=train_dataset)
trainer.train()



# 인퍼런스

pipe = pipeline(
    task="text-generation",
    model="ClassifiedAds-DPO",
    use_fast=True,
    kwargs={
        "return_full_text": False,
    },
    model_kwargs={}
)



def create_classified_ad(item: str, price: str) -> str:
    system_prompt = SYSTEM_PROMPT
    user_prompt = f"""
    {item}을 {price} 가격으로 판매하는 광고를 작성하세요.
    """

    input_message = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
    ]

    results = pipe(input_message,
                   max_new_tokens=256,
                   pad_token_id=pipe.tokenizer.eos_token_id
                  )
    return results[0]['generated_text'][-1]['content'].strip()



create_classified_ad("이민진 저 파친코", "$5")