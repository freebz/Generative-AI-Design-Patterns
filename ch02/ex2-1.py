# Transformers 라이브러리

from transformers import pipeline
MODEL_ID = "meta-llama/Llama-3.2-3B-Instruct"
classifier = pipeline('sentiment-analysis', MODEL_ID)
result = classifier("""생성형 AI 설계 패턴 책에서
멋진 개념들을 많이 배웠어요.
""")