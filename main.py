from Analisador import AnalisadorTexto

with open('base.txt', "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

Analisador = AnalisadorTexto(conteudo)

print("📊 Análise do texto:")
print("Caracteres:", Analisador.contar_caracters())
print("Palavras:", Analisador.contar_palavras())
print("Frases:", Analisador.contar_frases())
print("Frequência de palavras (top 10):")
print(Analisador.frequencia_palavras())