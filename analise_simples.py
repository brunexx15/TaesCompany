#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análise Simples da Equação de Diferenças do Sistema
==================================================

Este script demonstra como determinar a equação de diferenças
sem dependências externas.
"""

import math

def analisar_equacao_diferencas():
    """
    Análise da equação de diferenças baseada na estrutura fornecida
    """
    print("=" * 70)
    print("DETERMINAÇÃO DA EQUAÇÃO DE DIFERENÇAS DO SISTEMA")
    print("=" * 70)
    
    print("\n📋 ESTRUTURA FORNECIDA:")
    print("-" * 30)
    print("O sistema possui 5 parâmetros identificados como:")
    print("• A: Primeiro parâmetro")
    print("• B: Segundo parâmetro") 
    print("• C: Terceiro parâmetro")
    print("• D: Quarto parâmetro")
    print("• E: Quinto parâmetro")
    
    print("\n🔍 ANÁLISE DA ORDEM DO SISTEMA:")
    print("-" * 35)
    print("Com 5 parâmetros, temos duas possibilidades principais:")
    print("\n1️⃣ SISTEMA DE 2ª ORDEM:")
    print("   y(k) + A·y(k-1) + B·y(k-2) = C·u(k) + D·u(k-1) + E·u(k-2)")
    print("   • 2 coeficientes de saída (A, B)")
    print("   • 3 coeficientes de entrada (C, D, E)")
    
    print("\n2️⃣ SISTEMA DE 1ª ORDEM COM MÚLTIPLAS ENTRADAS:")
    print("   y(k) + A·y(k-1) = B·u(k) + C·u(k-1) + D·u(k-2) + E·u(k-3)")
    print("   • 1 coeficiente de saída (A)")
    print("   • 4 coeficientes de entrada (B, C, D, E)")
    
    print("\n📐 FORMA PADRÃO DA EQUAÇÃO DE DIFERENÇAS:")
    print("-" * 45)
    print("Forma geral:")
    print("y(k) + a₁y(k-1) + a₂y(k-2) + ... + aₙy(k-n) =")
    print("b₀u(k) + b₁u(k-1) + b₂u(k-2) + ... + bₘu(k-m)")
    
    print("\n🎯 INTERPRETAÇÃO DOS PARÂMETROS:")
    print("-" * 35)
    print("┌─────────┬─────────────────────────┬─────────────────────────┐")
    print("│Parâmetro│ Interpretação (2ª ordem)│ Interpretação (1ª ordem)│")
    print("├─────────┼─────────────────────────┼─────────────────────────┤")
    print("│   A     │ Coeficiente de y(k-1)   │ Coeficiente de y(k-1)   │")
    print("│   B     │ Coeficiente de y(k-2)   │ Coeficiente de u(k)     │")
    print("│   C     │ Coeficiente de u(k)     │ Coeficiente de u(k-1)   │")
    print("│   D     │ Coeficiente de u(k-1)   │ Coeficiente de u(k-2)   │")
    print("│   E     │ Coeficiente de u(k-2)   │ Coeficiente de u(k-3)   │")
    print("└─────────┴─────────────────────────┴─────────────────────────┘")
    
    print("\n🔬 MÉTODO DE DETERMINAÇÃO:")
    print("-" * 30)
    print("1. Acessar o conteúdo dos links fornecidos")
    print("2. Identificar os valores numéricos dos parâmetros A, B, C, D, E")
    print("3. Determinar qual estrutura se aplica:")
    print("   • Se A e B são coeficientes de y(k-1) e y(k-2) → 2ª ordem")
    print("   • Se apenas A é coeficiente de y(k-1) → 1ª ordem")
    print("4. Formular a equação de diferenças específica")
    print("5. Verificar a estabilidade do sistema")
    
    print("\n📊 ANÁLISE DE ESTABILIDADE:")
    print("-" * 30)
    print("Para verificar a estabilidade, analisamos as raízes da equação característica:")
    print("\n• Sistema de 2ª ordem: z² + A·z + B = 0")
    print("• Sistema de 1ª ordem: z + A = 0")
    print("\nO sistema será estável se todas as raízes estiverem dentro do")
    print("círculo unitário |z| < 1 no plano complexo.")
    
    print("\n💡 EXEMPLO PRÁTICO:")
    print("-" * 20)
    print("Se os parâmetros fossem: A = -0.5, B = 0.3, C = 1.0, D = 0.2, E = 0.1")
    print("\nEquação de Diferenças (2ª ordem):")
    print("y(k) - 0.5·y(k-1) + 0.3·y(k-2) = 1.0·u(k) + 0.2·u(k-1) + 0.1·u(k-2)")
    
    print("\nEquação de Diferenças (1ª ordem):")
    print("y(k) - 0.5·y(k-1) = 1.0·u(k) + 0.2·u(k-1) + 0.3·u(k-2) + 0.1·u(k-3)")
    
    print("\n🎯 CONCLUSÃO:")
    print("-" * 15)
    print("Para determinar a equação de diferenças exata do sistema fornecido,")
    print("é necessário acessar o conteúdo específico dos links para obter os")
    print("valores numéricos dos parâmetros A, B, C, D, E e então aplicar")
    print("a estrutura apropriada baseada na ordem do sistema identificada.")
    
    print("\n📝 PRÓXIMOS PASSOS:")
    print("-" * 20)
    print("1. Acessar cada link fornecido")
    print("2. Extrair os valores numéricos dos parâmetros")
    print("3. Determinar a ordem do sistema")
    print("4. Formular a equação de diferenças específica")
    print("5. Verificar a estabilidade e características do sistema")
    print("6. Implementar simulação se necessário")

def verificar_estabilidade_exemplo():
    """
    Exemplo de verificação de estabilidade
    """
    print("\n" + "=" * 50)
    print("EXEMPLO DE VERIFICAÇÃO DE ESTABILIDADE")
    print("=" * 50)
    
    # Exemplo com parâmetros hipotéticos
    A, B = -0.5, 0.3
    
    print(f"\nParâmetros: A = {A}, B = {B}")
    print("\nEquação característica: z² + A·z + B = 0")
    print(f"Substituindo: z² + ({A})·z + ({B}) = 0")
    print(f"Simplificando: z² - 0.5·z + 0.3 = 0")
    
    # Cálculo das raízes usando a fórmula quadrática
    # z = (-A ± √(A² - 4B)) / 2
    discriminante = A**2 - 4*B
    print(f"\nDiscriminante: A² - 4B = {A}² - 4·{B} = {discriminante}")
    
    if discriminante >= 0:
        z1 = (-A + math.sqrt(discriminante)) / 2
        z2 = (-A - math.sqrt(discriminante)) / 2
        print(f"Raízes reais: z1 = {z1:.3f}, z2 = {z2:.3f}")
    else:
        parte_real = -A / 2
        parte_imaginaria = math.sqrt(-discriminante) / 2
        z1 = complex(parte_real, parte_imaginaria)
        z2 = complex(parte_real, -parte_imaginaria)
        print(f"Raízes complexas: z1 = {z1:.3f}, z2 = {z2:.3f}")
    
    # Verificar estabilidade
    if discriminante >= 0:
        modulo1 = abs(z1)
        modulo2 = abs(z2)
        estavel = modulo1 < 1 and modulo2 < 1
        print(f"\nMódulos: |z1| = {modulo1:.3f}, |z2| = {modulo2:.3f}")
    else:
        modulo1 = abs(z1)
        modulo2 = abs(z2)
        estavel = modulo1 < 1 and modulo2 < 1
        print(f"\nMódulos: |z1| = {modulo1:.3f}, |z2| = {modulo2:.3f}")
    
    print(f"\nSistema estável: {'Sim' if estavel else 'Não'}")
    print("(Estável se |z| < 1 para todas as raízes)")

if __name__ == "__main__":
    analisar_equacao_diferencas()
    verificar_estabilidade_exemplo()