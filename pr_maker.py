from github import Github
import time
import random

# --- НАСТРОЙКИ ---
# Вставь сюда тот же самый токен, который ты делал для Issues
TOKEN = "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"
REPO_NAME = "Silvergluknife/GGreee1" 

# Сколько PR хотим сделать? (2 шт. дадут бронзовый Pull Shark, 16 - серебряный)
# Давай сделаем 3 для начала, чтобы получить бронзу и выровнять график.
PR_COUNT = 17 
# -----------------

def make_prs():
    print("Подключаемся к GitHub...")
    g = Github(TOKEN)
    repo = g.get_repo(REPO_NAME)
    
    # Получаем актуальное состояние ветки main
    main_branch = repo.get_branch("main")
    
    for i in range(PR_COUNT):
        # Генерируем уникальное имя ветки
        branch_name = f"feature-update-{random.randint(1000, 9999)}"
        print(f"\n[{i+1}/{PR_COUNT}] Создаем ветку: {branch_name}")
        
        # 1. Создаем новую ветку от main
        repo.create_git_ref(ref=f"refs/heads/{branch_name}", sha=main_branch.commit.sha)
        
        # 2. Создаем фейковый файл в этой новой ветке (чтобы Git увидел изменения)
        file_path = f"fake_components/module_{random.randint(1000, 9999)}.txt"
        repo.create_file(
            path=file_path,
            message=f"Add new module {i+1}",
            content=f"Auto-generated content for Pull Request {i+1}",
            branch=branch_name
        )
        
        time.sleep(2) # Небольшая пауза, чтобы GitHub успел обработать файл
        
        # 3. Открываем Pull Request
        print("Открываем Pull Request...")
        pr = repo.create_pull(
            title=f"Feature: Add new module {branch_name}",
            body="Автоматический PR для выравнивания статистики и получения ачивок.",
            base="main",
            head=branch_name
        )
        
        time.sleep(2)
        
        # 4. Сливаем PR (Merge) - вот это даст нам значки!
        print("Мержим (сливаем) PR...")
        pr.merge()
        
        # 5. Удаляем ветку за собой (как делают профи, чтобы не мусорить)
        ref = repo.get_git_ref(f"heads/{branch_name}")
        ref.delete()
        print("Ветка удалена. Отдыхаем 5 секунд перед следующим...")
        time.sleep(5)
        
    print("\nУспех! PR созданы и слиты. Иди проверять профиль!")

if __name__ == "__main__":
    make_prs()