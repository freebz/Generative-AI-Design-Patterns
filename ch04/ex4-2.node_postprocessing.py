# 패턴 10: 노드 후처리

# 재순위화

reranked_nodes = pc.inference.rerank(
    model="bge-reranker-v2-m3",
    query=query,
    documents=nodes,
    top_n=3,
    return_documents=True,
)



# 오래된 정보 필터링

latest_year = max([chunk.publication_year for chunk in chunks])
chunks = [chunk for chunk in chunks
                if chunk.publication_year == latest_year]



# 문맥 압축

from pydantic_ai import Agent
@dataclass
class Chunk:
    full_text: str
    relevant_text: str
    relevance_score: text

def process_node(query, node):
    system_prompt = """
    쿼리와 약간의 텍스트가 주어지면,
    1. 텍스트에서 질문에 답하는 데 관련 없는 정보를 제거하세요.
    2. 0과 1 사이의 유관성 점수를 평가하세요. 1은 쿼리의 답이 텍스트에 들어 있다는
    뜻입니다.
    """
    agent = Agent(model, result_type=Chunk, system_prompt=system_prompt)
    chunk = agent.run_sync(f"""**Query**: {query}\
    **Full Text**: {node.text}
    """).data
    return chunk



# 중의성 해소

@dataclass
class DisambiguationResult:
    is_ambiguous: bool
    ambiguous_term: str
    possibility_1: str
    possibility_2: str

def disambiguate(query, node1, node2):
    system_prompt = """
    쿼리와 그에 대한 답변의 기반이 될 검색된 구절 두 개가 주어집니다.
    두 구절이 서로 다른 개체를 동일한 용어로 지칭하는지 판단하세요.
    예를 들어 쿼리가 "레드 리버"에 관한 것일 때, 한 구절은 미네소타의 레드 리버에
    관한 것이고 다른 구절은 오클라호마/텍사스 경계에 있는 레드 리버에 관한 것일 수
    있습니다.
    두 구절에 중의성이 없다면 is_ambiguous에 False를 반환하세요.
    """
    agent = Agent(model,
                  result_type=DisambiguationResult,
                  system_prompt=system_prompt)
    return agent.run_sync(f"""**Query**: {query}\n **Passage 1**: {node1.text}\n
    **Passage 2**: {node2.text}
    """).data



for node in response['source_nodes'][1:]:
    result = disambiguate(query, response['source_nodes'][0], node)
    if result.is_ambiguous:
        # 후속 질문을 제출한다.



# 개인화와 대화 기록

joke = agent.run_sync('농담 하나 해줘.')
print(joke.data)
#> 농담 내용

joke2 = agent.run_sync('농담을 더 길게 만들고 펀치라인을 추가해 줘.',
                       message_history=joke.new_messages())
print(joke2.data)