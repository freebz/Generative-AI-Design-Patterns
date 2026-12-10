# 패턴 9: 색인 인식 검색

# 아이디어 1: 가상 답변

def create_hypothetical_answer(question):
    messages = [
        ChatMessage(role="system",
                    content="""다음 질문에 문장 두세 개로 답하세요. 답을 모르면 추측하세요.
                    """
                   ),
        ChatMessage(role="user", content=question)
    ]
    answer = str(llm.chat(messages))
    return answer



# 아이디어 2: 쿼리 확장

def add_context_to_query(question):
    messages = [
        ChatMessage(role="system",
                    content="""
다음 질문은 알렉산더 대왕에 관한 2세기 책에서 다루는 주제에 대한 것입니다. 아래와
같은 방법으로 질문을 더 명확하게 만드세요.
* 2세기 당신의 이름들을 포함하도록 확장하세요. 예를 들어 이란인에 관한 질문이라면
파르티아인, 페르시아인, 메디아인, 박트리아인 등에 관한 답변을 포함해야 합니다.
* 용어에 대한 컨텍스트를 제공하세요. 예를 들어 암몬인은 요르단 출신이라거나
필리포스는 알렉산더의 아버지라고 설명해야 합니다.
서문이나 별다른 설명 없이, 다음 질문을 명확하게 만든 결과만 제시하세요.
                    """.ㄴtrip()
                    ),
        ChatMessage(role="user", content=question)
    ]
    expanded_question = str(llm.chat(messages))
    return expanded_question



def qryexp_rag(question):
    expanded_question = add_context_to_query(question)
    print("Expanded question: ", expanded_question)
    return semantic_rag(expanded_question)



# 아이디어 3: 혼합 검색

query_engine = index.as_query_engine(
    vector_store_query_mode="hybrid", similarity_top_k=2, alpha=0.25
)



# 아이디어 4: 그래프 RAG 활용

llm_transformer = LLMGraphTransformer(llm=llm)
graph_documents = llm_transformer.convert_to_graph_documents(text)



graph_store = Neo4jGraphStore(...)
graph_store.write_graph(graph_documents)



graph_rag_retriever = KnowledgeGraphRAGRetriever(...)
query_engine = RetrieverQueryEngine.from_args(graph_rag_retriever)