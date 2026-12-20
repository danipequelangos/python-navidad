# --- FÁBRICA DE PIXEL-ART NAVIDEÑO ---
# 0 -> ⬜ (nieve)      | 1 -> 🟩 (árbol)
# 2 -> 🟨 (estrella)   | 3 -> 🟫 (tronco)
# 4 -> 🔴 (bola roja)  | 5 -> 🔵 (bola azul)
# Más emojis: https://emojikeyboard.top/es/

simbolos = {
    "0": "⬜",
    "1": "🟩",
    "2": "🟨",
    "3": "🟫",
    "4": "🔴",
    "5": "🔵"
}

mapa = [
    "0002000",
    "0001000",
    "0011100",
    "0111110",
    "1111111",
    "0003000",
    "0003000"
]

# No hace falta tocar nada de aquí abajo 👇
for fila in mapa:
    linea = ""
    for pixel in fila:
        linea = linea + simbolos[pixel]
    print(linea)
