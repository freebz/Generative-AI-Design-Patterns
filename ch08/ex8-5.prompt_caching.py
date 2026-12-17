# 패턴 25: 프롬프트 캐싱

# 클라이언트 쪽 프롬프트 캐싱(메모화)

# 파이썬 라이브러리의 캐싱 기능 활용

from langchain_core.caches import InMemoryCache
from langchain_core.globals import set_llm_cache

set_llm_cache(InMemoryCache())

prompt_template = PromptTemplate.from_template(
    """
    신용카드 계좌를 잠그는 절차를 알려 주세요.
    """
)
chain = prompt_template | model | parser



# 모델 제공업체의 캐싱 기능 활용

os.environ["OPENAI_CACHE_DIR"] = "./oai_cache"
response = openai.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": """모나코의 수도는?
    상세하게 답변하세요."""}],
)



# 의미 캐싱

data_manager = get_data_manager(CacheBase("sqlite"),
                                VectorBase("faiss", ...))
cache.init(
    embedding_func=onnx.to_embeddings,
    data_manager=data_manager,
    similarity_evaluation=SearchDistanceEvaluation(),
    )
cache.set_openai_key()



class PromptCache:
    def __init__(self, cache_dir: str = ".prompt_cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def _get_cache_key(self, prompt: str) -> str:
        """프롬프트로부터 고유한 캐시 키를 생성해서 돌려준다."""
        return hashlib.md5(prompt.encode()).hexdigest()

    def _get_cache_path(self, cache_key: str) -> Path:
        """캐시 파일의 경로를 돌려준다."""
        return self.cache_dir / f"{cache_key}.json"

    def get_cached_response(self, prompt: str) -> Optional[Dict[str, Any]]:
        """캐시에 기존 응답이 있으면 돌려준다."""
        cache_key = self._get_cache_key(prompt)
        cache_path = self._get_cache_path(cache_key)

        if cache_path.exists():
            with open(cache_path, 'r') as f:
                return json.load(f)
        return None

    def _get_semantic_requests(self, prompt: str) -> List[str]:
        """주어진 프롬프트와 비슷한 뜻의 대안 요청 {self.num_semantic_requests}개를 LLM으로
        생성해서 돌려준다."""

        claude_prompt = f"""
        당신은 주어진 프롬프트와 비슷한 대안 요청 {self.num_semantic_requests}개를 생성하는
        유능한 어시스턴트입니다.
        요청들은 원래 프롬프트와 다르면서도 동일한 주제와 관련되어야 합니다.
        요청들은 프롬프트와 동일한 언어로 작성해야 합니다.

        프롬프트는 다음과 같습니다:
        {prompt}

        요청 {self.num_semantic_requests}개를 담은 JSON 배열을 반환하세요.
        """
