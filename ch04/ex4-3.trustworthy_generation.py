# 패턴 11: 신뢰할 수 있는 생성

# 단계 1: 초기 응답 생성

question = "브란덴부르크 협주곡이 뭔가요?"
response = rag_chain(question)



# 단계 2: 응답을 더 작은 청크들로 분할

sentences = raw_response.split(".")
sentences = [sentence for sentence in sentences if sentence.strip()]



# 단계 3: 각 청크에 대해 출처가 필요한지 판정

for sentence in sentences:
    review = needs_citation(sentence)
    chunks = check_sources(sentence) if review else []



def needs_citation(content: str) -> bool:
    """오픈AI를 사용해 콘텐츠에 출처 표시가 필요하지 확인한다."""
    llm = ChatOpenAI(model_name=LLM_MODEL)
    prompt = PromptTemplate.from_template("""
    콘텐츠에 출처 표시가 필요한지 확인하세요. true(필요함) 또는 false(필요 없음)를
    반드시 다음 JSON 형식으로 출력하세요: {{"requires_citations": true}}

    콘텐츠: {content}
    """)
    response = llm.invoke(prompt.format(content=content))
    return json.loads(response.content)["requires_citations"]



# 단계 4: 출처 조회

def check_sources(sentence: str) -> List[Any]:
    """문서 저장소에서 유사한 문서를 찾는다."""
    vectorstore = load_vector_store()

    similar_chunks = vectorstore.similarity_search(sentence, k=5)
    return similar_chunks



# 단계 5: 응답에 출처 정보 통합

# 출처 정보를 포함해서 콘텐츠를 작성한다.
response_with_citations = ""
for review_sentence in review_sentences:
    response_with_citations += review_sentence["sentence"]
    if review_sentence["review"] and len(review_sentence["chunks"]) == 0:
        response_with_citations += " [Citation needed] "
    elif review_sentence["review"] and len(review_sentence["chunks"]) > 0:
        # 소스 파일 조회
        file_references = set([x.metadata["source"]
                               for x in review_sentence["chunks"]])

        # 출처 번호 및 파일명으로 이루어진 출처 정보를 추가
        citation = format_citation(file_references, file_to_citation)
        response_with_citations += citation
    response_with_citations += " "