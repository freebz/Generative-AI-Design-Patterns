# 송장 정보 추출

from dataclasses import dataclass
from enum import Enum

class CurrencyEnum(str, Enum):
    USD = 'USD'
    UKP = 'UKP'
    INR = 'INR'
    EUR = 'EUR'

@dataclass
class Invoice:
    purpose: str
    amount: float
    currency: CurrencyEnum = CurrencyEnum.USD



from pydantic_ai import Agent

def parse_invoice_info(paragraph: str) -> str:
    system_prompt = """
    주어진 송장 메시지에서 용도(purpose)와 금액(amount), 통화(currency)를 추출하세요.
    """

    agent = Agent(model,
                  result_type=Invoice,
                  system_prompt=system_prompt)

    response = agent.run_sync(paragraph)
    return response.output



Invoice(purpose='공항까지 택시 탑승', amount=32.3,
        currency=<CurrencyEnum.USD: 'USD'>)



from typing import Literal
agent = Agent(model,
              result_type=Literal["YES", "NO"])