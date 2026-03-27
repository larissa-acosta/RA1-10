# Instituição: Pontifícia Universidade Católica do Paraná
# Disciplina: Construção de Interpretadores
# Professor: Frank Coelho de Alcantara
# Alunos: 
# - Ayumi Sato Brizola (ayumisatob)
# - Larissa Cristina Alves da Costa (larissa-acosta)

import sys
import json
from parseExpressao import parseExpressao
from executarExpressao import executarExpressao
from gerarAssembly import lerArquivo, gerarAssembly


def exibirResultados(resultados):
    print("Resultados das Expressões:")
    
    if not resultados:
        print("Nenhum resultado para exibir.")
        return
    
    for i, resultado in enumerate(resultados, 1):
        if isinstance(resultado, float):
            print(f"  Expressão {i:2d}: {resultado:.1f}")
        else:
            print(f"  Expressão {i:2d}: {resultado}")
    
    print("[INFO] Estes resultados foram calculados em Python para VALIDAÇÃO.")
    print("[INFO] O resultado FINAL deve ser obtido do Cpulator-ARMv7 DE1-SoC")
    print("[INFO] executando o código Assembly gerado.\n")


def main():
    if len(sys.argv) != 2:
        print("Erro de Entrada: O programa deve receber o nome do arquivo de teste como argumento.")
        print("\nUso correto:")
        print("  python main.py <arquivo.txt>")
        print("\nExemplo:")
        print("  python main.py teste1.txt")
        sys.exit(1)

    nome_arquivo = sys.argv[1]
    
    linhas = []
    lista_tokens = []
    resultados = []
    memoria = {}
    historico = []

    try:
        print(f"\n[INFO] Lendo arquivo: {nome_arquivo}")
        lerArquivo(nome_arquivo, linhas)
        print(f"[INFO] {len(linhas)} expressões lidas com sucesso.")
        
        print(f"\n[INFO] Analisando com Autômato Finito Determinístico (DFA)...")
        for i, linha in enumerate(linhas, 1):
            tokens = []
            parseExpressao(linha, tokens)
            lista_tokens.append(tokens)
            print(f"  [{i}/{len(linhas)}] Tokens: {' '.join(str(t) for t in tokens[:5])}{'...' if len(tokens) > 5 else ''}")

        print("\n[INFO] Executando expressões (para validação em Python)...")
        for i, tokens in enumerate(lista_tokens, 1):
            try:
                resultado = executarExpressao(tokens, memoria, historico)
                resultados.append(resultado)
                historico.append(resultado)
                print(f"  [{i}/{len(lista_tokens)}] Resultado: {resultado:.1f}")
            except Exception as e:
                print(f"  [{i}/{len(lista_tokens)}] ERRO: {e}")
                resultados.append(None)

        print("\n[INFO] Salvando tokens")
        with open("tokens.txt", "w", encoding="utf-8") as f_tokens:
            for tokens in lista_tokens:
                f_tokens.write(' '.join(str(t) for t in tokens) + "\n")

        print("[INFO] Exibindo resultados dos testes...")
        exibirResultados([r for r in resultados if r is not None])

        print("[INFO] Gerando código Assembly ARMv7")
        codigo_assembly = []
        gerarAssembly(lista_tokens, codigo_assembly)
        
        with open("assembly.s", "w", encoding="utf-8") as f_assembly:
            for linha_instrucao in codigo_assembly:
                f_assembly.write(linha_instrucao + "\n")
        
        print(f"[INFO] {len(codigo_assembly)} linhas de código Assembly geradas.")
        
        print("\n[SUCESSO] Compilação concluída!")
        print("[INFO] Código Assembly salvo em: assembly.s")
        print("[INFO] Para obter o resultado FINAL, execute o código Assembly no Cpulator-ARMv7 DE1-SoC.")

    except FileNotFoundError as e:
        print(f"\n[ERRO DE ARQUIVO] {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERRO DE EXECUÇÃO] {e}")
        print(f"[DEBUG] Tipo: {type(e).__name__}")
        sys.exit(1)


if __name__ == "__main__":
    main()