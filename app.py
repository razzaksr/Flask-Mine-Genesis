from flask import Flask,jsonify,render_template, request, redirect,session
from db import *

app=Flask(__name__)
# configuring mongodb
app.secret_key='razak'

# routes
@app.route("/",methods=['GET'])
def viewAll():
    # return jsonify(data)
    return render_template('view.html',data=data)
@app.route("/edit/<name>", methods=['GET','POST'])
def editing(name):
    if request.method == 'GET':
        for each in data:
            if each['pro-name'] == name: 
                return render_template('edit.html',found=each)
    else:
        # print(name,"after post")
        for each in data:
            if each['pro-name'] == name: 
                each['pro-available'] = request.form['pro-available']
                each['pro-price'] = int(request.form['pro-price'])
                return redirect("/")
@app.route('/delete/<name>',methods=['GET'])
def deletion(name):
    global data
    data = [each for each in data if each['pro-name']!=name]
    return redirect("/")

if __name__=="__main__":
    app.run(debug=True,port=9988)