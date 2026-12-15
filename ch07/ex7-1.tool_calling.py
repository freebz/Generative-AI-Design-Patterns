# 패턴 21: 도구 호출

# 도구 호출의 작동 원리

fd = book_flight("TK 161", datetime.strptime("2025-06-12"), "Economy")



# 단계 1: 항공편 예약 함수의 구현

@dataclass
class BookingData:
    ...
class CabinClass(Enum):
    ...

def book_flight(flight_code: str,
                departure_date: datetime,
                cabin_class: CabinClass,
                passenger_details: List[PassengerInfo]) -> BookingData:
    # API 호출
    response = requests.post(
        "https://api.turkishairlines.com/...",
        json={
            ...
        }
    )
    # 정형 응답을 돌려준다.
    booking_data = response.json()
    return BookingData(**booking_data)



# 단계 2: 도구 정의가 포함된 요청 전송

tools = [{
    "type": "function",
    "name": "book_flight",
    "description": "항공사 API를 이용해서 항공편을 예약합니다."
    "parameters": {
        "type": "object",
        "properties": {
            "flight_code": {
                "type": "string",
                "description": "AA 123과 같은 IATA 항공편 코드"
            },
            "departure_date": {
                "type": "string",
                "description": "YYYY-MM-DD 형식의 출발 날짜 (예: 2025-05-20)"
            },
            "cabin_class": {
                "type": "string",
                "enum": ["economy", "premium_economy", "business", "first"],
                "description": "좌석 등급"
            },
...
        }
    }
}]



response = client.responses.create(
    model="gpt-4-1",
    input=[{
        "role": "user",
        "content": """6월 12일에 모리셔스에서 이스탄불까지 직항편으로 이코노미
        클래스 항공권을 예약해. 이용 가능한 아무 항공편이나 괜찮아."""
    }],
    tools=tools,
)



# 도구 호출 지원 방식은 LLM마다 제각각이다

tools=[{
    "name": "get_weather",
    "description": "주어진 위치의 현재 날씨를 가져옵니다",
    "input_schema": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "도시, 주/도/국가. 예: 서울, 대한민국",}
        },
        "required": ["location"],
    },
}]



"tools": [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "지정된 위치의 현재  기온을 가져옵니다",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "기온을 가져올 도시, 주/도/국가"}
            },
            "required": ["location"],
            "additionalProperties": false
        },
        "strict": true
    }
}]



# 단계 3: 출력 처리 및 클라이언트 측에서 함수 실행

[{
    "type": "function_call",
    "id": "fc_12345xyz",
    "call_id": "call_12345xyz",
    "name": "book_flight",
    "arguments": "{\"flight_code\":\"TK 161\",
...
}]



tool_call = response.output[0]
if tool_call.name == "book_flight":
    args = json.loads(tool_call.arguments)
result = book_flight(args["flight_code"], ...)



# 단계 4: 결과 전달 및 모델 재호출

input_messages.append(tool_call)  # 모델이 제공한 함수 호출 정보를 추가한다.
input_messages.append({           # 호출 결과를 추가한다.
    "type": "function_call_output",
    "call_id": tool_call.call_id,
    "output": json.dumps(result)
})

response_2 = client.responses.create(
    model="gpt-4.1",
    input=input_messages,
    tools=tools,
)



# MCP 서버

@mcp.tool()
async def book_flight(flight_code: str,
                      departure_date: datetime,
                      cabin_class: CabinClass,
                      passenger_details: List[PassengerInfo]) -> BookingData:
    """
    항공사 API를 이용해서 항공편을 예약한다.

    Args:
    flight_code: IATA 항공편 코드 (예: AA 123)
    departure_date: 출발 날짜
    return_date: YYYY-MM-DD 형식의 귀국 날짜
    cabin_class: 여향 등급 (economy, premium_economy, business, first)
    passenger_details: 이름 및 여권 정보를 포함한 승객 정보 목록

    Returns:
    예약 참조 번호, 항공편 번호 및 총 가격을 포함한 예약 확인 세부 정보
    """
...



if __name__ == "__main__":
    mcp.run(transport="stdio")



if __name__ == "__main__":
    mcp.run(transport="streamable-http")



# MCP 클라이언트

from langchain_mcp_adapters.client import MultiServerMCPClient
async with MultiServerMCPClient(
    {
        "flight_booking": {
            "command": "python",
            # 실제 파이썬 스크립트 경로도 대체해야 함
            "args": ["/path/to/flight_booking.py"],
            "transport": "stdio",
        },
        "flight_options": {
            # 서버가 실행되어서 포트 8000에서 연결을 기다린다고 가정
            "url": "http://localhost:8000/mcp",
            "transport": "streamable_http",
        }
    }
) as client:



agent = langgraph.prebuilt.create_react_agent(
        "anthropic:claude-3-7-sonnet-latest",
        client.get_tools()
)
booking_details = await agent.ainvoke(
    {"messages": [{"role": "user", "content": """6월 12일에 모리셔스에서 이스
    탄불로 가는 직항편 중 이용 가능한 항공편으로 이코노미 클래스 키켓을 예약해."""}]}
)