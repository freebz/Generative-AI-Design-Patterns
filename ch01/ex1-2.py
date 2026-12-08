# LLM 비종속적 프레임워크 사용

from pydantic_ai import Agent
agent = Agent('anthropic:claude-sonnet-4-5',
              system_prompt="당신은 파이썬 프로그래밍 전문가입니다.",)

result = agent.run_sync(
            "주어진 정수 목록의 중앙값을 구하는 코드를 작성하세요.")
print(result.data)