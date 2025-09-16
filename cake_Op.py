from flask import Flask,render_template,redirect,request,url_for
import mysql.connector
from werkzeug.utils import secure_filename


app = Flask(__name__)
con = mysql.connector.connect(host="localhost",user="root",password="@Hitesh49",database="MyCakeShopdb")
def addCake():
    if request.method == "GET":
        sql = "select * from category"
        cursor = con.cursor()
        cursor.execute(sql)
        cats = cursor.fetchall()       
        return render_template("addCake.html",cats=cats)
    else:
        cake_name = request.form["cake_name"]        
        description = request.form["description"]
        price = request.form["price"]
        cid = request.form["cid"]
        f = request.files['image_url'] 
        filename = secure_filename(f.filename)
        filename = "static/Images/"+f.filename
        #This will save the file to the specified location
        f.save(filename)
        filename = "Images/"+f.filename
        cursor = con.cursor()
        sql = '''insert into cake 
        (cake_name,description,price,image_url,cid) values 
        (%s,%s,%s,%s,%s)'''
        val = (cake_name,description,price,filename,cid)
        cursor.execute(sql,val)
        con.commit()
        return redirect(url_for("showAllCakes"))

def showAllCakes():
    sql = "select * from cat_cake_vw"
    cursor = con.cursor()
    cursor.execute(sql)
    cakes = cursor.fetchall()    
    return render_template("showAllCakes.html",cakes=cakes)