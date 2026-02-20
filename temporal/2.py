from flask import Flask #Importar flask
 
app = Flask(__name__) #Inicializar aplicacion flask

@app.route("/") # Crear una url basica vacía
def inicio(): # Crear funcion a ejecutarse en la url vacia 
    mensaje = 'Hola mundo desde flask'
    return mensaje

if __name__ == "__main__": # ejecutar la aplicacion
    app.run(debug=True)
