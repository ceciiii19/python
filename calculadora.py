import math
from flask import render_template, request

def calcular():
    operacao = request.form.get("operacao")
    
    if operacao == "bhaskara":
        try:
            a = float(request.form.get("num1", 0))
            b = float(request.form.get("num2", 0))
            c = float(request.form.get("num3", 0))
            
            if a == 0:
                return render_template("calculadora.html", etapas="Erro: O coeficiente 'A' não pode ser zero em uma equação do 2º grau.", resultados="")
            
            delta = (b ** 2) - (4 * a * c)
            etapas_str = f"Δ = ({b})² - 4 * {a} * {c} = {delta}"
            
            if delta < 0:
                return render_template("calculadora.html", etapas=etapas_str, resultados="Sem raízes reais (Δ < 0)")
            elif delta == 0:
                x = -b / (2 * a)
                return render_template("calculadora.html", etapas=etapas_str, resultados=f"Uma raiz real: X = {x}")
            else:
                x1 = (-b + math.sqrt(delta)) / (2 * a)
                x2 = (-b - math.sqrt(delta)) / (2 * a)
                return render_template("calculadora.html", etapas=etapas_str, resultados=f"X₁ = {x1} e X₂ = {x2}")
        except ValueError:
            return render_template("calculadora.html", etapas="Erro: Insira valores válidos para A, B e C.", resultados="")


    try:
        num1 = float(request.form.get("num1", 0))
    except ValueError:
        return render_template("calculadora.html", etapas="Erro: Primeiro número inválido.", resultados="")


    if operacao == "sqrt":
        if num1 < 0:
            return render_template("calculadora.html", etapas=f"Não existe raiz real de {num1}.", resultados="Erro: Número negativo")
        resultado = math.sqrt(num1)
        return render_template("calculadora.html", etapas=f"√{num1} = {resultado}", resultados=resultado)

    num2_valor = request.form.get("num2", "").strip()
    if not num2_valor:
        return render_template("calculadora.html", etapas="Informe o segundo número para esta operação.", resultados="")
    
    try:
        num2 = float(num2_valor)
    except ValueError:
        return render_template("calculadora.html", etapas="Erro: Segundo número inválido.", resultados="")

    try:
        if operacao == "+":
            resultado = num1 + num2
            etapas = f"{num1} + {num2} = {resultado}"
        elif operacao == "-":
            resultado = num1 - num2
            etapas = f"{num1} - {num2} = {resultado}"
        elif operacao == "*":
            resultado = num1 * num2
            etapas = f"{num1} × {num2} = {resultado}"
        elif operacao == "/":
            if num2 == 0:
                return render_template("calculadora.html", etapas="Divisão por zero não é permitida.", resultados="Erro")
            resultado = num1 / num2
            etapas = f"{num1} ÷ {num2} = {resultado}"
        elif operacao == "**":
            resultado = math.pow(num1, num2)
            etapas = f"{num1} ^ {num2} = {resultado}"
        elif operacao == "log":
            if num1 <= 0 or num2 <= 0 or num2 == 1:
                return render_template("calculadora.html", etapas="Logaritmo requer logaritmando > 0 e base > 0 e diferente de 1.", resultados="Erro")
            resultado = math.log(num1, num2)
            etapas = f"log_{num2}({num1}) = {resultado}"
        else:
            return render_template("calculadora.html", etapas="Operação inválida.", resultados="")
            
        return render_template("calculadora.html", etapas=etapas, resultados=resultado)
    except Exception as e:
        return render_template("calculadora.html", etapas=f"Erro no cálculo: {str(e)}", resultados="Erro")
