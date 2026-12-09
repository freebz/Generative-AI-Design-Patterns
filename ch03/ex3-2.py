# 패턴 7: 의미 기반 색인화

# 임베딩

chunks = [
    # "어젯밤에 본 영화 정말 재밌었어"
    "I really enjoyed th film we watched last night",
    # "그 영화 훌륭했어"
    "The movie was excellent",
    # "그 다큐멘터리는 별로였어"
    "I didn't like the documentary",
    # "영화적 경험이 아주 인상 깊었습니다"
    "The cinematic experience was remarkable"
]

# 키워드 검색 기반 점근법
vectorizer = CountVectorizer()
keyword_vectors = vectorizer.fit_transform(chunks)
keyword_matrix = keyword_vectors.toarray()

keyword_sim_matrix = plot_similarity_matrix(
    chunks,
    keyword_matrix,
    title="Keyword-based Similarity Matrix" # 키워드 기반 유사도 행렬
)



model = SentenceTransformer('all-MiniLM-L6-v2')
embedding_vectors = model.encode(chunks)

# 쿼리
query = "The film was great" # "영화 훌륭했어"
query_embedding = model.encode([query])[0]

embedding_sim_matrix = plot_similarity_matrix(
    chunks,
    embedding_vectors,
    title="Embedding-based Similarity Matrix"
)