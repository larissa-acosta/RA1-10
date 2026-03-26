import sys
import json
from parseExpressao import parseExpressao
from gerarAssembly import lerArquivo, gerarAssembly
from executarExpressao import executarExpressao

def exibirResultados(resultados):
    print("\nResultados das Expressões")
    for i, res in enumerate(resultados):
        print(f"Linha {i + 1}: {res:.1f}")

def testarProgramaCompleto():
    print("\nBateria de Testes Internos")
    
    casos_teste = [
        ("(3.14 2.0 +)", 5.14),                                   
        ("((1.5 2.0 *) (3.0 4.0 *) /)", 0.25),                    
        ("(5.0 VAR)", 5.0),                                       
        ("(VAR)", 5.0),                                           
        ("(2 RES)", 5.0)                                          
    ]

    memoria_teste = {}
    historico_teste = []
    
    for expressao, valor_esperado in casos_teste:
        tokens = []
        try:
            parseExpressao(expressao, tokens)
            resultado = executarExpressao(tokens, memoria_teste, historico_teste)
            historico_teste.append(resultado)

            if abs(resultado - valor_esperado) < 1e-5:
                print(f"[PASSOU] '{expressao}' -> {resultado:.1f}")
            else:
                print(f"[FALHOU] '{expressao}' -> Esperado: {valor_esperado:.1f}, Obtido: {resultado:.1f}")
        except Exception as e:
            print(f"[ERRO] Falha ao testar '{expressao}': {e}")
            

def main():
    if len(sys.argv) != 2:
        print("Erro de Entrada: O programa deve receber o nome do arquivo de teste como argumento na linha de comando.")
        print("Uso correto: python main.py <arquivo.txt>")
        sys.exit(1)

    nome_arquivo = sys.argv[1]
    
    linhas = []
    lista_tokens = []
    resultados = []
    memoria = {}
    historico = []

    try:
        lerArquivo(nome_arquivo, linhas)
        
        for i, linha in enumerate(linhas):
            tokens = []
 
            parseExpressao(linha, tokens)
            lista_tokens.append(tokens)

            resultado = executarExpressao(tokens, memoria, historico)
            historico.append(resultado)

            resultados.append(resultado)

        exibirResultados(resultados)

        with open("tokens.txt", "w", encoding="utf-8") as f_tokens:
            json.dump(lista_tokens, f_tokens, indent=4)

        codigo_assembly = []
        gerarAssembly(lista_tokens, codigo_assembly)
        
        with open("programa_compilado.s", "w", encoding="utf-8") as f_assembly:
            for linha_instrucao in codigo_assembly:
                f_assembly.write(linha_instrucao + "\n")
                
        print("Compilação concluída. Arquivos 'tokens.txt' e 'programa_compilado.s' gerados com sucesso.")

    except Exception as e:
        print(f"\n[ERRO DE EXECUÇÃO] {e}")
        sys.exit(1)

if __name__ == "__main__":
    # testarProgramaCompleto()

    main()