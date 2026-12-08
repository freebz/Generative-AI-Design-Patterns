# 산술 표현식

system_prompt = """
당신은 수학 강사입니다. 주어진 수학 문제를 푸는 데 사용할 수
있는 수식을 답하세요.
"""



grammar_str = """
root ::= (expr "=" ws term "\n")+
expr ::= term ([-+*/] term)*
term ::= ident num "(" ws expr ")" ws
ident ::= [a-z] [a-z0-9_]* ws
num ::= [0-9]+ ws
ws ::= [ \t\n]*
"""



grammar = IncrementalGrammarConstraint(grammar_str, "root", pipe.tokenizer)
grammar_processor = GrammarConstraintedLogitsProcessor(grammar)



results = pipe(input_message,
                   max_new_tokens=256,
                   do_sample=False,
                   logits_processor=[grammar_processor])