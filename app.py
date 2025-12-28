from flask import Flask, render_template, request, redirect, url_for

import sqlite3

from pymongo import MongoClient

app = Flask(__name__)

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

#cursor.execute('CREATE TABLE Laptop (Asset_Number CHAR(255), Model CHAR(255), Rack_ID CHAR(255));')
#cursor.execute('CREATE TABLE Smartphone (Asset_Number CHAR(255), Model CHAR(255), Rack_ID CHAR(255));')
#cursor.execute('CREATE TABLE Monitor (Asset_Number CHAR(255), Model CHAR(255), Rack_ID CHAR(255));')
#cursor.execute('CREATE TABLE StandardMobile (Asset_Number CHAR(255), Model CHAR(255), Rack_ID CHAR(255));')
#cursor.execute('CREATE TABLE iPad (Asset_Number CHAR(255), Model CHAR(255), Rack_ID CHAR(255));')
conn.commit()

# Laptop is position 0
# Smartphone is position 1
# Monitor is position 2
# StandardMobile is position 3
# iPad is position 4

category_list = list(cursor.execute("SELECT name FROM sqlite_master WHERE type='table';"))
single_category = list(category_list[4])
print(single_category[0])

@app.route("/")
def index():
    items = cursor.fetchall()
    return render_template("index.html",items=items)

@app.route("/add_item", methods=["POST"])
def add_item():
    category = str(input("Enter category:"))
    asset_number = str(input("Enter asset number: "))
    model = str(input("Enter model: "))
    rack_id = str(input("Enter rack ID: "))

    category_list = list(cursor.execute("SELECT name FROM sqlite_master WHERE type='table';"))
    for i in range(0,len(category_list)):
        print(category_list[i][0])
        print(category)
        if category_list[i][0] == category:
            cursor.execute(f"INSERT INTO {category} (Asset_Number, Model, Rack_ID) VALUES ('{asset_number}', '{model}', '{rack_id}');")
            conn.commit()
    

print(add_item())









