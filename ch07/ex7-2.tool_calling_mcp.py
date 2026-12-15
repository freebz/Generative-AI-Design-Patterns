# 날씨 도구

@mcp.tool()
async def get_weather_from_nws(latitude: float, longitude: float) -> str:
    """미국 국립기상청 API를 이용해서 특정 지역의 날씨 데이터를 가져온다."""
    base_url = "https://api.weather.gov/points/"
    points_url = f"{base_url}{latitude},{longitude}"
    ...
    response = requests.get(points_url, headers=headers)
    metadata = response.join()
    forecast_url = metadata.get("properties", {}).get("forecast")
    ...
    response = requests.get(forecast_url, headers=headers)
    weather_data = response.json()
    return weather_data.get("properties", {}).get("periods")



# 지오코딩 도구

@mcp.tool()
async def latlon_geocoder(location: str) -> (float, float):
    """장소 이름(예:  "미시간주 칼라마주")을 위도 및 경도 좌표로 변환한다."""
    print(f"Google Maps API를 사용하여 {location} 지오코딩 중")
    geocode_result = gmaps.geocode(location)
    return (round(geocode_result[0]['geometry']['location']['lat'], 4),
            round(geocode_result[0]['geometry']['location']['lng'], 4))



# MCP 서버

mcp = FastMCP("weather")
...

if __name__ == '__main__':
    mcp.run(transport="streamable-http")



# MCP 클라이언트

async with MultiServerMCPClient(
    {
        "weather": {
            # 날씨 정보 MCP 서버가 8000 포트에서 실행 중이라고 가정
            "url": "http://localhost:8000/mcp",
            "transport": "streamable_http",
        }
    }
) as client:



agent = create_react_agent(
            "anthropic:claude-3-7-sonnet-latest",
            client.get_tools(),
)
...
weather_response = await agent.ainvoke(
                {"messages": [{"role": "user", "content": user_input}]}
)
print(weather_response['messages'][-1].content)



system_message = """
아래 예시의 단계들에 따라 요청된 날씨 정보를 조회하세요.

예시:
질문: 미시간주 칼라마주의 날씨는 어떤가요?
단계 1: 사용자가 미시간주 칼라마주에 대해 묻고 있다.
단계 2: latlon_geocoder 도구를 사용하여 미시간주 칼라마주의 위도와 경도를 가져온다.
단계 3: 위도, 경도는 (42.2917, -85.5872)이다.
단계 4: get_weather_from_nws 도구를 이용해서 해당 위도, 경도에서 미국 국립기상청으로부터 날씨 정보를 가져온다.
단계 5: 오늘 밤의 상세 예보: '오후 8시 이전에 소나기와 뇌우, 그 이후에도 소나기와
뇌우 가능성 있음. 일부 폭풍은 강한 비를 동반할 수 있습니다. 대체로 흐림. 최저 기온은
섭씨 20도 부근이며, 밤사이 기온은 섭씨 21도 부근까지 상승합니다. 남서풍이
시속 8~13킬로미터로 붑니다. 강수 확률은 80%입니다. 강수량은 25~50밀리미터로 에상됩니다.'
답변: 오늘 밤에 비가 올 것입니다. 기온은 섭씨 20도 부근입니다.

질문:
"""

...

agent = create_react_agent(
            "anthropic:claude-3-7-sonnet-latest",
            client.get_tools(),
            prmpt = system_message
        )