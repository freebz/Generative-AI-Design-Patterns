# 프런티어 모델의 미세조정

training_file = client.files.create(
    file=open("training_data.jsonl", "rb"),
    purpose="fine-tune"
)



job = client.fine_tuning.jobs.create(
    training_file=training_file.id,
    model="gpt-3.5-turbo"  # 미세조정할 기반 모델
)



job_status = client.fine_tuning.jobs.retrieve(job.id)
if job_status.status == 'succeeded':
    print(f"Model ID: {job_status.fine_tuned_model}")



completion = client.chat.completions.create(
    model=job_status.fine_tuned_model,  # 미세조정된 모델을 사용한다.
    messages=messages
)
print(completion.choices[0].message.content)