# 패턴 13: 사고 연쇄(CoT)

def answer_based_on_map(model_id, prompt: str) -> str:
    from pydantic_ai import Agent, ImageUrl
    agent = Agent(model_id)
    result = agent.run_sync([prompt,
                             ImageUrl(url="...India_roadway_map.svg.png")
                            ])
    return (result.data)

answer_based_on_map("claude-3-7-sonnet-latest","""
하이데라바드(Hyderabad)에서 서쪽으로 300km 운전하면 어디에 도착하나요?
단계별로 생각하세요.
""")