# 옵션 2: 모델 미세조정

training_file = client.files.create(
    file=open('fine_tuning_dataset.jsonl", "rb'),
    purpose="file-tune"
)

job = client.fine_tuning.create(
    training_file=training_file.id
    model="gpt-3.5-turbo"  # 미세조정할 기반 모델
)



while True:
    job_status = client.fine_tuning.jobs.retrieve(job.id)
    if job_status.status in ['succeeded', 'failed']:
        break



completion = client.chat.completions.create(
    model=job_status.fine_tuned_model,  # 미세조정된 모델을 사용한다.
    messages=messages
)
print(completion.choices[0].message.content)