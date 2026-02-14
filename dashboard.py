from flask import Flask, render_template_string
import hashlib
import subprocess

app = Flask(__name__)

LOG_FILE = "system.log"

def get_hash():
    with open(LOG_FILE, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def get_blockchain_hash():
    try:
        with open("stored_hash.txt", "r") as f:
            return f.read().strip()
    except:
        return "Unavailable"

@app.route("/")
def home():
    current_hash = get_hash()
    blockchain_hash = get_blockchain_hash()

    status = "Logs are intact ✅" \
        if current_hash == blockchain_hash \
        else "Tampering detected ❌"

    html = """
<html>
<head>
    <title>SOC Dashboard</title>

    <script>
        // Refresh page every 5 seconds
        setTimeout(function(){
           window.location.reload(1);
        }, 5000);
    </script>

</head>

<body>
    <h1>SOC Log Integrity Dashboard</h1>

    <h3>Current Log Hash:</h3>
    <p>{{current_hash}}</p>

    <h3>Blockchain Hash:</h3>
    <p>{{blockchain_hash}}</p>

    <h2>Status: {{status}}</h2>

    <p>Dashboard auto-refreshes every 5 seconds.</p>
</body>
</html>
"""

    return render_template_string(
        html,
        current_hash=current_hash,
        blockchain_hash=blockchain_hash,
        status=status
    )

app.run(debug=True)
