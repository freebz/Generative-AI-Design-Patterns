# 패턴 12: 심층 탐색

# 기초 모델 활용

def get_next_queries(original_query, sub_queries, synthesis):
    prompt = f"""원본 쿼리와 이전 하위 쿼리들 그리고 응답을 바탕으로 답변에 논리적
    또는 정보적 공백이 있는지 판단하세요. 만약 현재 답변이 논리적 또는 정보적 공백
    없이 질문에 답한다면, 빈 목록을 반환하세요. 공백이 있다면, 그 공백을 메우기 위
    한 검색 쿼리를 최대 3개까지 만들어서 목록으로 제공하세요.
    
    **원본 쿼리**:
    {original_query}

    **이전 하위 쿼리**:
    {sub_queries}

    **현재 답변**:
    {synthesis}
    """
    agent = Agent(llm, result_type=list[str])
    new_queries = agent.run_sync(prompt).data
    return new_queries



# 검색

import wikipedia
def search_wikipedia(query: str) -> list[WikipediaPage]:
  wikipedia.set_lang("en")
  results = wikipedia.search(query)
  pages = []
  for title in results:
      page = wikipedia.page(title)
      pages.append(WikipediaPage(title=page.title,
                                 url=page.url))
  return pages



def rank_pages(query: str, pages: list[WikipediaPage]) -> list[WikipediaPage]:
  agent = Agent(model=MODEL_ID, result_type=list[WikipediaPage])
  prompt = f"""다음 위키백과 페이지들을 쿼리 "{query}"와의 유관성에 따라 순위를
  매기세요.
  Pages: {pages}"""
  response = agent.run_sync(prompt)
  return response.data



# 오케스트레이션

@dataclass
class Section:
   query: str
   answer: str
   sections: list['Section']

def create_section(query: str) -> Section:
  pages = search_wikipedia(query)
  ranked_pages = rank_pages(query, pages)[:3] # top 3
  for page in ranked_pages:
    add_relevant_text(query, page)
  answer = synthesize_answer(query, ranked_pages)
  section = Section(query=query, answer=answer, sections=list())
  return section



def add_subsections(parent: Section):
  # 두 번째 반복부터는 사고 단계가 포함된다.
  follow_ups = identify_gaps_and_followups(parent.query, parent.answer)
  for follow_up in follow_ups:
    section = create_section(follow_up)
    parent.sections.append(section)



def deep_search(query: str, depth: int, report=None) -> Section:
  if report is None:
    report = create_section(query)
  add_subsections(report)
  if depth > 1:
    for section in report.sections:
      deep_search(section.query, depth-1, section)
  return report



report = deep_search(
  query="나폴레옹 보나파르트의 유명한 승리에는 어떤 것들이 있었나요?",
  depth=1)