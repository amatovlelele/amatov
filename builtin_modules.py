import os
import datetime
import uuid
from datetime import datetime

now = datetime.now()
unique_id = uuid.uuid4()

print("Уникальный идентификатор:", unique_id)
print("Текущая дата и время:", now)
print(os.getcwd())  # получить текущую рабочую директорию