# 🌦️ Clima App - Previsão do Tempo com Flask

Aplicação web desenvolvida em Python utilizando o framework Flask, que permite consultar a previsão do tempo em tempo real de qualquer cidade do mundo.

O sistema consome dados da API OpenWeatherMap e exibe informações como temperatura, condição climática e umidade de forma simples e intuitiva.

![Screenshot do projeto](screenshot.jpg)

---

## 🚀 Funcionalidades

* 🔎 Busca de clima por cidade
* 🌡️ Exibição da temperatura em tempo real
* ☁️ Descrição das condições climáticas
* 💧 Exibição da umidade do ar
* ⚠️ Tratamento de erro para cidades inválidas
* 🎨 Interface estilizada com CSS

---

## 🛠️ Tecnologias utilizadas

* Python
* Flask
* HTML5
* CSS3
* Requests
* API OpenWeatherMap

---

## 📁 Estrutura do projeto

```
projeto_clima/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
```

---

## ⚙️ Como executar o projeto

### 1. Clone o repositório

### 2. Acesse a pasta

```
cd projeto_clima
```

### 3. Instale as dependências

```
pip install flask requests
```

### 4. Configure sua API KEY

No arquivo `app.py`, substitua:

```python
API_KEY = "SUA_API_KEY_AQUI"
```

Por sua chave da API OpenWeatherMap.

---

### 5. Execute o projeto

```
python app.py
```

---

### 6. Acesse no navegador

```
http://127.0.0.1:5000/
```

---

## 🌍 API utilizada

Este projeto utiliza a API:

* OpenWeatherMap (https://openweathermap.org/)

---

## 👨‍💻 Autor

Desenvolvido por Werner Krause Soares
Projeto com foco em aprendizado e desenvolvimento profissional em Python e aplicações web.

---

## 📄 Licença

Este projeto está sob a licença MIT.
