import struct

def float_to_ieee754(numero):
    packed = struct.pack('>f', numero)
    bits = int.from_bytes(packed, 'big')
    binario = format(bits, '032b')
    sinal = binario[0]
    expoente = binario[1:9]
    mantissa = binario[9:]
    return sinal, expoente, mantissa, binario

def ieee754_to_float(sinal, expoente, mantissa):
    bits = int(sinal + expoente + mantissa, 2)
    packed = bits.to_bytes(4, 'big')
    return struct.unpack('>f', packed)[0]

def soma_ieee754(a, b):
    s1, e1, m1, b1 = float_to_ieee754(a)
    s2, e2, m2, b2 = float_to_ieee754(b)
    resultado = ieee754_to_float(
        *float_to_ieee754(a + b)[:3]
    )
    return resultado, float_to_ieee754(a + b)

def mostrar_ieee754(numero):
    s, e, m, bits = float_to_ieee754(numero)
    print(f"\nNumero: {numero}")
    print(f"  Sinal:     {s}")
    print(f"  Expoente:  {e} (decimal: {int(e,2)} - vies 127 = {int(e,2)-127})")
    print(f"  Mantissa:  {m}")
    print(f"  Binario completo: {bits}")

print("=== Calculadora IEEE 754 - Precisao Simples (32 bits) ===\n")

a = float(input("Digite o primeiro numero: "))
b = float(input("Digite o segundo numero: "))

print("\n--- Representacao IEEE 754 ---")
mostrar_ieee754(a)
mostrar_ieee754(b)

resultado_calc, (s, e, m, bits) = soma_ieee754(a, b)
resultado_python = a + b

print("\n--- Resultado da Soma ---")
print(f"  Nossa calculadora: {resultado_calc}")
print(f"  Python direto (a+b): {resultado_python}")
print(f"  Representacao IEEE 754 do resultado:")
mostrar_ieee754(resultado_calc)

diferenca = abs(resultado_calc - resultado_python)
print(f"\n--- Comparacao ---")
print(f"  Diferenca absoluta: {diferenca}")
if diferenca == 0:
    print("  Os resultados sao identicos.")
else:
    print("  Ha diferenca! Isso ocorre por erros de arredondamento.")

print("\n--- Exemplo classico de imprecisao ---")
x = 0.1
y = 0.2
soma = x + y
print(f"  0.1 + 0.2 = {soma} (esperado: 0.3)")
print(f"  0.1 + 0.2 == 0.3 ? {soma == 0.3}")
_, _, _, bits01 = float_to_ieee754(0.1)
_, _, _, bits02 = float_to_ieee754(0.2)
_, _, _, bits03 = float_to_ieee754(0.3)
_, _, _, bits_soma = float_to_ieee754(soma)
print(f"  IEEE 754 de 0.3:       {bits03}")
print(f"  IEEE 754 de 0.1+0.2:   {bits_soma}")