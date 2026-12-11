# 패턴 19: 의존성 주입

# 단계 1: 비평 생성

@dataclass
class Critique:
    target_audience: List[str]
    improvements: List[str]



def critique(in_text: str) -> Critique:
    prompt = f"""
    당신은 기술 서적을 위한 전문 마케터입니다.
    책의 소개문이 주어질 것입니다.
    역할별로 대상 독자층을 식별하세요. (예: 데이터 분석가, 데이터 엔지니어)
    이 타겟 독자층에게 더 잘 어필할 수 있도록 *책 소개문*을 개선하는 방법을 정확히
    5개 제안하세요.
    책 자체에 대한 개선 사항은 제안하지 마세요.

    **책 소개문**:
    """
    agent = Agent(GEMINI,
                  output_type=Critique)
    print(f"LLM을 호출해서 텍스트를 비평한다")
    result = agent.run_sync([prompt,
                             in_text])
    return (result.data)



# 단계 1의 테스트

def assert_critique(critique: Critique):
    assert len(critique.improvements) > 3, "개선 사항이 네 개 이상이어야 함"
    assert len(critique.target_audience) > 0, "역할이 하나 이상이어야 함"



# 단계 2: 제안 적용

@dataclass
class Improvement:
    change: str
    reason: str
    modified_marketing_description: str



def improve(marketing_text: str, c: Critique) -> Improvement:
    prompt = f"""
    당신은 유능한 마케팅 어시스턴트입니다.
    책의 마케팅 설명문, 대상 독자 그리고 제안된 변경 사항 목록이 주어질 것입니다.

    다음 기준을 가장 잘 충족하는 변경 사항 하나를 목록에서 선택하세요:
    - 책 자체를 바꿀 필요 없이 다케팅 설명문만 수정하면 되는 것이어야 합니다.
    - 대상 독자에게 책을 훨씬 더 매력적으로 보이게 만드는 것이어야 합니다.
    - 마케팅 설명문 본문에서 1-5줄 정도만 수정하면 되는 것이어야 합니다.

    그 후 내용을 수정하고, 변경 로그와 수정된 설명문을 반환하세요.

    **마케팅 설명문**:
    {marketing_text}

    {c}
    """
    print(f"테스트 개선을 위해 LLM 호출 중")
    agent = Agent(GEMINI,
                  result_type=Improvement)
    result = agent.run_sync(prompt)
    return (result.data)



# 단계 2의 테스트

def assert_improvement(improvement: Improvement, orig_text: str, c: Critique):
    assert improvement.change in c.improvements, "원래의 제안 목록에 없는 변경임"
    nlines_changed = ... # difflib을 이용해서 변경된 행들의 수를 구한다.
    assert nlines_changed > 0 and nlines_changed <= 5, f"{nlines_changed}개의 행이 바뀌었음(1~5 범위 위반)"



def improvement_chain(a_text):
    a_critique = critique(a_text)
    improved = improve(a_text, a_critique)
    assert_improvement(improved, a_text, a_critique)



# 모의 구현체로 대체할 수 있는 단계들

def improvement_chain(
        in_text: str,
        critique_fn: Callable[[str], Critique] = critique,
        improve_fn: Callable[[str, Critique], Improvement] = improve
                     ) -> Improve:
    c = critique_fn(in_text)
    assert_critique(c)

    improved = improve_fn(in_text, c)
    assert_improvement(improved, in_text, c)

    return improved



# 단계 1의 모의 실행

def mock_critique(in_text: str) -> Critique:
    print(f"모의 구현체를 이용해서 텍스트 비평 중")
    return Critique(
        target_audience = """AI 엔지니어,머신러닝 엔지니어,소프트웨어 엔지니어
        """.split(',')
        improvements = """
        책이 해결하는 문제를 정의할 때 더 정확한 언어를 사용하세요.
        디자인 패턴이 실제 문제를 해결하는 데 어떻게 사용되었는지 구체적인 예시를
        추가하세요.
        효율성 향상, 비용 절감, 정확도 개선 등 디자인 패턴 사용의 이점을 강조하세요.
        단계별 지침과 코드 예제를 통한 책의 실용적인 접근 방식을 강조하세요.
        책의 디자인 패턴을 사용하여 업무를 개선한 데이터 과학자들의 추천사를 포함하세요.
        """.strip().split('\n')
    )



improved = improvement_chain(mldp_text, critique_fn=mock_critique)