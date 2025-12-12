"""
Модуль для обработки Excel файлов
"""
import pandas as pd
import os

def process_excel_file(input_path, min_amount):
    """
    Основная функция обработки файла
    
    Args:
        input_path: путь к входному файлу
        min_amount: минимальная сумма сделки
    
    Returns:
        путь к обработанному файлу
    """
    
    # 1. Читаем Excel файл
    print(f"Чтение файла: {input_path}")
    df = pd.read_excel(input_path)
    
    # Проверяем нужные колонки
    required = ['Дата', 'Менеджер', 'Сумма сделки']
    for col in required:
        if col not in df.columns:
            raise ValueError(f'В файле нет колонки "{col}"')
    
    # 2. Фильтруем по сумме
    print(f"Фильтрация: оставляем сделки >= {min_amount}")
    filtered = df[df['Сумма сделки'] >= min_amount].copy()
    
    if len(filtered) == 0:
        raise ValueError(f'Нет сделок с суммой >= {min_amount}')
    
    # 3. Добавляем колонку с бонусом (10%)
    filtered['Бонус менеджера'] = filtered['Сумма сделки'] * 0.1
    filtered['Бонус менеджера'] = filtered['Бонус менеджера'].round(2)
    
    # 4. Создаем сводку по менеджерам
    summary = filtered.groupby('Менеджер').agg({
        'Сумма сделки': 'sum',
        'Бонус менеджера': 'sum'
    }).reset_index()
    
    summary.columns = ['Менеджер', 'Общая сумма', 'Общий бонус']
    summary['Общая сумма'] = summary['Общая сумма'].round(2)
    summary['Общий бонус'] = summary['Общий бонус'].round(2)
    
    # 5. Сохраняем в новый Excel файл
    output_path = 'temp_files/report.xlsx'
    
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        filtered.to_excel(writer, sheet_name='Детализация', index=False)
        summary.to_excel(writer, sheet_name='Сводка', index=False)
    
    print(f"Файл сохранен: {output_path}")
    print(f"Сделок обработано: {len(filtered)}")
    print(f"Менеджеров в сводке: {len(summary)}")
    
    return output_path