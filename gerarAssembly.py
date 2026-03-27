import struct

DISPLAY_ADDR = "0xFF200020"

def converterDouble(valorStr):
    valor       = float(valorStr)
    pacoteDados = struct.pack('<d', valor)
    registradorInf = struct.unpack('<I', pacoteDados[0:4])[0]
    registradorSup  = struct.unpack('<I', pacoteDados[4:8])[0]
    return registradorInf, registradorSup

def sanitizar(texto):
    return texto.replace('.', 'd').replace('-', 'n').replace('+', 'p')

def lerArquivo(nomeArquivo, linhasExpressoes):
    linhasExpressoes.clear()
    try:
        with open(nomeArquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linhaLimpa = linha.strip()
                if linhaLimpa:
                    linhasExpressoes.append(linhaLimpa)
        return True
    except FileNotFoundError:
        raise FileNotFoundError(f"Erro: Arquivo '{nomeArquivo}' não encontrado.")

def gerar_display_output(linhasAssembly, registrador_resultado):

    linhasAssembly.append(f"    ldr r0, =cst_0d5")
    linhasAssembly.append(f"    vldr d31, [r0]")
    linhasAssembly.append(f"    vadd.f64 d0, {registrador_resultado}, d31")
    linhasAssembly.append( "    vcvt.s32.f64 s0, d0")
    linhasAssembly.append( "    vmov r0, s0")

    linhasAssembly.append( "    cmp r0, #0")
    linhasAssembly.append( "    movlt r0, #0")

    linhasAssembly.append( "    mov r5, #0x270F")
    linhasAssembly.append( "    cmp r0, r5")
    linhasAssembly.append( "    movgt r0, r5")

    linhasAssembly.append( "    mov r7, #0")
    linhasAssembly.append( "dig_1000_loop:")
    linhasAssembly.append( "    cmp r0, #1000")
    linhasAssembly.append( "    blt dig_1000_fim")
    linhasAssembly.append( "    sub r0, r0, #1000")
    linhasAssembly.append( "    add r7, r7, #1")
    linhasAssembly.append( "    b dig_1000_loop")
    linhasAssembly.append( "dig_1000_fim:")

    linhasAssembly.append( "    mov r8, #0")
    linhasAssembly.append( "dig_100_loop:")
    linhasAssembly.append( "    cmp r0, #100")
    linhasAssembly.append( "    blt dig_100_fim")
    linhasAssembly.append( "    sub r0, r0, #100")
    linhasAssembly.append( "    add r8, r8, #1")
    linhasAssembly.append( "    b dig_100_loop")
    linhasAssembly.append( "dig_100_fim:")

    linhasAssembly.append( "    mov r9, #0")
    linhasAssembly.append( "dig_10_loop:")
    linhasAssembly.append( "    cmp r0, #10")
    linhasAssembly.append( "    blt dig_10_fim")
    linhasAssembly.append( "    sub r0, r0, #10")
    linhasAssembly.append( "    add r9, r9, #1")
    linhasAssembly.append( "    b dig_10_loop")
    linhasAssembly.append( "dig_10_fim:")
    linhasAssembly.append( "    mov r10, r0")

    linhasAssembly.append( "    ldr r3, =seg7_tabela")
    linhasAssembly.append( "    ldrb r7, [r3, r7]")
    linhasAssembly.append( "    ldrb r8, [r3, r8]")
    linhasAssembly.append( "    ldrb r9, [r3, r9]")
    linhasAssembly.append( "    ldrb r10, [r3, r10]")
    linhasAssembly.append( "    mov r6, #0")
    linhasAssembly.append( "    orr r6, r6, r7, lsl #24")
    linhasAssembly.append( "    orr r6, r6, r8, lsl #16")
    linhasAssembly.append( "    orr r6, r6, r9, lsl #8")
    linhasAssembly.append( "    orr r6, r6, r10")
    linhasAssembly.append(f"    ldr r1, ={DISPLAY_ADDR}")
    linhasAssembly.append( "    str r6, [r1]")
    linhasAssembly.append("")


def gerarAssembly(listaTokens, codigoAssembly):
    codigoAssembly.clear()

    class Contador:
        def __init__(self):
            self.const = 0
            self.rotulos = 0
            self.reg = 0
            self.slots = 0

        def proxReg(self):
            reg = self.reg % 32
            self.reg += 1
            return f"d{reg}"

    contador = Contador()
    constNum = {}
    mapVar = {}

    def registrarConstante(valorStr):
        if valorStr not in constNum:
            constNum[valorStr] = f"cst_{sanitizar(valorStr)}_{contador.const}"
            contador.const += 1
        return constNum[valorStr]

    def gerarRotulo(prefixo):
        rotulo = f"{prefixo}_{contador.rotulos}"
        contador.rotulos += 1
        return rotulo

    def obterSlot(nomeVariavel):
        if nomeVariavel not in mapVar:
            mapVar[nomeVariavel] = contador.slots * 8
            contador.slots += 1
        return mapVar[nomeVariavel]

    enderecoBase = contador.slots * 8
    for _ in range(len(listaTokens)):
        contador.slots += 1

    linhasAssembly = []

    def adicionarLinha(instrucao):
        linhasAssembly.append(instrucao)

    def carregarValor(valorString):
        const = registrarConstante(valorString)
        regVFP = contador.proxReg()
        adicionarLinha(f"    ldr r0, ={const}")
        adicionarLinha(f"    vldr {regVFP}, [r0]")
        return regVFP

    def carregarVariavel(nomeVariavel):
        offset = obterSlot(nomeVariavel)
        regVFP = contador.proxReg()
        adicionarLinha(f"    ldr r0, =varsMemoria")
        adicionarLinha(f"    vldr {regVFP}, [r0, #{offset}]")
        return regVFP

    def salvarVariavel(nomeVariavel, registradorFonte):
        offset = obterSlot(nomeVariavel)
        adicionarLinha(f"    ldr r0, =varsMemoria")
        adicionarLinha(f"    vstr {registradorFonte}, [r0, #{offset}]")

    def salvarResultado(numeroExpressao, registradorFonte):
        offset = enderecoBase + numeroExpressao * 8
        adicionarLinha(f"    ldr r0, =varsMemoria")
        adicionarLinha(f"    vstr {registradorFonte}, [r0, #{offset}]")

    def carregarResultado(expressaoAtual, historico_n):
        offset = enderecoBase + (expressaoAtual - historico_n) * 8
        regVFP = contador.proxReg()
        adicionarLinha(f"    ldr r0, =varsMemoria")
        adicionarLinha(f"    vldr {regVFP}, [r0, #{offset}]")
        return regVFP

    def obterRegistrador(operando):
        if isinstance(operando, str):
            try:
                float(operando)
                return carregarValor(operando)
            except ValueError:
                return operando
        return operando

    def gerarInstrucao(regA, regB, operador):
        regRes = contador.proxReg()
        mapa_op = {
            '+': f"    vadd.f64 {regRes}, {regA}, {regB}",
            '-': f"    vsub.f64 {regRes}, {regA}, {regB}",
            '*': f"    vmul.f64 {regRes}, {regA}, {regB}",
            '/': f"    vdiv.f64 {regRes}, {regA}, {regB}",
        }

        if operador in mapa_op:
            adicionarLinha(mapa_op[operador])
        elif operador == '//':
            adicionarLinha(f"    vdiv.f64 {regRes}, {regA}, {regB}")
            adicionarLinha(f"    vcvt.s32.f64 s0, {regRes}")
            adicionarLinha(f"    vcvt.f64.s32 {regRes}, s0")
        elif operador == '%':
            regTemp = contador.proxReg()
            adicionarLinha(f"    vdiv.f64 {regTemp}, {regA}, {regB}")
            adicionarLinha(f"    vcvt.s32.f64 s0, {regTemp}")
            adicionarLinha(f"    vcvt.f64.s32 {regTemp}, s0")
            adicionarLinha(f"    vmul.f64 {regTemp}, {regTemp}, {regB}")
            adicionarLinha(f"    vsub.f64 {regRes}, {regA}, {regTemp}")
        elif operador == '^':
            rotuloLoop = gerarRotulo("pow_loop")
            rotuloFim  = gerarRotulo("pow_end")

            adicionarLinha(f"    ldr r0, =cst_0d0")
            adicionarLinha(f"    vldr d31, [r0]")
            adicionarLinha(f"    vadd.f64 {regRes}, {regA}, d31")

            adicionarLinha(f"    vcvt.s32.f64 s0, {regB}")
            adicionarLinha(f"    vmov r4, s0")

            adicionarLinha(f"    cmp r4, #1")
            adicionarLinha(f"    ble {rotuloFim}")
            adicionarLinha(f"    sub r4, r4, #1")
            adicionarLinha(f"{rotuloLoop}:")
            adicionarLinha(f"    vmul.f64 {regRes}, {regRes}, {regA}")
            adicionarLinha(f"    subs r4, r4, #1")
            adicionarLinha(f"    bgt {rotuloLoop}")
            adicionarLinha(f"{rotuloFim}:")
        else:
            raise ValueError(f"Operador desconhecido: {operador}")
        return regRes

    def processarTokens(tokens, numeroExpressao):
        pilhaPrincipal = []
        pilhaSub = []

        for token in tokens:
            if token == '(':
                pilhaSub.append([])
            elif token == ')':
                expr = pilhaSub.pop()
                regRes = None

                if len(expr) == 1:
                    elem = expr[0]
                    regRes = carregarVariavel(elem) if isinstance(elem, str) else elem

                elif len(expr) == 2:
                    op1, op2 = expr
                    if op2 == "RES":
                        n = int(float(op1)) if isinstance(op1, str) else int(op1)
                        regRes = carregarResultado(numeroExpressao, n)
                    elif isinstance(op2, str) and op2.isupper():
                        reg = obterRegistrador(op1)
                        salvarVariavel(op2, reg)
                        regRes = reg
                    else:
                        raise ValueError(f"Comando especial inválido: {expr}")

                elif len(expr) == 3:
                    opA, opB, op = expr
                    regRes = gerarInstrucao(obterRegistrador(opA), obterRegistrador(opB), op)

                else:
                    raise ValueError(f"Expressão malformada dentro dos parênteses: {expr}")

                if pilhaSub:
                    pilhaSub[-1].append(regRes)
                else:
                    pilhaPrincipal.append(regRes)
            else:
                if pilhaSub:
                    pilhaSub[-1].append(token)
                else:
                    pilhaPrincipal.append(token)

        if len(pilhaPrincipal) != 1:
            raise ValueError("Erro Sintático: Expressão malformada.")

        return pilhaPrincipal[0]


    adicionarLinha(".section .text")
    adicionarLinha(".global _start")
    adicionarLinha("_start:")



    adicionarLinha("")

    ultimo_resultado = None
    for indiceExpressao, tokensExpressao in enumerate(listaTokens):
        registradorResultado = processarTokens(tokensExpressao, indiceExpressao)
        if registradorResultado:
            salvarResultado(indiceExpressao, registradorResultado)
            ultimo_resultado = registradorResultado

    adicionarLinha("")
    if ultimo_resultado is not None:
        gerar_display_output(linhasAssembly, ultimo_resultado)

    adicionarLinha("")
    adicionarLinha("fim_programa:")
    adicionarLinha("    b fim_programa")


    secaoDados = [".section .data", ".align 3"]
    for valorString, const in constNum.items():
        registradorInf, registradorSup = converterDouble(valorString)
        secaoDados.append(f"{const}:")
        secaoDados.append(f"    .word 0x{registradorInf:08X}, 0x{registradorSup:08X}")


    registradorInf, registradorSup = converterDouble("0.5")
    secaoDados.append("cst_0d5:")
    secaoDados.append(f"    .word 0x{registradorInf:08X}, 0x{registradorSup:08X}")


    registradorInf, registradorSup = converterDouble("0.0")
    secaoDados.append("cst_0d0:")
    secaoDados.append(f"    .word 0x{registradorInf:08X}, 0x{registradorSup:08X}")

    secaoDados.append("seg7_tabela:")
    secaoDados.append("    .byte 0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F")
    secaoDados.append("")


    secaoBss = [
        ".section .bss",
        ".align 3",
        f"varsMemoria: .space {max(contador.slots * 8, 8)}",
        ""
    ]

    codigoAssembly.extend(secaoDados)
    codigoAssembly.extend(secaoBss)
    codigoAssembly.extend(linhasAssembly)