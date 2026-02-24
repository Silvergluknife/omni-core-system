import os
import subprocess
import random
from datetime import datetime, timedelta

# --- НАСТРОЙКИ ---
# Укажи период, который хочешь закрасить
START_DATE = datetime(2023, 12, 25)
END_DATE = datetime(2024, 2, 14)
# -----------------

def make_commit(commit_date):
    """Создает пустой коммит с подмененной датой"""
    date_str = commit_date.strftime('%Y-%m-%dT%H:%M:%S')
    
    env = os.environ.copy()
    env['GIT_AUTHOR_DATE'] = date_str
    env['GIT_COMMITTER_DATE'] = date_str
    
    subprocess.run(
        ['git', 'commit', '--allow-empty', '-m', f'Random activity for {date_str}'],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

def generate_activity():
    """Генерирует коммиты со случайной плотностью"""
    current_date = START_DATE
    total_commits = 0
    
    while current_date <= END_DATE:
        # 1. С вероятностью 20% оставляем день пустым (без коммитов)
        if random.random() > 0.20: 
            
            # 2. Выбираем количество коммитов с учетом "весов"
            # Чаще выпадают 1-3 коммита, редко — плотные дни по 8-15 коммитов
            commits_today = random.choices(
                population=[1, 2, 3, 5, 8, 12, 15], 
                weights=[30, 25, 20, 10, 8, 4, 3], 
                k=1
            )[0]
            
            for _ in range(commits_today):
                # Раскидываем коммиты на случайное время внутри этого дня
                random_hour = random.randint(0, 23)
                random_minute = random.randint(0, 59)
                commit_time = current_date + timedelta(hours=random_hour, minutes=random_minute)
                
                make_commit(commit_time)
                total_commits += 1
                
        print(f"Обработан день: {current_date.strftime('%Y-%m-%d')}")
        current_date += timedelta(days=1)
        
    print(f"\nУспех! Сгенерировано коммитов: {total_commits}. График будет выглядеть очень естественно.")

if __name__ == "__main__":
    if not os.path.exists('.git'):
        print("Ошибка: Сначала выполните 'git init' в этой папке.")
    else:
        print("Начинаем генерацию активности (подождите немного)...")
        generate_activity()
        print("Готово! Теперь делайте git push.")