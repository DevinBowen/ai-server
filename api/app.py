from flask import Flask, request, jsonify
from model_runner import generate_completion

app = Flask(__name__)

@app.route("/complete", methods=["POST"])
def complete():
    data = request.json
    prompt = data.get("prompt", "finish this typescript code: ")
    max_tokens = data.get("max_tokens", 50)

    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400

    try:
        completion = generate_completion(prompt, max_tokens)
        return jsonify({"completion": completion})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # app.run(host="0.0.0.0", port=8000)
    app.run(host="localhost", port=8000)
