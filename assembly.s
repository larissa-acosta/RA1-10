.section .data
.align 3
cst_1000_0:
    .word 0x00000000, 0x408F4000
cst_2345_1:
    .word 0x00000000, 0x40A25200
cst_9876_2:
    .word 0x00000000, 0x40C34A00
cst_38_3:
    .word 0x00000000, 0x40430000
cst_27_4:
    .word 0x00000000, 0x403B0000
cst_9999_5:
    .word 0x00000000, 0x40C38780
cst_3_6:
    .word 0x00000000, 0x40080000
cst_2000_7:
    .word 0x00000000, 0x409F4000
cst_9_8:
    .word 0x00000000, 0x40220000
cst_4_9:
    .word 0x00000000, 0x40100000
cst_7531_10:
    .word 0x00000000, 0x40BD6B00
cst_0d5:
    .word 0x00000000, 0x3FE00000
cst_0d0:
    .word 0x00000000, 0x00000000
seg7_tabela:
    .byte 0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F

.section .bss
.align 3
varsMemoria: .space 88

.section .text
.global _start
_start:

    ldr r0, =cst_1000_0
    vldr d0, [r0]
    ldr r0, =cst_2345_1
    vldr d1, [r0]
    vadd.f64 d2, d0, d1
    ldr r0, =varsMemoria
    vstr d2, [r0, #0]
    ldr r0, =cst_9876_2
    vldr d3, [r0]
    ldr r0, =cst_2345_1
    vldr d4, [r0]
    vsub.f64 d5, d3, d4
    ldr r0, =varsMemoria
    vstr d5, [r0, #8]
    ldr r0, =cst_38_3
    vldr d6, [r0]
    ldr r0, =cst_27_4
    vldr d7, [r0]
    vmul.f64 d8, d6, d7
    ldr r0, =varsMemoria
    vstr d8, [r0, #16]
    ldr r0, =cst_9999_5
    vldr d9, [r0]
    ldr r0, =cst_3_6
    vldr d10, [r0]
    vdiv.f64 d11, d9, d10
    ldr r0, =varsMemoria
    vstr d11, [r0, #24]
    ldr r0, =varsMemoria
    vldr d12, [r0, #24]
    ldr r0, =varsMemoria
    vstr d12, [r0, #32]
    ldr r0, =varsMemoria
    vldr d13, [r0, #24]
    ldr r0, =cst_2000_7
    vldr d14, [r0]
    vdiv.f64 d16, d13, d14
    vcvt.s32.f64 s0, d16
    vcvt.f64.s32 d16, s0
    vmul.f64 d16, d16, d14
    vsub.f64 d15, d13, d16
    ldr r0, =varsMemoria
    vstr d15, [r0, #40]
    ldr r0, =cst_9_8
    vldr d17, [r0]
    ldr r0, =cst_4_9
    vldr d18, [r0]
    ldr r0, =cst_0d0
    vldr d31, [r0]
    vadd.f64 d19, d17, d31
    vcvt.s32.f64 s0, d18
    vmov r4, s0
    cmp r4, #1
    ble pow_end_1
    sub r4, r4, #1
pow_loop_0:
    vmul.f64 d19, d19, d17
    subs r4, r4, #1
    bgt pow_loop_0
pow_end_1:
    ldr r0, =varsMemoria
    vstr d19, [r0, #48]
    ldr r0, =cst_7531_10
    vldr d20, [r0]
    ldr r0, =varsMemoria
    vstr d20, [r0, #80]
    ldr r0, =varsMemoria
    vstr d20, [r0, #56]
    ldr r0, =varsMemoria
    vldr d21, [r0, #80]
    ldr r0, =cst_2000_7
    vldr d22, [r0]
    vsub.f64 d23, d21, d22
    ldr r0, =cst_4_9
    vldr d24, [r0]
    vdiv.f64 d25, d23, d24
    vcvt.s32.f64 s0, d25
    vcvt.f64.s32 d25, s0
    ldr r0, =varsMemoria
    vstr d25, [r0, #64]
    ldr r0, =varsMemoria
    vldr d26, [r0, #80]
    ldr r0, =varsMemoria
    vldr d27, [r0, #64]
    vadd.f64 d28, d26, d27
    ldr r0, =varsMemoria
    vstr d28, [r0, #72]

    ldr r0, =cst_0d5
    vldr d31, [r0]
    vadd.f64 d0, d28, d31
    vcvt.s32.f64 s0, d0
    vmov r0, s0
    cmp r0, #0
    movlt r0, #0
    mov r5, #0x270F
    cmp r0, r5
    movgt r0, r5
    mov r7, #0
dig_1000_loop:
    cmp r0, #1000
    blt dig_1000_fim
    sub r0, r0, #1000
    add r7, r7, #1
    b dig_1000_loop
dig_1000_fim:
    mov r8, #0
dig_100_loop:
    cmp r0, #100
    blt dig_100_fim
    sub r0, r0, #100
    add r8, r8, #1
    b dig_100_loop
dig_100_fim:
    mov r9, #0
dig_10_loop:
    cmp r0, #10
    blt dig_10_fim
    sub r0, r0, #10
    add r9, r9, #1
    b dig_10_loop
dig_10_fim:
    mov r10, r0
    ldr r3, =seg7_tabela
    ldrb r7, [r3, r7]
    ldrb r8, [r3, r8]
    ldrb r9, [r3, r9]
    ldrb r10, [r3, r10]
    mov r6, #0
    orr r6, r6, r7, lsl #24
    orr r6, r6, r8, lsl #16
    orr r6, r6, r9, lsl #8
    orr r6, r6, r10
    ldr r1, =0xFF200020
    str r6, [r1]


fim_programa:
    b fim_programa
