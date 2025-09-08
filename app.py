from flask import Flask, render_template, request
import pickle
import re

app = Flask(__name__)

vector = pickle.load(open("vectorizer.pkl", "rb"))
model = pickle.load(open("phising.mnb.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url")
        print(url)

        cleaned_url = re.sub(r'^https?://(www\.)?', '', url)  # Remove http:// or https://
        print(cleaned_url)
        
        predict = model.predict(vector.transform([cleaned_url]))[0]
        print(predict)

        if predict == 'bad':
            predict = "This is a Phishing Website !!"
        elif predict == 'good':
            predict = "This is a Legitimate Website !!"
        else:
            predict = "Something went wrong"

        return render_template("index.html", predict=predict)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
