# 패턴 23: 다중 에이전트 협업

# 계층구조

paragraph_prompt = PromptTemplate(input_variables=["topic"],
    template="{topic}에 관한 간결하고 재미있는 문단을 작성하세요.")
paragraph_chain = LLMChain(llm=llm, prompt=paragraph_prompt,
    output_key="paragraph")

title_prompt = PromptTemplate(input_variables=["paragraph"],
    template="다음 내용에 어울리는, 눈길을 끄는 제목을 작성하세요: {paragraph}")
title_chain = LLMChain(llm=llm, prompt=title_prompt, output_key="title")

keywords_prompt = PromptTemplate(input_variables=["paragraph", "title"],
    template="다음 제목과 문단에서 키워드를 최대 5개 추출하세요: {title} {paragraph}")
keywords_chain = LLMChain(llm=llm, prompt=keywords_prompt,
    output_key="keywords")

overall_chain = SequentialChain(
    chains=[paragraph_chain, title_chain, keywords_chain],
    input_variables=["topic"],
    output_variables=["paragraph", "title", "keywords"],
)

# 실행 예
topic_input = "규칙적인 운동의 장점"
result = overall_chain.invoke({"topic": topic_input})
print(f"""
**{result['title']}**
{result['paragraph']}

키워드: {result['keywords']}
""")



# P2P 네트워크

# P2P 작업
voting_and_consensus_task = Task(
    description=("""
    모든 편집자가 제시한 기사 '{article_id}'에 대한 예비 권고안을 검토한다.
    최대 3회의 토론을 통해 해당 기사의 처리 방법(ACCEPT, REJECT, REVISE wㅜㅇ 하나)를 합의한다.
    3회 토론 후에도 합의에 이르지 못하면 다수결 투표로 최종 결정을 내린다.
    """
    ),
    expected_output=("""
    기사에 대한 최종 결정(ACCEPT, REJECT, 또는 REVISE)과 리뷰 요약을 함께 제시한다.
    이 출력에는 토론 결과에 따른 합의 내용 또는 다수결 투표 결과가 반영되어야 한다.
    """
    ),
    agent=[senior_editor,
           content_editor,
           research_editor],    # All agents participate in this task
    context=[senior_editor_review_task,
             content_editor_review_task,
             research_editor_review_task],
    callback=lambda output: print(f"## 최종 결정: {output.raw_output}")
)



# 시장 기반 시스템

def run_auction(agents, car_description):
    bids = {}
    for agent in agents:
        prompt = f"""경매 차량 정보:\n{car_description}\n\n최대 입찰가는 얼마입니까?
        금액만 제시하세요."""
        bid_response = agent.run(prompt)
        bids[agent.name] = int(bid_response.output)

    # 최고 입찰자를 결정한다.
    highest_bid = 0
    winner = None
    for agent_name, bid_amount in bids.items():
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = agent_name

    return winner, highest_bid



def run_auction(agents, task_description, starting_bid, increment=100):
    current_bid = starting_bid
    highest_bidder = None
    active_bidders = list(agents)   # 모든 에이전트가 활성 입찰자로 시작한다.
    while len(active_bidders) > 1:
        print(f"""\n현재 입찰가는 ${count_bid:,}입니다. 남은 입찰자: {len(active_bidders)}명""")
        time.sleep(2)   # 에이전트가 자원을 수집할 시간을 준다.

        bids_this_round = {}
        bidders_to_remove = []
        for agent in active_bidders:
            # 에이전트에게 더 높은 금액을 입찰할 의향이 있는지 묻는다.
            prompt = f"""
            {task_description}

            현재 입찰가는 ${current_bid, }입니다. 더 높은 금액을 입찰하겠습니까?
            입찰가는 최소 ${current_bid + increment:,}이어야 합니다.입찰을 원하면
            새로운 입찰 금액을 숫자로 응답하세요. 더 높은 금액을 입찰하지 않으려면
            'pass'라고 응답하세요
            """
            response = agent.run(prompt)
            if response.lower() != "pass" and int(response) >= current_bid + increment:
                new_bid = current_bid + increment
                bids_this_round[agent.name] = new_bid
                print(f" - {agent.name} 님이 ${new_bid}에 입찰했습니다.")
            else:
                bidders_to_remove.append(agent)
                print(f" - {agent.name} 님이 dㅣㅂ찰을 포기했습니다.")

        if not bids_this_round:
            # 더 이상 새 입찰이 없으면 경매를 끝낸다.
            # 마지막 최고가 입찰자가 낙찰자이다.
            break

        # 다음 라운드를 준비한다.
        round_winner_name = max(bids_this_round,
                                key=bids_this_round.get)
        current_bid = bids_this_round[round_winner_name]
        highest_bidder = round_winner_name

        # 패스한 입찰자들을 제거한다.
        for agent in bidders_to_remove:
            active_bidders.remove(agent)

    if highest_bidder:
        print(f"""경매가 종료되었습니다! 최후의 낙찰자는 {highest_bidder}입니다.""")
        return highest_bidder, current_bid
    else:
        # 시작가보다 높은 금액을 제시한 입찰자가 하나도 없으면 바로 끝낸다.
        return None, starting_bid



# 단계 1: 작업흐름 설정

llm_config = LLMConfig(
    api_type="google", # 또는 "openai"
    model="gemini-2.5-flash", # 또는 "gpt-4o-mini"
    api_key=os.environ.get("GEMINI_API_KEY"), # 또는 "OPEN_API_KEY"
    temperature=0.2,
)

history_writer_prompt="당신은 역사학자입니다 ..."
math_writer_prompt="당신은 수학 교사입니다 ..."

with llm_config:
    history_writer = ConversableAgent(name="history_writer",
                           system_message=history_writer_prompt)
    math_writer = ConversableAgent(name="math_writer",
                           system_message=math_writer_prompt)
    human = ConvesableAgent(name="human", muman_input_mode="ALWAYS")



task_assigner_prompt="""두 명의 필자가 있습니다. 한 명은 ... 주어진 질문에 답하는
콘텐츠를 만드는 데 더 많은 정보를 가지고 있고 더 적합할 것으로
보이는 필자에게 이 주제를 할당하세요."""

class TaskAssigmentResponse(BaseModel):
    writer: Literal['HISTORIAN', 'MATH_WRITER']

llm_task_config = LLMConfig(
    ...
    temperature=0.0,
    response_format=TaskAssigmentResponse
)
with llm_task_config:
    task_assigner = ConversableAgent(name="task_assigner",
                                     system_message=task_assigner_prompt)



# 단계 2: 필자에게 주제 할당

task_response = human.run(recipient=task_assigner,
                            message=question,
                            max_turns=1)
task_response.process()



writer = json.loads(task_response.messages[-1]['content'])['writer']
if writer == 'HISTORIAN':
    writer = history_writer
else:
    writer = math_writer



# 단계 3: 초안 작성

content_response = task_assigner.run(recipient=writer,
                                        message=question,
                                        max_turns=1)
content_response.process()
initial_draft = content_response.messages[-1]['content']



# 단계 4: 검토 위원회 구성

reviewers = []
with llm_config:
    reviewers.append(ConversableAgent(name="district_admin",
                                system_message="""당신은 교육청 담당자로서 교육
    자료가 간결하고 이해하기 쉬운지 확인하고 싶어 합니다. 인쇄 비용과 보충 교육
    비용을 낮추고 싶어 합니다. """))
    ...
    reviewers.append(ConversableAgent(name="school_admin", ...))
    reviewers.append(ConversableAgent(name="secretary", ...))
    reviewers.append(ConversableAgent(name="liberal_parent", ...))



pattern = RoundRobinPattern(
    initial_agent=reviewers[0],
    agents=reviews,
    user_agent=None,
    group_manager_args={
        "llm_config": llm_config,  # 그룹 관리자를 위해
    }
)

reviews, context, last_agent = initiate_group_chat(
    pattern=pattern,
    max_rounds=len(reviewers)+1, # 모두가 한 번씩 발언하게 한다.
    messages=f"""
    단신은 검토 위원회의 일원입니다. ...
    {question}
    ...
    {answer}
    """
)



# 단계 7: 역사 집필 에이전트에게 피드백 제공

rewrite_response = last_agent.run(recipient=history_writer, max_turns=2,
              message=f"""
검토단의 피드백을 반영해서 9학년 워크북을 위해 작성한 내용을 수정하세요.

다음 질문에 대한 답을 작성하도록 요청받았습니다.
{question}

당신이 작성한 내용은 다음과 같습니다.
{answer}

검토 위원회는 다음과 같은 피드백을 제공했습니다:
{reviews.chat_history[-1]['content']}

피드백을 반영해서 내용을 다시 작성하세요.""")



# 다중 에이전트 통신을 단순화하는 Agent2Agent 프로토콜

from pydantic_ai import Agent
agent = Agent('openai:gpt-4.1', ...)
...
app = agent.to_a2a()



$ uvicorn agent_to_a2a:app --host 0.0.0.0 --port 8093


import { A2A } from "@mastra/client-js";
// A2A 웹 URL을 통해서 파이썬 에이전트에 접근한다.
const a2a = new A2A({ serverUrl: "https://...server.com:8093" });

const task = await a2a.sendTask({
  id: randomUUID(),
  message: {
    role: 'user',
    parts: [...]
  }
});

const stream = a2a.streamTaskUpdates(task.id(), (update) => {
  console.log("Task update:", update);
});