from flask import Flask,render_template,redirect,request,url_for
import mysql.connector


con = mysql.connector.connect(host="localhost",user="root",password="@Hitesh49",database="MyCakeShopdb")
def addCategory():
    if request.method == "GET":
        return render_template("addCategory.html")
    else:
        cat_name = request.form["cat_name"]        
        cursor = con.cursor()
        sql = "insert into category (cat_name) values (%s)"
        val = (cat_name,)
        cursor.execute(sql,val)
        con.commit()
        return redirect(url_for("showAllCategories"))
    
def showAllCategories():
    sql = "select * from category"
    cursor = con.cursor()
    cursor.execute(sql)
    cats = cursor.fetchall()    
    return render_template("showAllCategories.html",cats=cats)

def editCategory(cid):
    if request.method=="GET":
        sql="select * from category where cid = %s"
        Val=(cid,)
        cursor=con.cursor()
        cursor.execute(sql,Val)
        cat=cursor.fetchone()
        return render_template("editCategory.html",cat=cat)
    else:
        sql="update category set cat_name=%s where cid=%s"
        cname=request.form["cname"]
        Val=(cname,cid)
        cursor=con.cursor()
        cursor.execute(sql,Val)
        con.commit()
        return redirect(url_for("showAllCategories"))
    
def deleteCategory(cid):
    if request.method == "GET":
        return render_template("deleteCategory.html")
    else:
        action=request.form["action"]
        if action=="Yes":
            #we need to delete
            sql="delete from category where cid=%s"
            val=(cid,)
            cursor=con.cursor()
            cursor.execute(sql,val)
            con.commit()
        
        return redirect(url_for("showAllCategories"))
    