from flask import Flask, render_template
import pandas as pd
import os
app = Flask(__name__, template_folder="templates")

@app.route("/")
def dashboard():

    file_path = "data/traffic_logs.csv"

    if os.path.exists(file_path):

        try:
        
            df = pd.read_csv(file_path)


            data = df.tail(20).to_dict(orient="records")

        except Exception as e:
            print("Error reading CSV:", e)
            data = []

    else:
        data = []
    return render_template("dashboard.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)