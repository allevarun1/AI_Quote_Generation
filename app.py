from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

# Load text generation model
generator = pipeline(
    "text-generation",
    model="gpt2",
    max_new_tokens=40
)

@app.route("/", methods=["GET", "POST"])
def home():
    quote = ""

    if request.method == "POST":
        topic = request.form.get("topic")

        prompt = f"Give me a short inspirational quote about {topic}:"
        result = generator(prompt)

        quote = result[0]["generated_text"]

    return render_template("index.html", quote=quote)

if __name__ == "__main__":
    app.run(debug=True)



type = ""