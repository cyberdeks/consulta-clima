from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "872650803e5f839f8d06bcf40a073691"

@app.route('/', methods=['GET', 'POST'])
def home():
    cidade = None
    dados_clima = None

    if request.method == 'POST':
        cidade = request.form.get('cidade')

        url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={API_KEY}&units=metric&lang=pt_br"
        resposta = requests.get(url)
        dados = resposta.json()
        print(dados)

        if resposta.status_code == 200:
            dados_clima = {
                'temperatura': dados['main']['temp'],
                'descricao': dados['weather'][0]['description'],
                'umidade': dados['main']['humidity']
            }
        else:
            dados_clima = "Cidade não encontrada"
    
    return render_template('index.html', cidade=cidade, dados_clima=dados_clima)


if __name__ == '__main__':
    app.run()