# RA1-10 - Compilador RPN -> Assembly ARMv7

Compilador que transforma expressões em Notação Polonesa Reversa (RPN) em código Assembly para Cpulator-ARMv7 DE1-SoC.

Instituição: Pontifícia Universidade Católica do Paraná

Disciplina: Construção de Interpretadores

Professor: Frank Coelho de Alcantara

Alunos: 
- Ayumi Sato Brizola (ayumisatob)
- Larissa Cristina Alves da Costa (larissa-acosta)

## Como Rodar

### Pré-requisitos

- Python 3.6+
- Arquivo de entrada em formato RPN

### Execução

```bash
python main.py <arquivo.txt>
```

**Exemplo:**

```bash
python main.py teste1.txt
```

### Saída

O programa gera:

- `assembly.s` - Código Assembly ARMv7
- `tokens.json` - Tokens em formato JSON
- Exibição de resultados no console

## Formato de Entrada (RPN)

As expressões devem estar em Notação Polonesa Reversa, uma por linha:

```
( 10.5 2.0 + )          # Adição
( 15.0 3.0 - )          # Subtração
( 4.0 2.5 * )           # Multiplicação
( 20.0 4.0 / )          # Divisão
( 10.0 3.0 // )         # Divisão inteira
( 10.0 3.0 % )          # Módulo
( 2.0 3.0 ^ )           # Potênciação
```

## Testes

Execute os testes fornecidos:

```bash
python main.py teste1.txt
python main.py teste2.txt
python main.py teste3.txt
```

## Executar Assembly no Cpulator

1. Abrir **Cpulator-ARVv7 DE1-SoC v16.1**
2. Carregar o arquivo `assembly.s`
3. Compilar e executar
4. Observar resultado no **display 7-segment** (endereço 0xFF200020)
