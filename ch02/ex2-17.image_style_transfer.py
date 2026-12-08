# 예제: 이미지 스타일 전이

pipe = StableDiffusionControlNetImg2ImgPipeline.from_pretrained(
        "stable-diffusion-v1-5/stable-diffusion-v1-5",
        controlnet=controlnet,
        torch_dtype=torch.float16,
        use_safetensors=True
)



depth_estimator = pipeline("depth-estimation")
depth_image = depth_estimator(image)["depth"]
...
wanderer_depth_map = ...unsqueeze(0).half().to("cuda")



prompt = "붉은 광선검을 든 스타워즈의 다스베이더"
output = pipe(
    prompt,
    image=wanderer_image,
    control_image=wanderer_depth_map, ...
).images[0]