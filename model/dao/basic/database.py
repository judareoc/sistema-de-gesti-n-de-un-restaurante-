# infrastructure/dao/basic/database.py

from peewee import SqliteDatabase

db = SqliteDatabase('restaurant.db')