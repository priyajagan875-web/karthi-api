from flask import Flask, jsonify, request
app = Flask(__name__)
karthi = []
@app.get("/health")
def health():
    return jsonify(status="ok")
@app.get("/karthi")
def get_karthi():
     return jsonify(karthi)
@app.post("/karthi")
def add_note():
    note = {"id": len(karthi) + 1, "text": request.json["text"]}
    karthi.append(note)
    return jsonify(note), 201
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)