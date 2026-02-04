# save this as app.py
from flask import Flask, request, jsonify # request - объект, который содержит информацию о запросе
# (method, headers, args, form, request.json (получает данные в json в теле запроса) )
# jsonify - запаковывает указываемую структуру данных в формат json (форму для http запрос/ответов),
# преобразует Python-словарь или список в строку в формате JSON. Отлично работать со словарями!
from flask import render_template # Используется для отображения HTML-шаблонов. В них можно передавать данные
# для динамического отображения (в нужном формате)
from flask_sqlalchemy import SQLAlchemy
from flask import abort

app = Flask(__name__) # есть ещё описание ниже, зачем нужен __name__, но если коротко, то оно принимает
# Значение '__main__', если запускается программа, где указан __name__. Это позволяет отслеживать и регулировать,
# какие части кода при импортировании выполнять не нужно


cars = []

@app.route("/")
def hello():
    return "Hello, World!"

@app.route("/ping")
def ping():
    return "pong"


@app.route("/trying/text=<inputer>") # по умолчанию и по сути это GET запрос
def trying(inputer): # если назвать test, а не trying, то возникнет ошибка (видимо уже существует функция test)
    return render_template('request.html', name = inputer) # система шаблонов (заготовленных
    # HTML)
# хороша статья на habr'е: habr.com/ru/articles/783574/ Там есть ещё дальше обзор

@app.route("/car/add", methods=["POST"]) # обработка POST запроса и извлечение из него данных
def add_car():
    print("debug: внутри метода POST")
    data = request.json
    mark = data.get('mark')
    color = data.get('color')
    cars.append([mark, color])
    return jsonify({
        "mark": mark,
        "color": color
    }), 201





@app.route("/car/get")
def get_car():
    print("debug: в методе получения автомобиля, список")
    mark = request.args.get('mark', '') # ТОЛЬКО ТАК МЫ ПОЛУЧАЕМ АРГУМЕНТЫ ИЗ СТРОКИ ЗАПРОСА !!!
    for obj in cars:
        if obj[0] == mark:
            response = obj
            return jsonify({
                "mark": response[0],
                "color": response[1]
            }), 200  # преобразование словаря в формат json функцией jsonify и возвращение ответа в формате json
    else:
        abort(404) # abort() возвращает ошибку по её коду. 404 - Nor Found



@app.route('/submit', methods=['POST'])
def submit():
  name = request.form['name']
  return f'Hello, {name}'


# подключение базы данных
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///example.db'
db = SQLAlchemy(app)


##### PUT запрос
@app.route("/car/update-color", methods = ['PUT'])
def update_car():
    mark = request.args.get('mark', '')
    data = request.json
    color = data.get('color')
    for x in cars:
        if x[0] == mark:
            x[1] = color
            return jsonify({
                "mark": mark,
                "color": color
            }), 201
    else:
        abort(404)


##### DELETE запрос
@app.route("/car/delete-by-mark", methods = ['DELETE'])
def delete_car():
    mark = request.args.get('mark', '')
    for x in cars:
        if x[0] == mark:
            cars.remove(x)
            return jsonify({
                "mark": mark
            }), 204
    else:
        abort(404)


if __name__ == '__main__': # конструкции if __name__ == '__main__' позволяет избегать запуска кода
    # внутри этого условия при import'е (from App import *) кода целиком из этой программы в другую
    app.run(debug=True)

# Адрес сайта (URL). Связывает доменное имя сайта с его сервером
# http://127.0.0.1:5000/

#что такое и зачем нужны pytest и flask