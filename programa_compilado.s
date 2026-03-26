.section .data
.align 3
cst_10d5_0:
    .word 0x00000000, 0x40250000
cst_2d0_1:
    .word 0x00000000, 0x40000000
cst_15d0_2:
    .word 0x00000000, 0x402E0000
cst_3d0_3:
    .word 0x00000000, 0x40080000
cst_4d0_4:
    .word 0x00000000, 0x40100000
cst_2d5_5:
    .word 0x00000000, 0x40040000
cst_20d0_6:
    .word 0x00000000, 0x40340000
cst_10d0_7:
    .word 0x00000000, 0x40240000
cst_50d5_8:
    .word 0x00000000, 0x40494000
cst_0d5:
    .word 0x00000000, 0x3FE00000
seg7_tabela:
    .byte 0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F

.section .bss
.align 3
varsMemoria: .space 88

.section .text
.global _start
_start:
    push {r4, r5, r6, r7, lr}
    vpush {d8-d15}

    ldr r0, =cst_10d5_0
    vldr d0, [r0]
    ldr r0, =cst_2d0_1
    vldr d1, [r0]
    vadd.f64 d2, d0, d1
    ldr r0, =varsMemoria
    vstr d2, [r0, #0]
    ldr r0, =cst_15d0_2
    vldr d3, [r0]
    ldr r0, =cst_3d0_3
    vldr d4, [r0]
    vsub.f64 d5, d3, d4
    ldr r0, =varsMemoria
    vstr d5, [r0, #8]
    ldr r0, =cst_4d0_4
    vldr d6, [r0]
    ldr r0, =cst_2d5_5
    vldr d7, [r0]
    vmul.f64 d8, d6, d7
    ldr r0, =varsMemoria
    vstr d8, [r0, #16]
    ldr r0, =cst_20d0_6
    vldr d9, [r0]
    ldr r0, =cst_4d0_4
    vldr d10, [r0]
    vdiv.f64 d11, d9, d10
    ldr r0, =varsMemoria
    vstr d11, [r0, #24]
    ldr r0, =cst_10d0_7
    vldr d12, [r0]
    ldr r0, =cst_3d0_3
    vldr d13, [r0]
    vdiv.f64 d14, d12, d13
    vcvt.s32.f64 s0, d14
    vcvt.f64.s32 d14, s0
    ldr r0, =varsMemoria
    vstr d14, [r0, #32]
    ldr r0, =cst_10d0_7
    vldr d15, [r0]
    ldr r0, =cst_3d0_3
    vldr d16, [r0]
    vdiv.f64 d18, d15, d16
    vcvt.s32.f64 s0, d18
    vcvt.f64.s32 d18, s0
    vmul.f64 d18, d18, d16
    vsub.f64 d17, d15, d18
    ldr r0, =varsMemoria
    vstr d17, [r0, #40]
    ldr r0, =cst_2d0_1
    vldr d19, [r0]
    ldr r0, =cst_3d0_3
    vldr d20, [r0]
    vmov d21, d19
    vcvt.s32.f64 s0, d20
    vmov r4, s0
    subs r4, r4, #1
pow_loop_0:
    ble pow_end_1
    vmul.f64 d21, d21, d19
    subs r4, r4, #1
    b pow_loop_0
pow_end_1:
    ldr r0, =varsMemoria
    vstr d21, [r0, #48]
    ldr r0, =varsMemoria
    vldr d22, [r0, #40]
    ldr r0, =varsMemoria
    vstr d22, [r0, #56]
    ldr r0, =cst_50d5_8
    vldr d23, [r0]
    ldr r0, =varsMemoria
    vstr d23, [r0, #80]
    ldr r0, =varsMemoria
    vstr d23, [r0, #64]
    ldr r0, =varsMemoria
    vldr d24, [r0, #80]
    ldr r0, =varsMemoria
    vldr d25, [r0, #64]
    vadd.f64 d26, d24, d25
    ldr r0, =cst_2d0_1
    vldr d27, [r0]
    vmul.f64 d28, d26, d27
    ldr r0, =varsMemoria
    vstr d28, [r0, #72]

    ldr r0, =cst_0d5
    vldr d31, [r0]
    vadd.f64 d0, d28, d31
    vcvt.s32.f64 s0, d0
    vmov r2, s0
    mov r0, r2
    mov r7, #0
dig_1000_loop:
    cmp r0, #1000
    subge r0, r0, #1000
    addge r7, r7, #1
    bge dig_1000_loop
    mov r8, #0
dig_100_loop:
    cmp r0, #100
    subge r0, r0, #100
    addge r8, r8, #1
    bge dig_100_loop
    mov r9, #0
dig_10_loop:
    cmp r0, #10
    subge r0, r0, #10
    addge r9, r9, #1
    bge dig_10_loop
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


    vpop {d8-d15}
    pop {r4, r5, r6, r7, lr}
    mov r0, #0
    mov r7, #1
    svc #0
