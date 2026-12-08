# 로컬 모델 실행

from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider

model = OpenAIModel(
    model_name="llama3.2",
    provider=OpenAIProvider(base_url='http://localhost:11434/v1')
)