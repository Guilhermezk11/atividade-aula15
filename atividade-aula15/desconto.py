def calcular_total(valor):
    if valor < 0:
        raise ValueError("O valor não pode ser negativo.")

    if valor >= 500:
        total = valor * 0.80
    elif valor >= 100:
        total = valor * 0.90
    else:
        total = valor

    return float(f"{total:.2f}")