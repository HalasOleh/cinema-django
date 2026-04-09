роект — база фільмів для навчального прикладу з використанням Django і PostgreSQL.

---

## 📌 Версії

- Python: 3.11  
- Django: 4.2.1  
- PostgreSQL: 15+  

---

## 🛠 Як запустити проект

1. Клонувати репозиторій:

```bash
git clone <URL_твого_репозиторію>
cd <назва_проекту>

Всі секрети (SECRET_KEY, DB_PASSWORD) перенесені у `.env` файл.  
Django зчитує їх через `python-dotenv`:

```python
from dotenv import load_dotenv
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")