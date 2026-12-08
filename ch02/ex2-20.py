# 패턴 5: 콘텐츠 최적화

# 단계 1: 동일한 프롬프트로 콘텐츠 쌍 생성

paired_content = []
for iter in range(2):
    response = pipe(input_message,
                    temperature=random.uniform(0,2, 0.9),
                   )
    paired_content.append(response[0]['generated_text'][-1]['content'])



# 단계 4: 선호도 조정 수행

MODEL_ID = "Qwen/Qwen2-0.5B-Instruct"
model = AutoModelForCausalLM.from_pretrained(MODEL_ID)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)



training_args = DPOConfig(output_dir="Qwen-DPO")
trainer = DPOTrainer(model=model, args=training_args,
                     processing_class=tokenizer, train_dataset=train_dataset)
trainer.train()



trainer.save_model(training_args.output_dir)