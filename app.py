from flask import Flask,render_template,request,session,redirect,url_for
from pymongo import MongoClient
#from werkzeug.utils import secure_filename   
##from bson import ObjectId
#from datetime import datetime
import os

api=Flask(__name__)
api.secret_key="1234567890"

cluster=MongoClient("mongodb://127.0.0.1:27017")
db=cluster['insurance']
uregister=db['user']
adregister=db['admin-life']



@api.route("/")
def index():
    print("hellow")
    return render_template("index.html")
@api.route("/ureg")
def ureg():
    return render_template("login.html")

@api.route("/ulog")
def ulog():
    return render_template("signup.html")

@api.route("/adminlogin",methods=['post'])
def adminlog():
    admin_username = "admin"
    admin_password = "password1234"
    uname = request.form.get("username")
    upass = request.form.get("password")
    print(uname,upass)
    if uname == admin_username and upass == admin_password:
        return render_template("login.html")
    return render_template("login.html",status="Invalid Credentials")

@api.route("/userregister",methods=['post'])
def userregister():
    uemail=request.form.get("email")
    uname=request.form.get("username")
    upass=request.form.get("password")
    print(uname,uemail,upass)
    user = uregister.find_one({"username": uname})
    if user:
        return render_template("login.html",status="User Allready Existed")
    uregister.insert_one({"username": uname,"email": uemail,"password": upass})
    return render_template("login.html",status1="Registration Successful")





if __name__=="__main__":
    api.run(port=5000,debug=True)