# 패턴 26: 인퍼런스 최적화

# 옵션 1: 연속 배칭

for prompt in prompts:
    _ = model.generate(prompt, sampling_params)



_ = model.generate(prompts, sampling_params)