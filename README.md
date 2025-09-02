# Projeto: Analisador de Textos em Python

Este projeto é voltado para **estudos e aprendizado** de análise de textos em Python, desenvolvido do **zero** até a utilização de técnicas de **IA**.

A primeira fase consiste em criar um **analisador de textos simples**, capaz de:

* Ler um arquivo de texto (base de dados).
* Contar o total de **caracteres** (incluindo espaços e quebras de linha).
* Contar o total de **palavras**.
* Contar o total de **frases**.
* Calcular a **frequência de palavras** (top 10 por padrão).

---

## Requisitos

- Ter o Python instalado, versão mininatura 3.8.
- Base de dados de testes (`.txt`)
- 
### Fase 1

- Na classe `Analisador.py` (Classe respsável por realizar toda a analise do texto), é necessario importar:

```python
import re
```
---

## Funcionalidades

### 1. Contador de Caracteres

Conta todos os caracteres presentes no texto, incluindo **letras, números, símbolos, espaços e quebras de linha**.

```python
len(texto)
```

---

### 2. Contador de Palavras

Conta o total de palavras no texto.

* Utiliza `re.findall(r'\w+', texto.lower())` para identificar palavras (sequências de letras, números ou underscores).
* Converte o texto para **minúsculas** (`lower()`) para padronização.

```python
palavras = re.findall(r'\w+', texto.lower())
len(palavras)
```

---

### 3. Contador de Frases

Conta o total de frases no texto.

* Usa `re.split(r'[.!?]+', texto)` para separar frases.
* Critérios de corte:

  * Ponto final `.`
  * Exclamação `!`
  * Interrogação `?`
* Remove espaços vazios com `strip()`.

```python
frases = [f.strip() for f in re.split(r'[.!?]+', texto) if f.strip()]
len(frases)
```

---

### 4. Frequência de Palavras

Cria um **dicionário** com a contagem de cada palavra e retorna as mais frequentes.

Passos:

1. Encontra todas as palavras (`re.findall`).
2. Conta quantas vezes cada palavra aparece.
3. Ordena pelo valor da frequência (`sorted(..., reverse=True)`).
4. Retorna as **10 palavras mais frequentes** por padrão.

```python
palavras = re.findall(r'\w+', texto.lower())
freq = {}
for p in palavras:
    freq[p] = freq.get(p, 0) + 1

freq_ordenada = dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))
top10 = dict(list(freq_ordenada.items())[:10])
```
---

> As sintaxes e nomeclaturas utilizadas nos exemplos do Readme, podem estar diferentes no codigo.
