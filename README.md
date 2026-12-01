🌎 API Explorer

API Explorer is a Python CLI application that consumes the REST Countries API to retrieve and explore country information.

API Explorer es una aplicación de consola desarrollada en Python que consume la API de REST Countries para obtener y explorar información sobre distintos países.

🚀 Features / Características

Consume a REST API using Python's requests library.

Uses Bearer Token authentication.

Loads API credentials securely through environment variables.

Uses python-dotenv to manage environment variables.

Processes JSON responses from the API.

Consume una API REST utilizando la biblioteca requests de Python.

Utiliza autenticación mediante Bearer Token.

Carga las credenciales mediante variables de entorno.

Utiliza python-dotenv para gestionar las variables de entorno.

Procesa las respuestas JSON de la API.

🛠️ Technologies / Tecnologías

Python

Requests

Python-dotenv

REST Countries API v5

📁 Project Structure / Estructura del proyecto

api-explorer/
│
├── Source/
│   ├── main.py
│   └── countries_api.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

⚙️ Installation / Instalación

1. Clone the repository / Clonar el repositorio

git clone https://github.com/Kairix0/api-explorer.git
cd api-explorer

2. Create a virtual environment / Crear un entorno virtual

python -m venv venv

3. Activate the virtual environment / Activar el entorno virtual

Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies / Instalar dependencias

pip install -r requirements.txt

🔑 API Configuration / Configuración de la API

This project requires an API key from REST Countries.

Este proyecto requiere una API Key de REST Countries.

Create an account at REST Countries to obtain your API key.

Crea una cuenta en REST Countries para obtener tu propia API Key.

Create a .env file in the project root directory:

Crea un archivo .env en la raíz del proyecto:

REST_COUNTRIES_API_KEY=your_api_key_here

Important / Importante: Never share or commit your API key. The .env file is excluded through .gitignore.

Nunca compartas ni publiques tu API Key. El archivo .env está excluido mediante .gitignore.

▶️ Usage / Ejecución

Run the application from the project root directory:

Ejecuta la aplicación desde la raíz del proyecto:

python Source/main.py

Enter a country name when prompted to retrieve its information.

Introduce el nombre de un país cuando se solicite para obtener su información.

📚 Learning Objectives / Objetivos de aprendizaje

This project is part of my personal learning journey, focused on:

Understanding REST APIs and HTTP requests.

Working with JSON data in Python.

Handling API authentication.

Managing environment variables and API credentials.

Organizing Python code into separate modules.

Este proyecto forma parte de mi proceso de aprendizaje personal, enfocado en comprender las APIs REST, las solicitudes HTTP, el manejo de JSON, la autenticación y la organización del código Python.

📌 Project Status / Estado del proyecto

Personal learning project. Developed as a practical exercise in consuming external REST APIs with Python.

Proyecto personal de aprendizaje, desarrollado como ejercicio práctico para consumir APIs REST externas utilizando Python.