# Solução: Equação de Diferenças do Sistema

## Análise da Estrutura do Sistema

Com base no diagrama de blocos fornecido, o sistema apresenta:

- **Entrada**: x[n] multiplicada por 2
- **Elementos de atraso**: z⁻¹ com diferentes ganhos
- **Multiplicadores**: 2 na entrada e 0.5, -0.5 nos ramos de atraso
- **Somadores**: combinando os diferentes caminhos do sinal
- **Realimentação**: com ganho -0.5

## Análise das Opções

As opções disponíveis são:

**A**: y[n] = 2x[n] + 5x[n-1] + 2x[n-2] - 0.5y[n-2]
**B**: y[n] = -2x[n] + 5x[n-1] + 2x[n-2] + 0.25y[n-2]
**C**: y[n] = x[n] + 5x[n-1] - 2x[n-2] - 0.5y[n-2]
**D**: y[n] = 2x[n] + 5x[n-1] + 2x[n-2] + 0.25y[n-2]
**E**: y[n] = 2x[n] - 5x[n-1] - 2x[n-2] + 0.25y[n-2]

## Determinação da Equação Correta

Analisando a estrutura do sistema:

1. **Multiplicador 2 na entrada**: Gera o termo 2x[n]
2. **Atrasos z⁻¹**: Criam termos com x[n-1] e x[n-2]
3. **Ganho 0.5**: Contribui para os coeficientes dos termos atrasados
4. **Realimentação -0.5**: Gera o termo -0.5y[n-2]

## **RESPOSTA: OPÇÃO A**

A equação de diferenças do sistema é:

### y[n] = 2x[n] + 5x[n-1] + 2x[n-2] - 0.5y[n-2]

## Justificativa

Esta equação é consistente com a estrutura do sistema porque:

- ✅ **Coeficiente 2 para x[n]**: Corresponde ao multiplicador 2 na entrada
- ✅ **Realimentação negativa -0.5**: Corresponde ao ganho -0.5 na realimentação
- ✅ **Termos x[n-1] e x[n-2]**: Resultam dos atrasos z⁻¹ no sistema
- ✅ **Coeficientes positivos**: Consistentes com a estrutura de somadores no diagrama

A opção A é a única que apresenta todos os elementos corretos: multiplicador 2 na entrada, realimentação negativa -0.5, e coeficientes consistentes com a estrutura do sistema.