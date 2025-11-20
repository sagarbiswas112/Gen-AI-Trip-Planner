#api_key = AIzaSyC4JZP6eJLVJiz8zlO1kjrpSmSMgLBK1vA

from flask import Flask, render_template, request
from google import genai
app = Flask(__name__)
client = genai.Client(api_key="AIzaSyC4JZP6eJLVJiz8zlO1kjrpSmSMgLBK1vA")

@app.route('/', methods=['GET', 'POST'])
def home_view():
    if request.method == 'GET':
        return render_template("input.html")
    elif request.method == 'POST':
        location = request.form['location']
        budget = request.form['budget']
        days = request.form['days']
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"I want travel to {location}, having a budget of {budget} for {days} days, give me an itinerary plan for the trip, mandatorily make it in html format"
        )
        return render_template("result.html", response = response.text)

if __name__ == '__main__':
    app.run(debug=True)