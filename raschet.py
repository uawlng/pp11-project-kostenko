import pandas as pd

zamer = pd.DataFrame({
    'Повтор': [1, 2, 3],
    'Отклик, мс': [180, 190, 200],
    'Запросы к БД, шт.': [4, 4, 4]
})
zamer.to_excel('zamer.xlsx', index=False, sheet_name='Повторы')
print('zamer.xlsx перезаписан')