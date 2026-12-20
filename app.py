from flask import Flask
import platform
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>Merhaba! 👋</h1>
    <p>Bu uygulama <b>GitHub Codespaces</b> üzerinde, bulutta çalışıyor.</p>
    <p>İşletim sistemi: {platform.system()} {platform.release()}</p>
    <p>CPU çekirdek sayısı: {os.cpu_count()}</p>
    <p><a href="/hakkinda">Hakkında</a></p>
    """

@app.route("/hakkinda")
def hakkinda():
    return "<h2>Bulut Bilişim dersi projesi - Hasan Eleyvi</h2>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)