import re

class AnalisadorTexto:
    def __init__(self,texto: str):
        self.texto = texto

    def contar_caracters(self):
        return len(self.texto)

    def contar_palavras(self):
        palavras = re.findall(r'\w+', self.texto.lower())
        return len(palavras)

    def contar_frases(self):
        frases = re.split(r'[.!?]', self.texto)
        return len([f for f in frases if f.strip()])

    def frequencia_palavras(self, limit = 10):
        palavras = re.findall(r'\w+', self.texto.lower())
        frequencia = {}
        for p in palavras:
            frequencia[p] = frequencia.get(p, 0) + 1
        frequencia_ordenada = dict(sorted(frequencia.items(), key=lambda x:x[1], reverse=True))
        return dict(list(frequencia_ordenada.items())[:limit])