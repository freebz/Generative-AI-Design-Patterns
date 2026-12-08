# 온도

agent = Agent('anthropic:claude-sonnet-4-5',
              model_settings={
                  "temperature: 0.5"
              },
              system_prompt="문장을 완성하세요.")



completion = client.messages.create(
    model="claude-sonnet-4-5",
    system="문장을 완성하세요.",
    temperature=0.5,
    messages=[
        ...
    ]
)