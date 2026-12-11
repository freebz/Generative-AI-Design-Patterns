# 패턴 20: 프롬프트 최적화

# 파이프라인 생성

import dspy
lm = dspy.LM("claude-3-7-sonnet-latest",
             api_key=os.environ['ANTHROPIC_API_KEY'])
dspy.configure(lm=lm)



class BlurbExtraction(dspy.Signature):
    text: str = dspy.InputField(desc="뒤표지 텍스트")
    blurb: Blurb = dspy.OutputField(desc="추출된 정보")



class Blurb:
    about_topic: str = Field(description="어떤 주제의 책이고 그 주제가 왜 중요한가")
    about_book: str = Field(description="책에 포함된 내용")
    target_audience: List[str] = Field(description="""데이터 엔지니어, 데이터 분석가 등 이 책의 대상 독자""")
    learning_objectives: List[str] = Field(description="다음 문장을 완성하는 4~6개의 학습 목표: 여러분은 ___ 하는 방법을 배우게 될 것입니다.")



mldp_text = "설계 패턴은 ..." # 뒤표지 소개문 텍스트
module = dspy.ChainOfThough(BlurExtraction)
orig_cover_info = module(text=mldp_text)



class BlurbImprovement(dspy.Signature):
    current_cover: Blurb = dspy.InputField(desc="현재 책 정보")
    about_topic: str = dspy.OutputField(desc="""이 주제를 배울 가치가 있는 이유를 설명하는, 좀 더 시선을 끄는 문구""")
    about_book: str = dspy.OutputField(desc="""(대상 독자에게) 더 매력적인 책 내용 설명""")
    target_audience: List[str] = dspy.OutputField(desc="""대상 독자 목록. `프로그래머₩
    대신 `소프트웨어 엔지니어`처럼 좀 더 영감을 주는 직무를 표현할 것. 상위 3개로 제한""")
    learning_objectives: List[str] = dspy.OutputField(desc="""대상 독자에게 더 매력
    적으로 보이도록 문구를 수정하거나 순서를 재조정한 학습 목표. 정확히 6개.""")



class BlurbPipeline(dspy.Module):
    def __init__(self):
        self.extract_info = dspy.ChainOfThought(BlurbExtraction)
        self.improve_blurb = dspy.ChainOfThought(BlurbImprovement)

    def forward(self, in_text: str) -> (Blurb, Blurb):
        cover_info = self.extract_info(text=in_text)
        improved_cover = self.improve_blurb(
                                        current_cover=cover_info.blurb)
        return cover_info.blurb, make_blurb(improved_cover.toDict())



program = BlurbPipeline()
orig_blurb, improved_blurb = program(in_text=...)



# 블러브 평가

class BlurbScore(dspy.Signature):
    reference_blurb: Blurb = dspy.InputField()
    blurb_to_evaluate: Blurb = dspy.InputField()
    topic_score: float = dspy.OutputField(desc="""-1~1의 값: 참조 블러브와 비교하여
    주제 설명이 얼마나 더 매력적인지 나타냄""")
    contents_score: float = dspy.OutputField(desc="""-1~1의 값: 참조 블러브와 비교
    하여 (대상 독자에게) 책 내용 설명이 얼마나 더 매력적인지 나타냄""")
    objectives_score: List[float] = dspy.OutputField(desc="""-1~1의 값: 블러브
    와 비교하여 각 학습 목표가 대상 독자에게 얼마나 매력적인지에 대한 점수""")



scorer = dspy.ChainOfThought(BlurbScore)
score_pred = scorer(orig_blurb, improved_blurb)



def calc_aggregate_score(blurb: Blurb, p: dspy.Prediction) -> float:
    result = (p.topic_score * 10 +
              p.contents_score * 10 +
              sum(p.objectives_score)) /
              (20 + len(p.objectives_score))
    ## 최대 행수를 넘긴 모든 행은 점수를 10%씩 깎는다.
    marketing_copy = blurb.toMarketingCopy()
    num_lines = len(marketing_copy.splitlines())
    if num_lines > TARGET_MAX_LINES:
        result -= 0.1 * (num_lines - TARGET_MAX_LINES)
    if result < 0:
        result = 0
    return result



# 블러브 하나의 최적화

def score_reward(args, pred) -> float:
    orig_blurb, improved_blurb = pred

    scorer = ScorerPipeline()
    return scorer(orig_blurb, improved_blurb)

optimized_pipeline = dspy.BestOfN(
    module=BlurbPipeline()
    N=10,
    reward_fn=score_reward,
    threshold=0.95
)



# 퓨샷 최적화

with open("blurbs.txt") as ifp:
    blurbs = ifp.read()
    ...

blurbs = [
    dspy.Example(in_text=b).with_inputs("in_text")
    for b in blurbs]



optimizer = BootstrapFewShot(metric=evaluate_blurb)
omtimized_pipeline = optimizer.compile(BlurbPipeline(), trainset=blurbs)
optimized_pipeline.save("optimized_pipeline", save_program=True)



orig_blurb, optimized_blurb = optimized_pipeline(
    in_text=mldp_text
)