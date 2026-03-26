import sys

def estadoNumero(linha, indice):
    inicio = indice
    tem_ponto = False
    tamanho = len(linha)

    while indice < tamanho:
        char = linha[indice]
        if char.isdigit():
            indice += 1
        elif char == '.':
            if tem_ponto:
                raise ValueError(f"Erro Léxico: Número malformado.")
            tem_ponto = True
            indice += 1
            if indice >= tamanho or not linha[indice].isdigit():
                raise ValueError(f"Erro Léxico: Número malformado.")
        elif char.isalpha():
            raise ValueError(f"Erro Léxico: Letra '{char}' encontrada no número.")
        else:
            break

    return linha[inicio:indice], indice

def estadoComando(linha, indice):
    inicio = indice
    tamanho = len(linha)

    while indice < tamanho and linha[indice].isupper():
        indice += 1

    if indice < tamanho and linha[indice].islower():
        raise ValueError(f"Erro Léxico: Letras minúsculas encontradas no comando.")

    palavra = linha[inicio:indice]
    if len(palavra) == 0:
        raise ValueError(f"Erro Léxico: Identificador vazio encontrado.")

    return palavra, indice

def estadoOperador(linha, indice):
    char = linha[indice]
    if char == '/' and indice + 1 < len(linha) and linha[indice + 1] == '/':
        return '//', indice + 2
    elif char in "+-*/%^":
        return char, indice + 1
    else:
        raise ValueError(f"Erro Léxico: Operador inválido encontrado.")

def estadoParenteses(linha, indice):
    char = linha[indice]
    if char in "()":
        return char, indice + 1
    else:
        raise ValueError(f"Erro Léxico: Parêntese inválido encontrado.")

def estadoEspaco(linha, indice):
    tamanho = len(linha)
    while indice < tamanho and linha[indice].isspace():
        indice += 1
    return indice

def parseExpressao(linha, tokens):
    tokens.clear()
    i = 0
    tamanho = len(linha)

    while i < tamanho:
        char = linha[i]

        if char.isspace():
            i = estadoEspaco(linha, i)
        elif char.isdigit():
            token, i = estadoNumero(linha, i)
            tokens.append(token)
        elif char == '/' and i + 1 < tamanho and linha[i + 1] == '/':
            token, i = estadoOperador(linha, i)
            tokens.append(token)
        elif char in "+-*/%^":
            token, i = estadoOperador(linha, i)
            tokens.append(token)
        elif char in "()":
            token, i = estadoParenteses(linha, i)
            tokens.append(token)
        elif char.isupper():
            token, i = estadoComando(linha, i)
            tokens.append(token)
        elif char.islower():
            raise ValueError(f"Erro Léxico: Letra minúscula encontrada.")
        else:
            raise ValueError(f"Erro Léxico: Caractere desconhecido encontrado.")