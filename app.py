from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>FastAPI ECS Demo</title>
        <style>
            body {
                background: linear-gradient(135deg, #1e3c72, #2a5298);
                font-family: Arial, sans-serif;
                color: white;
                text-align: center;
                padding-top: 100px;
            }

            .container {
                background: rgba(255,255,255,0.1);
                padding: 40px;
                border-radius: 15px;
                width: 60%;
                margin: auto;
                box-shadow: 0 8px 20px rgba(0,0,0,0.3);
            }

            h1 {
                font-size: 42px;
            }

            h2 {
                color: #ffd700;
            }

            p {
                font-size: 20px;
            }

            .badge {
                display: inline-block;
                background: #28a745;
                padding: 10px 20px;
                border-radius: 20px;
                margin-top: 20px;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="container">
          <h1> Flask App Running on ECS!</h1>
            <h2>Version 2 (changes done as per anjali )</h2>

            <p>
                Docker + GitHub Actions + ECR + ECS Fargate + ALB
            </p>

            <div class="badge">
                CI/CD Pipeline Active 
            </div>

            <p style="margin-top:30px;">
                Built by Pradnya Kapadne
            </p>
        </div>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)