from flask import Flask, jsonify

import os

app=Flask(__name__)

@app.get("/")
def home():
    print("Home working")
    return jsonify(
        message="Welcome",
        platform="Github Actions",
        runtime="Docker + flask"
    )


@app.get("/health")
def health():
    print("health working")
    return jsonify(status="healthy"), 200

if __name__=="__main__":
    app.run(
        host='0.0.0.0',
        port=int(os.getenv("PORT",5000))
    )