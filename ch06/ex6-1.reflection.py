# 패턴 18: 성찰

# 모델에 보낼 LLM 메시지들의 목록을 만든다.
messages: List[LLMMessage] = [*self._system_message]
for m in self._session_memory[message.session_id]:
    if isinstance(m, CodeReviewResult):
      messages.append(UserMessage(content=m.review, source="Reviewer"))
    elif isinstance(m, CodeReviewTask):
      messages.append(AssistantMessage(
                           content=m.code_writing_scratchpad,
                           source="Coder"))
    elif isinstance(m, CodeWritingTask):
      message.append(UserMessage(content=m.task, source="User"))
    else:
      raise ValueError(f"Unexpected message type: {m}")



# 평가 및 비평

agent = Agent(CLAUDE,
              model_settings = {
                      "temperature": 0 # 심판형 LLM의 일관성을 위한 온도 설정  
              })
result = agent.run_sync([prompt, ImageUrl(url="...")])



def score(self) -> float:
        return (10 * self.clarity +
                10 * self.appropriateness +
                30 * self.no_conflicts +
                30 * self.clean_design +
                20 * self.easy_to_recognize) / 500.0



# 재생성

def design_logo(company,
                company_description,
                output_filename,
                previous_logo,
                changes_to_make) -> str:
    client = genai.Client(api_key=os.environ['GEMINI_API_KEY'])

    prompt = f"""
    다음은 {company}사를 위해 제안된 로고 이미지입니다.
    {company_description}

    다음과 같은 변경 사항을 적용해서 이미지를 편집하세요.
    모든 편집이 완료된 최종 이미지만 반환하세요.
    {changes_to_make}
    """
    previous_image = Image.open(previous_logo)
    contents = [prompt, previous_image]

    response = client.models.generate_content(
       model=GEMINI,
       contents=contents,
       config=types.GenerateContentConfig(
          response_modalities=['TEXT', 'IMAGE']
       )
    )



def regenerate(n=3):
   for x in range(n):
      outfile = f"output_logo_2_{x+1}.png"
      design_logo(company, company_description, outfile,
                  previous_logo=image_file,
                  changes_to_make=extra_instruction)