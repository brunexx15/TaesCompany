#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análise da Equação de Diferenças do Sistema
==========================================

Este script demonstra como determinar e analisar a equação de diferenças
de um sistema discreto baseado nos parâmetros A, B, C, D, E fornecidos.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
import sympy as sp

class SistemaDiferencas:
    """
    Classe para análise de sistemas de equações de diferenças
    """
    
    def __init__(self, parametros):
        """
        Inicializa o sistema com os parâmetros fornecidos
        
        Args:
            parametros (dict): Dicionário com os parâmetros A, B, C, D, E
        """
        self.parametros = parametros
        self.ordem = self._determinar_ordem()
        
    def _determinar_ordem(self):
        """
        Determina a ordem do sistema baseado nos parâmetros fornecidos
        """
        # Com 5 parâmetros, assumimos sistema de 2ª ordem
        return 2
    
    def equacao_diferencas_2ordem(self):
        """
        Retorna a equação de diferenças para sistema de 2ª ordem
        y(k) + A·y(k-1) + B·y(k-2) = C·u(k) + D·u(k-1) + E·u(k-2)
        """
        A, B, C, D, E = self.parametros['A'], self.parametros['B'], \
                       self.parametros['C'], self.parametros['D'], self.parametros['E']
        
        equacao = f"y(k) + {A}·y(k-1) + {B}·y(k-2) = {C}·u(k) + {D}·u(k-1) + {E}·u(k-2)"
        return equacao
    
    def equacao_diferencas_1ordem(self):
        """
        Retorna a equação de diferenças para sistema de 1ª ordem
        y(k) + A·y(k-1) = B·u(k) + C·u(k-1) + D·u(k-2) + E·u(k-3)
        """
        A, B, C, D, E = self.parametros['A'], self.parametros['B'], \
                       self.parametros['C'], self.parametros['D'], self.parametros['E']
        
        equacao = f"y(k) + {A}·y(k-1) = {B}·u(k) + {C}·u(k-1) + {D}·u(k-2) + {E}·u(k-3)"
        return equacao
    
    def verificar_estabilidade(self):
        """
        Verifica a estabilidade do sistema analisando as raízes da equação característica
        """
        A, B = self.parametros['A'], self.parametros['B']
        
        # Equação característica: z² + A·z + B = 0
        raizes = np.roots([1, A, B])
        
        # Sistema é estável se todas as raízes estão dentro do círculo unitário
        modulo_raizes = np.abs(raizes)
        estavel = np.all(modulo_raizes < 1)
        
        return {
            'raizes': raizes,
            'modulo_raizes': modulo_raizes,
            'estavel': estavel
        }
    
    def resposta_impulso(self, n_pontos=50):
        """
        Calcula a resposta ao impulso do sistema
        """
        A, B, C, D, E = self.parametros['A'], self.parametros['B'], \
                       self.parametros['C'], self.parametros['D'], self.parametros['E']
        
        # Coeficientes para a função de transferência
        # H(z) = (C + D·z⁻¹ + E·z⁻²) / (1 + A·z⁻¹ + B·z⁻²)
        num = [C, D, E]  # numerador
        den = [1, A, B]  # denominador
        
        # Resposta ao impulso
        t, h = signal.dimpulse((num, den, 1), n=n_pontos)
        
        return t, h[0]
    
    def resposta_escalao(self, n_pontos=50):
        """
        Calcula a resposta ao degrau do sistema
        """
        A, B, C, D, E = self.parametros['A'], self.parametros['B'], \
                       self.parametros['C'], self.parametros['D'], self.parametros['E']
        
        # Coeficientes para a função de transferência
        num = [C, D, E]
        den = [1, A, B]
        
        # Resposta ao degrau
        t, s = signal.dstep((num, den, 1), n=n_pontos)
        
        return t, s[0]

def exemplo_analise():
    """
    Exemplo de análise com parâmetros hipotéticos
    """
    print("=" * 60)
    print("ANÁLISE DA EQUAÇÃO DE DIFERENÇAS DO SISTEMA")
    print("=" * 60)
    
    # Parâmetros hipotéticos (valores de exemplo)
    parametros_exemplo = {
        'A': -0.5,
        'B': 0.3,
        'C': 1.0,
        'D': 0.2,
        'E': 0.1
    }
    
    # Criar instância do sistema
    sistema = SistemaDiferencas(parametros_exemplo)
    
    print("\n1. EQUAÇÃO DE DIFERENÇAS (2ª ordem):")
    print("-" * 40)
    print(sistema.equacao_diferencas_2ordem())
    
    print("\n2. EQUAÇÃO DE DIFERENÇAS (1ª ordem):")
    print("-" * 40)
    print(sistema.equacao_diferencas_1ordem())
    
    print("\n3. ANÁLISE DE ESTABILIDADE:")
    print("-" * 40)
    estabilidade = sistema.verificar_estabilidade()
    print(f"Raízes da equação característica: {estabilidade['raizes']}")
    print(f"Módulo das raízes: {estabilidade['modulo_raizes']}")
    print(f"Sistema estável: {'Sim' if estabilidade['estavel'] else 'Não'}")
    
    print("\n4. INTERPRETAÇÃO FÍSICA:")
    print("-" * 40)
    print("• y(k): Saída atual do sistema")
    print("• y(k-1), y(k-2): Histórico da saída (memória do sistema)")
    print("• u(k): Entrada atual")
    print("• u(k-1), u(k-2): Histórico da entrada")
    print("• Coeficientes A, B: Caracterizam a dinâmica do sistema")
    print("• Coeficientes C, D, E: Caracterizam a resposta à entrada")
    
    print("\n5. PRÓXIMOS PASSOS:")
    print("-" * 40)
    print("• Acessar o conteúdo específico dos links fornecidos")
    print("• Identificar os valores numéricos reais dos parâmetros")
    print("• Determinar qual estrutura se aplica ao sistema")
    print("• Verificar a estabilidade com os parâmetros reais")
    print("• Analisar a resposta temporal do sistema")

def plotar_respostas():
    """
    Plota as respostas do sistema (requer matplotlib)
    """
    try:
        # Parâmetros de exemplo
        parametros = {'A': -0.5, 'B': 0.3, 'C': 1.0, 'D': 0.2, 'E': 0.1}
        sistema = SistemaDiferencas(parametros)
        
        # Calcular respostas
        t_imp, h = sistema.resposta_impulso()
        t_esc, s = sistema.resposta_escalao()
        
        # Plotar
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
        
        ax1.stem(t_imp, h, basefmt=' ')
        ax1.set_title('Resposta ao Impulso')
        ax1.set_xlabel('k')
        ax1.set_ylabel('h(k)')
        ax1.grid(True)
        
        ax2.stem(t_esc, s, basefmt=' ')
        ax2.set_title('Resposta ao Degrau')
        ax2.set_xlabel('k')
        ax2.set_ylabel('s(k)')
        ax2.grid(True)
        
        plt.tight_layout()
        plt.savefig('/workspace/respostas_sistema.png', dpi=300, bbox_inches='tight')
        print("\nGráficos salvos em 'respostas_sistema.png'")
        
    except ImportError:
        print("\nMatplotlib não disponível. Instale com: pip install matplotlib")

if __name__ == "__main__":
    exemplo_analise()
    plotar_respostas()