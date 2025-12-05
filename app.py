from flask import Flask, render_template, request
import requests
from models import Weather

app = Flask(__name__)

API_KEY = '330a1141be4788bcbe4fd6c915fa7762'


@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    if request.method == 'POST':
        city = request.form['city']
        url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}'
        res = requests.get(url)
        if res.status_code == 200:
            data = res.json()
            temp = data['main']['temp']
            icon = data['weather'][0]['icon']

            weather = Weather.create(
                city=city,
                temperature=temp,
                weather_icon=icon
            )
            weather_data = weather
        else:
            weather_data = 'خطا در دریافت اطلاعات'

    return render_template('index.html', weather=weather_data)


if __name__ == '__main__':
    app.run(debug=True)
