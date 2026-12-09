# 패턴 6: 기본 RAG

# 색인화

# 여분의 공백 문자들을 제거한다.
content = text[start_pos:end_pos].strip()
content = re.sub(r'\n{3,}', '\n\n', content)

# Document 객체로 변환한다.
document = Document(
                text=content,
                metadata={
                    "source": url,
                    "filename": filename,
                    "date_loaded": time.strftime("%Y-%m-%d %H:%M:%S")
                }
            )



node_parser = SentenceSplitter(chunk_size=200, chunk_overlap=20)
nodes = node_parser.get_nodes_from_documents([document])



docstore = SimpleDocumentStore()
docstore.add_documents(nodes)



docstore = FirestoreDocumentStore.from_database(
    project="프로젝트 ID",
    database="(default)"
)



# 검색

retriever = BM25Retriever.from_defaults(
    decstore=index.get_docstore(),
    similarity_top_k=5)



retrieved_nodes = retriever.retrieve(query)
for node in retrieved_nodes:
    print(node)



# 생성

# 지시사항
messages = [
    ChatMessage(
        role="system",
        content="다음 텍스트를 이용해서 주어진 질문에 답하세요."
    )
]
# 컨텍스트
messages += [
    ChatMessage(role="system", content=node.text) for in retrieved_nodes
]
# 쿼리
messages += [
    ChatMessage(role="user", content=query)
]



llm = Anthropic(
    model="claude-sonnet-4-5",
    api_key=os.environ['ANTHROPIC_API_KEY'],
    temperature=0.2
)
response = llm.chat(messages)



# 대안

# RAG 대 대규모 컨텍스트 창

def answer_question(prompt: str, cached_tax_return: str) -> str:
    response = client.models.generate_content(
      model=GEMINI,
      contents=prompt,
      config=types.GenerateContentConfig(
        cached_content=cached_tax_return
      ))
    print(f'{response.usage_metadata=}')
    return response.text

answer_question("오바마가 사업 비용으로 얼마를 청구했나요?",
                "cachedContents/wc0yof...")
answer_question("오바마가 퇴직 연금에 가입했나요?",
                "cachedContents/wc0yof...")