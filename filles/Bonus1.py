import pandas as pd

df = pd.DataFrame({
    'ПІБ': ['Алекс', 'Боб', 'Карл', 'Дима', 'Егор'],
    'Зріст': [180, 175, 185, 190, 170],
    'Вага': [75, 82, 90, 68, 88]
}, index=['f', 'g', 'h', 'i', 'j'])

limit = 80
count = (df['Вага'] > limit).sum()

print(f"Кількість людей вагою > {limit}: {count}")