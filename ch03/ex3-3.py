# 계층적 청킹 (대안적 청킹 기법)

def encode_text_embeddings(model, text_data):
    # 각 행의 텍스트 필드를 단일 문자열로 결합
    embeddings = []
    for _, row in text_data.iterrows():
        text = f"""제품: {row['name']}, 설명: {row['description']}.
        Category: {row['category']}
        """
        embeddings.append(model.encode(text))
    return embeddings



def encode_numeric_data(numeric_data):
    # 수치 값들을 0~1 범위로 정규화한다.
    scaler = StandardScaler()
    normalized_numeric = scaler.fit_transform(numeric_data)
    return normalized_numeric



def create_hybrid_embeddings(text_embeddings, numeric_data, boolean_data):
    # 임베딩들을 결합한다.
    hybrid_embeddings = []

    for i in range(len(text_embeddings)):
        # 단순 연결 방식
        combined = np.concatenate([
            text_embeddings[i],
            numeric_data[i],
            boolean_data[i]
        ])

        hybrid_embeddings.append(combined)

    return np.array(hybrid_embeddings)



collection = client.get_or_create_collection(
    name="product-catalog",
    metadata={"hnsw:space": "cosine"}
)

...
collection.add(
    ids=ids,
    embeddings=create_hybrid_embeddings(...),
)



text_embedding = model.encode([query])[0]
median_numeric = calculate_median_values(df)
boolean_embedding = np.array([1]) # 재고가 있는 상품을 찾는다고 가정한다.

# 쿼리를 위한 혼합(hybrid) 임베딩을 만든다.
query.embedding = np.concatenate([
    text_embedding,
    median_numeric,
    boolean_embedding
])

results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=1
)