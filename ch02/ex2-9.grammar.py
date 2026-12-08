# 패턴 2: 문법

# 옵션 1: 문법 제약 로짓 처리기 사용

# 단계 1: 형식 문법 작성

grammar_str = """
timestamp_literal ::=
{ t 'yyyy-mm-dd hh:mi:ss' } |'date_literal time_literal'

date_literal ::=
{ d'yyyy-mm-dd}
 |mm-dd-yyyy| mm/dd/yyyy| mm-dd-yy| mm/dd/yy| yyyy-mm-dd
 | yyyy/mm/dd| dd-mon-yyyy| dd/mon/yyyy| dd-mon-yy| dd/mon/yy

time_literal ::=
{ t 'hh:mi:ss'}|mm:mi:ss[:mls]
"""



# 단계 2: 문법을 적용하는 로짓 처리기 작성

grammar = IncrementalGrammarConstraint(grammar_str,
                                       "timestamp_literal",
                                       pipe.tokenizer)
grammar_processor = GrammarConstrainedLogitsProcessor(grammar)



# 단계 3: 로짓 처리 적용

results = pipe(input_message,
                max_new_tokens=256,
                do_sample=False,
                logits_processor=[grammar_processor])



# 옵션 2: 표준 데이터 형식 사용

response = client.chat.completions.create(
        model=MODEL_ID,
        messages=input_message,
        response_format={"type", "json_object"}
)



# 옵션 3: 사용자가 지정한 스키마 사용

"schema": {
        "type": "object",
        "properties": {
            "quantity": {
                "type": "integer",
                "description": "품목 구매 개수"
            },
            "name": {
                "type": "string",
                "description": "구매한 품목의 이름",
            }
        },
        "additionalProperties": false,
        "required": {
            "quantity", "name"
        }
    }



@dataclass
class LineItem:
    description: str
    quantity: int
    amount: float

@dataclass
class Receipt:
    items: list[LineItem]
    total_amount: float



response = client.models.generate_content(
    model='gemini-2.0-flash',
    contents=[f"이미지에 담긴 영수증을 파싱하세요.", image],
    config={
        'response_mime_type': 'application/json',
        'response-schema': Receipt,
    },
)



import json
data_obj = json.loads(
    response.text,
    object_hook=lambda args: Recipt(**args)
)