import os
from flask import Flask, render_template, request
import google.generativeai as genai
from dotenv import load_dotenv

# Muat environment variables (untuk lokal)
load_dotenv()

app = Flask(__name__)

# Konfigurasi API Key (Ambil dari Environment Variable Render/Lokal)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)

# Gunakan model yang cepat
model = genai.GenerativeModel('gemini-1.5-flash')

@app.route('/', methods=['GET', 'POST'])
def home():
    analisis = None
    jawaban_user = ""

    if request.method == 'POST':
        jawaban_user = request.form.get('jawaban_user')

        if jawaban_user:
            try:
                # Prompt Engineering: Instruksi ke AI
                prompt = f"""
                Bertindaklah sebagai Asesor Profesional. 
                Analisis jawaban user ini: "{jawaban_user}"

                Berikan output dalam format HTML sederhana (gunakan tag <p> dan <strong>):
                1. Skor (1-100)
                2. Analisis Kekuatan
                3. Area Pengembangan
                """

                response = model.generate_content(prompt)
                analisis = response.text
            except Exception as e:
                analisis = f"Maaf, terjadi kesalahan koneksi ke AI: {str(e)}"

    return render_template('index.html', hasil=analisis, jawaban=jawaban_user)

if __name__ == '__main__':
    # Port disesuaikan agar cocok dengan Render
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)