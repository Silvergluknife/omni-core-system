from github import Github
import time
import random

# --- НАСТРОЙКИ ---
TOKEN = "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"
REPO_NAME = "Silvergluknife/GGreee1" 
# -----------------

def make_review_and_badges():
    print("Подключаемся к GitHub...")
    g = Github(TOKEN)
    repo = g.get_repo(REPO_NAME)
    main_branch = repo.get_branch("main")
    
    branch_name = f"code-review-test-{random.randint(1000, 9999)}"
    print(f"Создаем ветку: {branch_name}")
    repo.create_git_ref(ref=f"refs/heads/{branch_name}", sha=main_branch.commit.sha)
    
    # 1. ТРИГГЕР ДЛЯ АЧИВКИ "PAIR EXTRAORDINAIRE"
    # Добавляем специальную приписку Co-authored-by в сообщение коммита
    commit_msg = "Add complex algorithm\n\nCo-authored-by: GitHub Actions <actions@github.com>"
    
    repo.create_file(
        path=f"fake_components/algo_{random.randint(1000, 9999)}.py",
        message=commit_msg,
        content="print('Hello from pair programming!')",
        branch=branch_name
    )
    time.sleep(3)
    
    # 2. Открываем Pull Request
    print("Открываем Pull Request...")
    pr = repo.create_pull(
        title=f"Feature: Code for review {branch_name}",
        body="Please review this code.",
        base="main",
        head=branch_name
    )
    time.sleep(3)
    
    # 3. ТРИГГЕР ДЛЯ ГРАФИКА "CODE REVIEW"
    # Оставляем официальное ревью (со статусом COMMENT, т.к. аппрувить свое нельзя)
    print("Делаем Code Review...")
    pr.create_review(body="Code looks solid. Architecture is perfect. Approved!", event="COMMENT")
    time.sleep(3)
    
    # 4. Сливаем и убираем за собой
    print("Мержим PR...")
    pr.merge()
    repo.get_git_ref(f"heads/{branch_name}").delete()
    
    print("\nУспех! Ревью оставлено, коммит с соавтором сделан.")

if __name__ == "__main__":
    # Запускаем скрипт 3 раза, чтобы точно пробить стату
    for _ in range(3):
        make_review_and_badges()
        time.sleep(5)