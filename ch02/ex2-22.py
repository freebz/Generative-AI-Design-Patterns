# 이미지로 확장

pretrained_model_name = "runwayml/stable-diffusion-v1-5"
pipe = StableDiffusionPipeline.from_pretrained(
          pretrained_model_name,
                torch_dtype=torch.float16).to('cuda')



for iter in range(2):
    ...
    img = pipe(prompt=prompt, generator=generator, guidance_scale=7.5).images[0]
    ...