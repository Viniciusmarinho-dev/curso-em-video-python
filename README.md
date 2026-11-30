# 🐍 Curso em Vídeo — Python

![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)
![Exercícios](https://img.shields.io/badge/exercícios-115-success)
![Status](https://img.shields.io/badge/status-concluído-brightgreen)

Minhas resoluções dos 115 exercícios do curso de Python do [Curso em Vídeo](https://www.cursoemvideo.com/), ministrado pelo professor Gustavo Guanabara.

Este repositório registra minha evolução em lógica de programação e Python, dos primeiros `print` até módulos, pacotes e tratamento de erros.

## 📊 Progresso

| Mundo | Exercícios | Status |
|-------|-----------|--------|
| [Mundo 1](mundo-1/) — Fundamentos | 001 a 035 | ✅ Concluído |
| [Mundo 2](mundo-2/) — Estruturas de controle | 036 a 071 | ✅ Concluído |
| [Mundo 3](mundo-3/) — Estruturas compostas e funções | 072 a 115 | ✅ Concluído |

## 📚 Conteúdo por tema

### Mundo 1
- **001 a 035**: tipos primitivos, operadores aritméticos, módulos (`math`, `random`), manipulação de strings e condições simples

### Mundo 2
- **036 a 045**: condições aninhadas (`if` / `elif` / `else`)
- **046 a 056**: laços com `for`
- **057 a 065**: laços com `while`
- **066 a 071**: interrompendo repetições (`while True` e `break`)

### Mundo 3
- **072 a 077**: tuplas
- **078 a 089**: listas (incluindo listas compostas e matrizes)
- **090 a 095**: dicionários
- **096 a 106**: funções
- **107 a 112**: módulos e pacotes
- **113 a 115**: tratamento de erros e exceções

## 🔁 Versões alternativas

Alguns exercícios têm mais de uma resolução, com uma letra no final do nome (`ex060A.py`, `ex089B.py`...). São formas diferentes de resolver o mesmo problema que testei enquanto estudava.

## ▶️ Como executar

```bash
python mundo-1/ex001.py
```

Os exercícios 107 a 115 são projetos com mais de um arquivo (módulos e pacotes). Para executá-los, entre na pasta `mundo-3` e rode o arquivo principal com `-m`:

```bash
cd mundo-3
python -m ex107.teste
python -m ex115.sistema
python -m ex115A.lib.system
```

> O `ex021` toca um arquivo MP3 que não está no repositório. Para testar, coloque qualquer arquivo `ex021.mp3` na mesma pasta.

## 🛠️ Ferramentas

- Python 3
- PyCharm
