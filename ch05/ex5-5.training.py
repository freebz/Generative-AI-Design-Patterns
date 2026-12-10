# 젬마 모델의 훈련

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/gemma-3-1b-it-bnb-4bit",
    max_seq_length = 4096,
    load_in_4bit = True)
model = FastLanguageModel.get_peft_model(
    model,
    ...
)



EOS_TOEKN = tokenizer.eos_token # EOS_TOKEN을 반드시 추가해야 함
def formatting_prompts_func(examples):
    instructions = examples["question"]
    responses    = examples["answer"]
    texts = []
    for instruction, response in zip(instructions, responses):
        text = f"""Q: {instruction}

A: {response}""" + EOS_TOEKN
        texts.append(text)

dataset = dataset.map(formatting_prompts_func, batched = True,)