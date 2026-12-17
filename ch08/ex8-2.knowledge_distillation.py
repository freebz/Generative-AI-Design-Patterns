# 옵션 1: 증류

# 훈련 과정

with torch.no_grad():
    teacher_outputs = self.teacher_model(**inputs)
    teacher_logits = teacher_outputs.logits



student_outputs = model(**inputs)
student_logits = student_outputs.logits



task_loss = student_outputs.loss



student_logits = student_logits / self.temperature
teacher_logits = teacher_logits / self.temperature



# 유사도 측정

distillation_loss = torch.nn.functional.kl_div(
    torch.log_softmax(student_logits, dim=-1),
    torch.softmax(teacher_logits, dim=-1),
    reduction='batchmean'
) * (self.temperature ** 2)



loss = (1 - self.alpha) * task_loss + self.alpha * distillation_loss



# 젬마의 증류

def add_task(self,
             title: str,
             description: str,
             tags: Optional[List[str]] = None
             ) -> Task:
    """
    할 일 목록에 새 작업을 추가한다.

    Args:
    title: 작업의 제목.
    description: 작업에 대한 설명.
    tags: 작업에 대한 태그의 Optional[List[str]]. None이면 태그가 포함되지 않는다.
    """
    task = Task(id=self.next_id, title=title, description=description, tags=tags)
    self.tasks[task.id] = task
    self.next_id += 1
    logger.info(f"작업 추가됨: {task.title} (ID: {task.id})")
    return task