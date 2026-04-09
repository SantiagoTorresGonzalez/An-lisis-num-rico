from flask import Flask, render_template, request

app = Flask(__name__)

# función
def f(x):
    return round(x**2 - 4, 4)


@app.route("/", methods=["GET", "POST"])
def index():

    pasos = []
    raiz = None
    iteraciones = 0
    formula = None

    if request.method == "POST":
        a = round(float(request.form["a"]), 4)
        b = round(float(request.form["b"]), 4)
        tol = round(float(request.form["tol"]), 4)

        c_anterior = None
        i = 1

        while True:

            # calcular c con 4 decimales
            c = round((a + b) / 2, 4)

            # evaluar función con 4 decimales
            fc = round(f(c), 4)

            if i == 1:
                formula = f"c = ({a} + {b}) / 2 = {c}"

            # calcular error con 4 decimales
            if c_anterior is None:
                error = 0
            else:
                error = round(abs(c - c_anterior), 4)

            pasos.append({
                "iter": i,
                "a": a,
                "b": b,
                "c": c,
                "fc": fc,
                "error": error
            })

            # criterio de paro
            if c_anterior is not None and error == 0:
                break

            # actualizar intervalo usando SOLO valores redondeados
            if round(f(a) * fc, 4) < 0:
                b = c
            else:
                a = c

            c_anterior = c
            i += 1

        raiz = c
        iteraciones = i

    return render_template(
        "index.html",
        pasos=pasos,
        raiz=raiz,
        iteraciones=iteraciones,
        formula=formula
    )


if __name__ == "__main__":
    app.run(debug=True)