# 옵션 2: 모델 양자화

quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
)



quantized_model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=quantization_config,
    device_map="auto",
    torch_dtype=torch.float16,
    token_hf_token
)



outputs = quantized_model.generate(
    **inputs,
    max_length=max_length,
    num_return_sequences=1,
    temperature=0.7,
    do_sample=True
)