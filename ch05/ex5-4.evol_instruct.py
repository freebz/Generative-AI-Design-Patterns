# 패턴 16: 지시사항 진화

# 단계 4: 지시사항 조정

model_name = "meta-llama/Llama-3-8b-hf"
model = AutoModelForCausalLM.from_pretrained(model_name,
                                             torch_dtype=torch.bfloat16)
tokenizer = AutoTokenizer.from_pretrained(model_name)



def format_and_tokenize(example):
    return tokenizer(f"""### Instruction:\n{example['instruction']}\n\n###
    Response:\n{example['response']}
    """ + tokenizer.eos_token)

tokenized_dataset = dataset.map(format_and_tokenize)



training_args = TrainingArguments(
    output_dir="./trained",
...
    learning_rate=2e-5,
    num_train_epochs=3,
...
)
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset['train'],
    eval_dataset=tokenized_dataset['valid']
)
trainer.train()
trainer.save_model()



# PeFT

from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/Meta-Llama-3.1-88-bnb-4bit",
    max_seq_length = 2048,
    load_in_4bit = True,
    full_finetuning = False, # 일부 층들만 조정한다.
)



model = FastLanguageModel.get_peft_model(
    model,
    r = 16,
    target_modules = ["q_proj", "k_proj", "v_proj", "o_proj",
                      "gate_proj",
                      "up_proj", "down_proj",
                      "embed_tokens", "lm_head",],
    lora_alpha = 32,
    use_rslora = True,  # 계수 안정화 LoRA를 사용한다.
)



training_args = UnslothTrainingArguments(
        per_device_train_batch_size = 2,
        gradient_accumulation_steps = 64,
        ...
        num_train_epochs = 10,
        learning_rate = 5e5*2,
        embedding_learning_rate = 5e5/2,
)



# 인퍼런스

from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "./trained", # 조정된 모델
    max_seq_length = max_seq_length,
    dtype = dtype,
    load_in_4bit = load_in_4bit,
)



from transformers import TextStreamer
FastLanguageModel.for_inference(model) # 두 배 빠른 네이티브 인퍼런스를 활성화함

inputs = tokenizer(
    [
        f"### Instruction: ...\n\n### Response:\n",
    ],
    return_tensors="pt",
).to("cuda")
result = model.generate(**inputs, max_new_tokens = 128)