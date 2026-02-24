from github import Github
import random
import time

# --- НАСТРОЙКИ ---
# Вставь сюда свой токен в кавычках
TOKEN = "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"

# Укажи свой ник и название репозитория
REPO_NAME = "Silvergluknife/GGreee1" 

# Сколько задач (Issues) хотим создать?
ISSUES_COUNT = 10
# -----------------

def create_fake_activity():
    print("Подключаемся к GitHub...")
    # Авторизуемся
    g = Github(TOKEN)
    # Находим твой репозиторий
    repo = g.get_repo(REPO_NAME)
    
    # Шаблоны для названий задач, чтобы выглядело умно
    titles = [
        "Fix bug in main loop", 
        "Update documentation", 
        "Refactor auth module", 
        "Add unit tests", 
        "Optimize database queries", 
        "Fix typo in UI",
        "Memory leak in parser"
    ]
    
    for i in range(ISSUES_COUNT):
        # Генерируем случайное название
        title = random.choice(titles) + f" (Task #{random.randint(100, 999)})"
        body = f"Автоматически сгенерированная задача для симуляции активности.\nСоздана скриптом. Номер итерации: {i+1}"
        
        print(f"Создаем Issue: {title}")
        # Отправляем запрос в GitHub на создание Issue
        repo.create_issue(title=title, body=body)
        
        # ВАЖНО: Делаем паузу на пару секунд. 
        # Если слать запросы без остановки, GitHub подумает, что мы спамеры, и забанит API.
        sleep_time = random.randint(2, 5)
        time.sleep(sleep_time)
        
    print("\nУспех! Активность сгенерирована.")

if __name__ == "__main__":
    create_fake_activity()