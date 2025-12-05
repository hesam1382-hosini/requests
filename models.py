from peewee import *
from datetime import datetime

db = SqliteDatabase('weather.db')


class Weather(Model):
    city = CharField()
    temperature = FloatField()
    weather_icon = CharField()
    date_fetched = DateTimeField(default=datetime.now)

    class Meta:
        database = db


db.connect()
db.create_tables([Weather], safe=True)
