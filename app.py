import os
from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

# --- BURAYA DİKKAT ---
api_key = os.getenv("GEMINI_API_KEY")  

if not api_key or api_key == "":
    print("HATA: API Anahtarı hala boş! Lütfen tırnak içine anahtarını yaz.")

# Google GenAI Client oluştur
client = genai.Client(api_key=api_key)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/find-recipes', methods=['POST'])
def find_recipes():
    try:
        data = request.get_json()
        malzemeler = data.get('ingredients', '')
        ogun = data.get('meal_type', '')
        
        if not malzemeler:
            return jsonify({'error': 'Malzemeler boş olamaz!'}), 400
        
        prompt = f"Sana vereceğim {malzemeler} malzemeleri ile bana {ogun} için detaylı bir tarif oluştur. Tarif adı, malzemeler listesi ve adım adım yapılışını içersin."
        
        # gemini-2.0-flash modelini kullan
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        
        tarif_sonucu = response.text
        
        return jsonify({'recipes': tarif_sonucu})
        
    except Exception as e:
        return jsonify({'error': f'Hata oluştu: {str(e)}'}), 500

if __name__ == "__main__":
    app.run(debug=True)
