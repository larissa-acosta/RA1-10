import struct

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

def gerarAssembly(listaTokens, codigoAssembly):
    codigoAssembly.clear()

    constNum = {}
    idConst    = [0]
    idRotulos       = [0]
    idReg = [0]
    mapVar = {}
    slotsMem  = [0]

    def registrarConstante(valorStr):
        if valorStr not in constNum:
            constNum[valorStr] = f"cst_{sanitizar(valorStr)}_{idConst[0]}"
            idConst[0] += 1
        return constNum[valorStr]

    def gerarRotulo(prefixo):
        novoRotulo = f"{prefixo}_{idRotulos[0]}"
        idRotulos[0] += 1
        return novoRotulo

    def obterSlot(nomeVariavel):
        if nomeVariavel not in mapVar:
            mapVar[nomeVariavel] = slotsMem[0] * 8
            slotsMem[0] += 1
        return mapVar[nomeVariavel]

    enderecoBase = slotsMem[0] * 8
    for _ in range(len(listaTokens)):
        slotsMem[0] += 1

    linhasAssembly = []

    def adicionarLinha(instrucao):
        linhasAssembly.append(instrucao)

    def carregarValor(valorString):
        const = registrarConstante(valorString)
        idRegVFP = idReg[0] % 32 
        idReg[0] += 1
        regVFP = f"d{idRegVFP}"
        adicionarLinha(f"    ldr r0, ={const}")
        adicionarLinha(f"    vldr {regVFP}, [r0]")
        return regVFP

    def carregarVariavel(nomeVariavel):
        offset = obterSlot(nomeVariavel)
        idRegVFP = idReg[0] % 32
        idReg[0] += 1
        regVFP = f"d{idRegVFP}"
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
        idRegVFP = idReg[0] % 32 
        idReg[0] += 1
        regVFP = f"d{idRegVFP}"
        adicionarLinha(f"    ldr r0, =varsMemoria")
        adicionarLinha(f"    vldr {regVFP}, [r0, #{offset}]")
        return regVFP

    def processarOperando (operando):
        if isinstance(operando, str):
            try:
                float(operando)
                return carregarValor(operando)
            except ValueError:
                return operando
        return operando

    def gerarInstrucao(registradorA, registradorB, operador):
        idRegVFP = idReg[0] % 32  
        idReg[0] += 1
        registradorResultado = f"d{idRegVFP}"
        if operador == '+':
            adicionarLinha(f"    vadd.f64 {registradorResultado}, {registradorA}, {registradorB}")
        elif operador == '-':
            adicionarLinha(f"    vsub.f64 {registradorResultado}, {registradorA}, {registradorB}")
        elif operador == '*':
            adicionarLinha(f"    vmul.f64 {registradorResultado}, {registradorA}, {registradorB}")
        elif operador == '/':
            adicionarLinha(f"    vdiv.f64 {registradorResultado}, {registradorA}, {registradorB}")
        elif operador == '//':
            adicionarLinha(f"    vdiv.f64 {registradorResultado}, {registradorA}, {registradorB}")
            adicionarLinha(f"    vcvt.s32.f64 s0, {registradorResultado}")
            adicionarLinha(f"    vcvt.f64.s32 {registradorResultado}, s0")
        elif operador == '%':
            indiceRegistradorTemp = idReg[0] % 32 
            idReg[0] += 1
            registradorTemporario = f"d{indiceRegistradorTemp}"
            adicionarLinha(f"    vdiv.f64 {registradorTemporario}, {registradorA}, {registradorB}")
            adicionarLinha(f"    vcvt.s32.f64 s0, {registradorTemporario}")
            adicionarLinha(f"    vcvt.f64.s32 {registradorTemporario}, s0")
            adicionarLinha(f"    vmul.f64 {registradorTemporario}, {registradorTemporario}, {registradorB}")
            adicionarLinha(f"    vsub.f64 {registradorResultado}, {registradorA}, {registradorTemporario}")
        elif operador == '^':
            rotuloLoopPotencia = gerarRotulo("pow_loop")
            rotuloFimPotencia  = gerarRotulo("pow_end")
            adicionarLinha(f"    vmov {registradorResultado}, {registradorA}")
            adicionarLinha(f"    vcvt.s32.f64 s0, {registradorB}")
            adicionarLinha(f"    vmov r4, s0")
            adicionarLinha(f"    subs r4, r4, #1")
            adicionarLinha(f"{rotuloLoopPotencia}:")
            adicionarLinha(f"    ble {rotuloFimPotencia}")
            adicionarLinha(f"    vmul.f64 {registradorResultado}, {registradorResultado}, {registradorA}")
            adicionarLinha(f"    subs r4, r4, #1")
            adicionarLinha(f"    b {rotuloLoopPotencia}")
            adicionarLinha(f"{rotuloFimPotencia}:")
        else:
            raise ValueError(f"Operador desconhecido: {operador}")
        return registradorResultado

    def processarTokens(tokens, numeroExpressao):
        pilhaPrincipal    = []
        pilhaSub = []

        for token in tokens:
            if token == '(':
                pilhaSub.append([])
            elif token == ')':
                expressaoAtualizada = pilhaSub.pop()
                registradorResultado = None

                if len(expressaoAtualizada) == 1:
                    elemento = expressaoAtualizada[0]
                    registradorResultado = carregarVariavel(elemento) if isinstance(elemento, str) else elemento

                elif len(expressaoAtualizada) == 2:
                    operando1, operando2 = expressaoAtualizada
                    if operando2 == "RES":
                        historico_n = int(float(operando1)) if isinstance(operando1, str) else int(operando1)
                        registradorResultado = carregarResultado(numeroExpressao, historico_n)
                    elif isinstance(operando2, str) and operando2.isupper():
                        registrador = processarOperando (operando1)
                        salvarVariavel(operando2, registrador)
                        registradorResultado = registrador
                    else:
                        raise ValueError(f"Comando especial inválido: {expressaoAtualizada}")

                elif len(expressaoAtualizada) == 3:
                    operando_a, operando_b, operador = expressaoAtualizada
                    registradorResultado = gerarInstrucao(processarOperando (operando_a), processarOperando (operando_b), operador)

                else:
                    raise ValueError(f"Expressão malformada dentro dos parênteses: {expressaoAtualizada}")

                if pilhaSub:
                    pilhaSub[-1].append(registradorResultado)
                else:
                    pilhaPrincipal.append(registradorResultado)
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
    adicionarLinha("    push {r4, r5, r6, r7, lr}")
    adicionarLinha("    vpush {d8-d15}")
    adicionarLinha("")

    for indiceExpressao, tokensExpressao in enumerate(listaTokens):
        registradorResultado = processarTokens(tokensExpressao, indiceExpressao)
        if registradorResultado:
            salvarResultado(indiceExpressao, registradorResultado)

    adicionarLinha("")
    adicionarLinha("    vpop {d8-d15}")
    adicionarLinha("    pop {r4, r5, r6, r7, lr}")
    adicionarLinha("    mov r0, #0")
    adicionarLinha("    mov r7, #1")
    adicionarLinha("    svc #0")

    secaoDados = [".section .data", ".align 3"]
    for valorString, const in constNum.items():
        registradorInf, registradorSup = converterDouble(valorString)
        secaoDados.append(f"{const}:")
        secaoDados.append(f"    .word 0x{registradorInf:08X}, 0x{registradorSup:08X}")
    secaoDados.append("")

    secaoBss = [".section .bss", ".align 3", f"varsMemoria: .space {max(slotsMem[0] * 8, 8)}", ""]

    codigoAssembly.extend(secaoDados)
    codigoAssembly.extend(secaoBss)
    codigoAssembly.extend(linhasAssembly)