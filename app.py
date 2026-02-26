from flask import Flask, render_template, request
#aplicación de calculadora con rutas y peticiones

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("inicio.html")


@app.route("/suma", methods=["GET", "POST"])
def sumar():
    if request.method == "POST":
        if not request.form.get("numero1") or not request.form.get("numero2"):
            return f"Por favor ingrese ambos numeros"
        else:    
            numero1 = float(request.form.get("numero1"))
            numero2 = float(request.form.get("numero2"))
            resultado = numero1 + numero2
            return render_template("suma.html", resultado=resultado)
    return render_template("suma.html")


@app.route("/division", methods=["GET", "POST"])
def dividir():
    if request.method == "POST":
        n1 = request.form.get("numero1")
        n2 = request.form.get("numero2")

        if not n1 or not n2:
            return "Por favor ingrese ambos números"
        
        numero1 = float(n1)
        numero2 = float(n2)

        # Validación para evitar error matemático
        if numero2 == 0:
            return "Error: No se puede dividir por cero."
        
        resultado = numero1 / numero2
        return render_template("division.html", resultado=resultado)
    
    return render_template("division.html")


if __name__ == "__main__":
    app.run(debug=True)