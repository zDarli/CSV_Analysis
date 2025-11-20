# CSV Analysis  
  
Проект представляет собой консольный инструмент для агрегации данных из нескольких CSV-файлов и генерации отчётов.  
Реализован отчёт average performance по позициям с сортировкой по убыванию.  
  
Данные читаются из одного или нескольких CSV-файлов, объединяются в память и передаются в выбранный отчёт.   
Архитектура сделана так, что добавить новый отчёт можно, создав модуль в reports/ и зарегистрировав   
функцию в реестре REPORTS (в reports/__init__.py).  
  
## Запуск  
  
Пример запуска с двумя файлами:  
  
`python main.py --files employees1.csv employees2.csv --report performance`  
  
Вывод формируется в виде таблицы.  
  
## Добавление нового отчёта  
  
Создать файл в reports/, например skills.py.  
  
Реализовать функцию вида:  
  
`def build_skills_report(rows): ...`  
  
Зарегистрировать отчёт в reports/__init__.py:  
  
```  
from .skills import build_skills_report  
  
REPORTS["skills"] = (build_skills_report)  
```  
  
## Тесты  
  
Бизнес-логика покрыта юнит-тестами (pytest):  
– чтение CSV (read_csv_files)  
– расчёт среднего значения и сортировки (build_performance_report)