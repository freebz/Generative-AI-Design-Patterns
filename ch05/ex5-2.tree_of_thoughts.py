# 패턴 14: 사고 트리(ToT)

# 생각 생성

def generate_thoughts(self, state: str, step: int) -> List[str]:
    """  가능한 다음 생각들을 여러 개 생성한다. """
    self.call_count += 1

    prompt = f"""{state}
    당신은 '사고 트리(Tree of Thoughts)' 기법을 이용하여 단계별로 문제를 해결하고
    있습니다.
    위의 문제 상태를 고려해서, 서로 구별되는 다양한 {self.num_thoughts_per_step}가
    지의 다음 단계를 생성하세요. 총 {self.max_steps}단계 중 현재 {step}단계입니다.
    문제 해결을 진전시키기 위해 {self.num_thoughts_per_step}가지의 서로 다른 가능한
    다음 생각을 생성하세요.
    다양한 접근 방식을 탐색할 수 있도록, 각 생각이 유의미하게 달라야 합니다.
    """
    ...
    thoughts = json.loads(content)
    return thoughts



# 경로 평가

def evaluate_state(self, state: str, problem: str) -> float:
    """ 추론 경로의 유망함을 클로드를 이용해서 평가한다"""

    prompt = f"""
    문제: {problem}
    추론 경로: {state}

    이 추론 경로가 문제 해결에 얼마나 유망한지를 0부터 100까지의 점수로 평가하세요.

    다음을 고려하세요:
    1. 정확성 - 추론이 논리적으로 타당한가?
    2. 진행도 - 해답을 향해 얼마나 진전되었는가?
    3. 통찰력 - 추론이 핵심 측면에 대한 이해를 보여 주는가?
    4. 잠재력 - 이 경로가 완전한 해답으로 이어질 가능성은 얼마나 되는가?

    0부터 100 사이의 정수 점수로 응답하세요. 점수가 높을수록 더 유망한 경로를 나타
    냅니다.
    숫자만 제공하고, 다른 것은 출력하지 마세요."""

    ...

    content = response.content[0].text.strip()
    score = int(content) / 100.0  # 0~1 범위로 변환
    return 



# 트리 탐색

candidates = []
...
thoughts = self.generate_thoughts(current_state, step)
for thought in thoughts:
    new_state = f"{current_state}\nStep {step}: {thought}"
    new_path = reasoning_path + [f"Step {step}: {thought}"]
    new_score = self.evaluate_state(new_state, problem)
    candidates.append((-new_score, new_state, new_path, step))



beam = []
for candidate in heapq.nsmallest(self.beam_width, candidates):
    score, state, path, s = candidate
    beam.append((-score, state, path, s))



if new_score > 0.9:
    best_final_states.append((new_score, new_state, new_path))

...

if best_final_states:
    best_score, best_state, best_path = max(
                best_final_states, key=lambda x: x[0])
else:
    best_score, best_state, best_path = max(
                beam, key=lambda x: x[0])
summary = self.generate_solution_summary(problem, best_state)



# 요약 생성

def generate_solution(self, problem: str, final_state: str) -> str:
    """간결하게 요약된 답을 생성한다."""
    self.call_count += 1

    prompt = f"""
    문제: {problem}
    완전한 추론 경로: {final_state}

    위의 추론 경로를 바탕으로 이 문제의 답을 간결하게 요약하세요.

    핵심 통찰력과 원래 문제에 대한 답변에 집중하세요."""

    ...

    return response.content[0].text.strip()