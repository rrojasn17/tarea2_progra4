from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET"])
def inicio():
    """Muestra el formulario inicial."""
    return render_template("index.html")


@app.route("/saludar", methods=["POST"])
def saludar():
    """Recibe y procesa el nombre enviado desde el formulario."""
    nombre = request.form.get("nombre", "").strip()

    if not nombre:
        return render_template(
            "index.html",
            error="Debe escribir un nombre."
        )

    mensaje = f"¡Hola, {nombre}! El backend procesó correctamente la solicitud."

    return render_template(
        "index.html",
        mensaje=mensaje
    )


if __name__ == "__main__":
    app.run(debug=True)