# 패턴 24: 소규모 언어 모델

# 소규모 모델에게는 어려울 수 있는 복잡한 프롬프트
prompt = f"""다음 파이썬 코드를 상세하게 문서화하세요.

코드:

{code_example}

문서화:"""



"""
이 모듈은 간단한 작업 관리 시스템을 제공한다.

사용자가 작업을 추가, 검색, 삭제, 나열할 수 있으며 JSON 파일에서 작업을 저장하고
불러올 수 있게 한다.
"""
import json
...

@dataclass
class Task:
    """
    작업 하나를 대표하는 클래스.
    속성:
    id (int): 작업의 고유 식별자.
    title (str): 작업의 제목.
    description (str): 작업에 대한 설명.
    completed (bool, optional): 작업 완료 여부. 기본값은 False.
    tags (List[str], optional): 작업과 연관된 태그 목록. 기본값은 None.
    """
    id: int
    title: str
    description: str
    completed: bool = False
    tags: List[str] = None

    def __post_init__(self):
        """
        tags 속성이 None이면 빈 리스트로 초기화한다.
        """
        if self.tags is None:
            self.tags = []
    ...