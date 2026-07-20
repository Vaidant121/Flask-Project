# from flask import Flask, render_template, request, redirect, url_for
# from flask_pymongo import PyMongo
# from bson.objectid import ObjectId
# from pymongo import MongoClient
# app = Flask(__name__)
# mongo = PyMongo(app)
# app.config["MONGO_URI"] = "mongodb+srv://Vaidant:1234@cluster1.yvhuw94.mongodb.net/?appName=Cluster1"

# # Create a new client and connect to the server
# mongo = PyMongo(app)
# @app.route("/", methods=["GET", "POST"])
# def index():
#     error = None
#     if request.method == "POST":
#         name = request.form.get("name")
#         email = request.form.get("email")

#         try:
#             mongo.db.users.insert_one({"name": name, "email": email})
#             return redirect(url_for("success"))
#         except Exception as e:
#             error = str(e)

#     return render_template("form.html", error=error)

# @app.route("/success")
# def success():
#     return render_template("success.html")

# # Send a ping to confirm a successful connection
# # try:
# #     client.admin.command('ping')
# #     print("Pinged your deployment. You successfully connected to MongoDB!")
# # except Exception as e:
#     # print(e)

# # @app.route('/')
# # def home():
# #   name="Vaidant Gupta"
# #   return render_template("doc.html", user=name)


# # @app.route('/add/<a>/<b>')
# # def add(a,b):
# #   answer =int(a)+int(b)
# #   result={
# #     'ans':answer
# #   }
# #   return result

# # @app.route('/api')
# # def name():
# #   name=request.values.get('name')
# #   Lname=request.values.get('Lname')
# #   age=request.values.get('age')
#   # result={
#   #   'First name':name,
#   #   'Last name': Lname,
#   #   'age':age
#   # }
#   # return result

#   # age=int(age)
#   # if age>18:
#   #   return "ab to bdi hogyi gand mrane lyk hogyi " + name
  
#   # else:
#   #   return " tu to rand nikli"
  
#   # declartion in web using syntax http://127.0.0.1:5000/api?age=20&name=sushma&Lname=Pandey


# # if __name__=='__main__':
# #   app.run(debug=True)





















#   # if age>18:
#   #   return "ab to bdi hogyi gand mrane lyk hogyi " + name
  
#   # else:
#   #   return " tu to rand nikli"




from flask import Flask, render_template, request, redirect, url_for
from flask_pymongo import PyMongo

app = Flask(__name__)

# ✅ Set your Atlas URI here
app.config["MONGO_URI"] = "mongodb+srv://Vaidant:1234@cluster1.yvhuw94.mongodb.net/myDatabase?retryWrites=true&w=majority"

# Initialize PyMongo
mongo = PyMongo(app)

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        try:
            mongo.db.users.insert_one({"name": name, "email": email})
            return redirect(url_for("success"))
        except Exception as e:
            error = str(e)
    return render_template("form.html", error=error)

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
