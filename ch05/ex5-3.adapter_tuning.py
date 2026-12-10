# 패턴 15: 어댑터 조정

# 훈련

model_kwargs["quantization_config"] = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_use_double_quant=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=model_kwargs["torch_dtype"],
    bnb_4bit_quant_storage=model_kwwags["torch_dtype"],
)
model = AutoModelForImageTextToText.from_pretrained(model_id, **model_kwargs)
processor = AutoProcessor.from_pretrained("google/gemma-3-4b-it")



peft_config = LoraConfig(
    lora_alpha=16,
    lora_dropout=0.05,
    r=16,
    bias="none",
    target_modules="all-linear",
    task_type="CAUSAL_LM",
    modules_to_save=[
        "lm_head",
        "embed_tokens",
    ],
)



sft_config = SFTConfig(
    output_dir="gemma-radiology",  # 저장할 디렉터리 및 저장소 ID
    num_train_epochs=1,  # 훈련 에포크 수
    learning_rate=2e-4,  # 학습률(QLoRA 눈문을 참고해서 설정한 값)
    ...  # 기타 여러 매개변수. 깃허브 소스 코드 참고
)



trainer = SFTTrainer(
    model=model,
    args=sft_config,
    train_dataset=messages,
    peft_config=peft_config,
    processing_class=processor,
    data_collator=collate_fn, # 메시지의 전처리가 필요한 경우를 위해
)

# 훈련을 시작한다.
trainer.train()



trainer.save_mode()



# 인퍼런스

SFT_OUTDIR="gemma-radiology" # 이전에 SFTConfig에 설정한 출력 디렉터리
model = AutoModelForImageTextToText.from_pretrained(
  SFT_OUTDIR,
  device_map="auto",
  torch_dtype=torch.bfloat16,
  attn_implementation="eager",
)
processor = AutoProcessor.from_pretrained(SFT_OUTDIR)



text = processor.apply_chat_template(messages)
inputs = processor(text=[text],return_tensors="pt").to(model.device)
generated_ids = model.generate(**inputs, temperature=0.8)
output_text = processor.batch_decode(generated_ids)



# 어댑터 조정

for element in content:
    if isinstance(element, dict) and "image" in element:
        # 이미지를 얻어 RGB로 변환한다.
        image = element["image"]
        image_inputs.append(Image.open(image).convert("RGB"))



# 인퍼런스

STF_OUTDIR="gemma-radiology" # 이전에 SFTConfigdㅔ 설정한 출력 디렉터리

# PeFT 어댑터가 있는 모델(병합된 모델 아님)을 불러온다.
model = AutoModelForImageTextToText.from_pretrained(
  SFT_OUTDIR,
  device_map="auto",
  torch_dtype=torch.bfloat16,
  attn_implementation="eager",
)
processor = AutoProcessor.from_pretrained(SFT_OUTDIR)



def format_message(image_filename):
    system_message = "당신은 방사선학 전문 연구원입니다."
    user_prompt = """이 이미지가 무엇을 묘사하는지 설명하는 캡션을 작성하세요. 연구
    출판물에 사용하기에 적합한 캡션이어야 합니다.
    """
    return {
        "messages": [
            {
                "role": "system",
                "content": [{"type": "text", "text": system_message}],
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": user_prmpt,
                    },
                    {
                        "type": "image",
                        "image": image_filename
                    },
                ],
            },
        ],
    }



# 모델 병합

from peft import PeftModel

# 기반 모델을 로드한다.
model = AutoModelForImageTextToText.from_pretrained(model_id,
                                                    low_cpu_mem_usage=True)
# LoRA와 기반 모델을 병합해서 저장한다.
peft_model = PeftModel.from_pretrained(model, args.output_dir)
merged_model = peft_model.merge_and_unload()
merged_model.save_pretrained("merged_model",
                             safe_serialization=True,
                             max_shard_size="2GB")

processor = AutoProcessor.from_pretrained(args.output_dir)
processor.save_pretrained("merged_model")