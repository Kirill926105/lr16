"""
Веб-сервис для обработки Excel-файлов с продажами
Вариант 5: Отчет по продажам за период
"""
from flask import Flask, request, render_template, send_file
import os
from processor import process_excel_file

app = Flask(__name__)

# Папка для временных файлов
UPLOAD_FOLDER = 'temp_files'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def home():
    """Главная страница с формой"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    """Обработка загруженного файла"""
    
    # Получаем файл из формы
    file = request.files.get('excel_file')
    if not file or file.filename == '':
        return "Ошибка: файл не выбран", 400
    
    # Получаем минимальную сумму
    try:
        min_sum = float(request.form.get('min_sum', 0))
    except:
        return "Ошибка: введите число для минимальной суммы", 400
    
    # Сохраняем файл
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)
    
    try:
        # Обрабатываем файл
        output_path = process_excel_file(file_path, min_sum)
        
        # Отправляем результат пользователю
        return send_file(
            output_path,
            as_attachment=True,
            download_name='report.xlsx'
        )
        
    except Exception as e:
        return f"Ошибка при обработке: {str(e)}", 500
    
    finally:
        # Удаляем временные файлы
        if os.path.exists(file_path):
            os.path.exists(file_path)
            os.remove(file_path)

if __name__ == '__main__':
    print("=" * 50)
    print("Сервис обработки продаж запущен")
    print("Откройте: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)