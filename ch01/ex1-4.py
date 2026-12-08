# 에이전트형 AI

from pydantic_ai import Agent
agent = Agent('anthropic:claude-sonnet-4-5',
      ...



agent = Agent(
  f"anthropic:{MODEL_ID}",
  system_prompt="당신은 재고 관리자입니다. 물품을 적시에 주문해야 합니다.",
  ...
)