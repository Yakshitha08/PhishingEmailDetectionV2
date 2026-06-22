from flask import Flask,render_template,request
from detector import analyze_email

app=Flask(__name__)

@app.route('/',methods=['GET','POST'])
def home():
    result=None
    if request.method=='POST':
        result=analyze_email(request.form['email'])
    return render_template('index.html',result=result)

if __name__=='__main__':
    app.run(debug=True)
