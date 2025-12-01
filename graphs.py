# graphs.py
def preparar_dados_grafico(hemogramas, parametro):

    # -----------------------------
    # Valores de referência masculinos
    # -----------------------------
    referencia = {
        "hemoglobina": (13.0, 17.0),
        "hematocrito": (40, 52),
        "rbc": (4.5, 6.0),
        "vcm": (80, 100),
        "hcm": (27, None),      # só mínimo
        "chcm": (31, None),     # só mínimo
        "rdw": (None, 15),      # só máximo
        "reticulocitos": (0.5, 2.5)
    }

    minimo, maximo = referencia.get(parametro, (None, None))

    # Caso o parâmetro não tenha máximo ou mínimo,
    # criaremos baseado em ±3 do valor médio observado.
    valores_lista = []

    for h in hemogramas:
        valor = h.get(parametro)
        try:
            valor = float(valor)
        except:
            valor = None
        valores_lista.append(valor)

    valores_validos = [v for v in valores_lista if v is not None]

    if valores_validos:
        media = sum(valores_validos) / len(valores_validos)
    else:
        media = 0

    # cria limites fictícios se faltar algum
    if minimo is None:
        minimo = max(media - 3, 0)
    if maximo is None:
        maximo = media + 3

    labels = [h["paciente"] for h in hemogramas]
    valores = valores_validos

    return {
        "labels": labels,
        "valores": valores,
        "minimo": minimo,
        "maximo": maximo
    }
