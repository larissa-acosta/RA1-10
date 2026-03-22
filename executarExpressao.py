def executarExpressao(tokens, memoria, historico):
    pilha = []

    for token in tokens:
        if token != ')':
            try:
                valor = float(token)
                pilha.append(valor)
            except ValueError:
                pilha.append(token)
        else:
            sub_expr = []
            while pilha and pilha[-1] != '(':
                sub_expr.append(pilha.pop())
            
            if not pilha or pilha[-1] != '(':
                raise ValueError("Erro Sintático: Parênteses desbalanceados.")
            
            pilha.pop() 
            sub_expr.reverse() 

            if len(sub_expr) == 1:
                var_name = sub_expr[0]
                if isinstance(var_name, str) and var_name.isupper():
                    if var_name not in memoria:
                        raise ValueError(f"Erro de Execução: Memória '{var_name}' não inicializada.")
                    pilha.append(memoria[var_name])
                else:
                    pilha.append(var_name)

            elif len(sub_expr) == 2:
                op1, op2 = sub_expr
                if op2 == "RES":
                    n = int(op1)
                    if n <= 0 or n > len(historico):
                        raise ValueError(f"Erro de Histórico: Linha {n} anterior não existe.")
                    pilha.append(historico[-n])
                elif isinstance(op2, str) and op2.isupper():
                    valor = float(op1)
                    memoria[op2] = valor
                    pilha.append(valor) 
                else:
                    raise ValueError(f"Comando especial inválido: {sub_expr}")

            elif len(sub_expr) == 3:
                a, b, op = float(sub_expr[0]), float(sub_expr[1]), sub_expr[2]

                if op == '+':
                    res = a + b
                elif op == '-':
                    res = a - b
                elif op == '*':
                    res = a * b
                elif op == '/':
                    if b == 0: raise ZeroDivisionError("Erro de Execução: Divisão por zero.")
                    res = a / b
                elif op == '//':
                    if b == 0: raise ZeroDivisionError("Erro de Execução: Divisão inteira por zero.")
                    res = a // b
                elif op == '%':
                    if b == 0: raise ZeroDivisionError("Erro de Execução: Módulo por zero.")
                    res = a % b
                elif op == '^':
                    if not b.is_integer() or b < 0:
                        raise ValueError("Erro de Execução: Expoente deve ser um inteiro positivo.")
                    res = a ** int(b)
                else:
                    raise ValueError(f"Operador desconhecido: {op}")

                pilha.append(res)
            else:
                raise ValueError(f"Expressão malformada dentro dos parênteses: {sub_expr}")

    if len(pilha) != 1:
         raise ValueError("Erro Sintático: Expressão malformada ou operandos sem operadores correspondentes.")

    return float(pilha[0])