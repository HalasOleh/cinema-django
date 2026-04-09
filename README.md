# Cinema Django Project

Проект — база фільмів для навчального прикладу з використанням Django і PostgreSQL.

---

## 📌 Версії

- Python: 3.11  
- Django: 4.2.1  
- PostgreSQL: 15+  

---

## 🛠 Як запустити проект

1. Клонувати репозиторій:

```bash
git clone https://github.com/HalasOleh/cinema-django.git
cd cinema-django

Опис моделей
Genre – жанри фільмів (Action, Drama, Comedy тощо)
Director – режисери (ім’я, прізвище)
Movie – фільми (назва, рік, рейтинг, жанр, режисер, доступність)
Review – відгуки на фільми (оцінка, текст, зв’язок з Movie)

Всі секрети (SECRET_KEY, DB_PASSWORD) перенесені у `.env` файл.  
Django зчитує їх через `python-dotenv`:

```python
from dotenv import load_dotenv
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")