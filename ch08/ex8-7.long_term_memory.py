# 패턴 28: 장기 기억

result1 = agent.run_sync(...)
result2 = agent.run_sync(..., message_history=result1.new_messages())



def some_node(current_state: CurrentState) -> NextState:
    next_state = current_state.copy()
    ...
    next_state['confirmed_amount'] = 3450
    return next_state



# 작업 기억

from langchain_core.messages import trim_messages
trim_messages(
    messages,
    strategy="last",
    token_counter=ChatOpenAI(MODEL_ID),
    max_tokens=1000,
    start_on="human",
    end_on=("human", "tool"),
    include_system=True,
)



# 의미 기억

store = PostgresStore(
    connection_string="postgresql://.../dbname",
)
trip_memories+ns = (user_id, "trip_memories") # 네임스페이스
memory = {"trip": {"from": "SEA", "to": "KEF", "depart_time": ...}}
memory_id = hash(json.dumps(memory, sort_keys=True))
store.put(trip_memories_ns, memory_id, memory)



most_recent_trip = in_memory_store.search(trip_memories_ns)[-1]



# 멤제로

# 멤제로 설정
config = {
    "vector_store": {
        "provider": "chroma", # 의미 검색용 데이터베이스
        "config": {
            "collection_name": "mem0_basic_example",
            "path": "/tmp/chroma_db", # 메모리 표현을 저장할 파일
        }
    },
    "llm": {
        "provider": "openai", # 환경 변수 OPENAI_API_KEY에 유효한
                              # API 키를 설정해야 함
        "config": {
            "model": "gpt-4o-mini",
            "temperature": 0.1,
        }
    },
    "embedder": {
        "provider": "openai", # 텍스트를 임베딩 벡터로 변환하는 모델
        "config": {
            "model": "text-embedding-3-small"
        }
    },
    "history_db_path": os.path.join(temp_dir, "history.db")
}

memory = Memory.from_config(config)



# 기존 대화 내역
conversation = [
    {"role": "user", "content": """시애틀에서 레이캬비크로 여행 가려고 해.
    가장 좋은 방법이 머야?"""},
    {"role": "assistant", "content": """시애틀에서 레이캬비크로 가는 가장 좋은 방법은
    비행기입니다.
    비행시간은 약 10시간입니다."""}
]

# 기억 저장소에 대화 추가
memory.add(conversation, user_id="megan")



# 사용자의 새 질문
query = "레이캬비크로 가는 옵션은 뭐가 있어?"
relevant_memories = memory.search(query=query, user_id="megan", limit=3)

# 반환값: ["시애틀에서 레이캬비크로의 여향에 관심 있음"]



# 기억 추가의 작동 방식

client.add(messages, user_id="megan", metadata={"food": "vegan"})



client.add(messages, user_id="megan", run_id="iceland-trip-planning")



# 내부적으로 분석을 위한 프롬프트로 변환됨
analysis_prompt = """
이 대화를 분석하고 사용자에 대한 중요한 사실을 추출하세요.

{messages}

기억할 만한 개인적인 정보만 추출하고, 일반적인 지식은 무시하세요.
"""



# 기억 테스트를 수치 벡터로 변환한다.
embedding_response = openai_embeddings.create(
    model="text-embedding-3-small",
    input="tㅏ용자는 시애틀에서 레이캬비크로 여행하러 한다"
)

# 다음과 같은 1536차원 벡터가 반환된다.
# [0.023, -0.891, 0.445, ..., 0.123]



chroma_client.add(
    embeddings=[embedding_vector],
    documents=["사용자는 시애틀에서 레이캬비크로 여행하려 한다"],
    metadatas=[{
        "user_id": "megan",
        "created_at": "2025-07-15T10:30:00Z",
        "memory_id": "uuid-12345",
        "category": "customer_info"
    }],
    ids=["memory_uuid_12345"]
)



history_db.execute("""
 INSERT INTO memory_history
 (memory_id, user_id, action, content, timestamp)
 VALUES (?, ?, 'ADD', ?, ?)
""", ["uuid-12345", "megan", memory_text, timestamp])

# kv_store가 빠른 조회를 위한 키-값 저장소라고 가정한다.
kv_store["user:megan:destination"] = "Reykjavik"
kv_store["user:megan:origin"] = "Seattle"



# 기억 검색의 작동 방식

query_embedding = openai_embeddings.create(
    model="text-embedding-3-small",
    input-"사용자 megan이 어디로 여행하려 하는가?"
)
# 결과 벡터: [0.156, -0.234, 0.789, ..., 0.445]



# 크로마DB의 코사인 유사도 검색을 이용한다.
search_results = chroma_client.query(
    query_embeddings=[query_vector],
    where={"user_id": "megan"}, # 사용자의 기억으로 필터링
    n_results=3,                # 상위 3개만 가져온다
    include=["documents", "metadatas", "distances"]
)

# 유사도순 기억 항목 세 개가 반환된다.
# [
# {"document": "레이캬비크로 여행하고 싶어 함", "distance": 0.15},
# {"document": "아이슬란드", "distance": 0.23},
# {"document": "블루 라군", "distance": 0.31},
# ]



# 키-값 데이터베이스: 정확히 일치하는 항목을 빠르게 조회
kv_store["user:megan:name"] → "Megan"
kv_store["user:megan:destination"] → "레이캬비크"
kv_store["user:megan:origin"] → "시애틀"

# 그래프 데이터베이스: 관계 검색
graph_db.query(
    "MATCH (megan:Person)-[:WORKS_AT]->(company:Company) RETURN company")
# → megan의 직장 관련 정보가 검색된다.

# 관계형 데이터베이스: 감사(audit) 추적
history_db.query(
    "SELECT * FROM memory_history WHERE user_id='megan' ORDER BY timestamp")
# → 매건의 기억이 시간이 지남에 따라 어떻게 진화했는지 알 수 있다.



query = "6월 6일 SEA에서 KEF로 가는 항ㅁ공편 예약해 줘"
filters = {
    "AND": [
        {
            "categories": {
                "contains": "food_preferences"
            }
        }
    ]
}
client.search(query, user_id="megan", filters=filters)