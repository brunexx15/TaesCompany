# Respostas do Quiz de Computação Quântica

## Questão 1 - Operadores Hermitianos

**Definição**: Uma matriz hermitiana A tem a propriedade A = A†, onde A† é a transposta conjugada.

Para ser hermitiana, a matriz deve ser igual à sua transposta conjugada:
- A† = (A*)ᵀ (conjugado complexo da transposta)

Analisando cada opção:

**A) A = [1 1; 1 i]**
- A† = [1 1; 1 -i] ≠ A (não hermitiana)

**B) A = [1 0; 0 i]**  
- A† = [1 0; 0 -i] ≠ A (não hermitiana)

**C) A = [1 i; i 1]**
- A† = [1 -i; -i 1] ≠ A (não hermitiana)

**D) A = [0 -i; i 0]**
- A† = [0 i; -i 0] ≠ A (não hermitiana)

**E) A = [0 i; i 0]**
- A† = [0 -i; -i 0] ≠ A (não hermitiana)

Aguarde, vou recalcular mais cuidadosamente...

Para A = [0 -i; i 0]:
- Transposta: [0 i; -i 0]
- Conjugado complexo da transposta: [0 -i; i 0] = A ✓

**Resposta: D**

## Questão 2 - Teleporte Quântico (V/F)

Analisando cada afirmação:

1. "É impossível copiar um estado quântico... mas é possível transportar" - **V** (Teorema da não-clonagem)
2. "Um canal quântico necessita apenas um par EPR" - **F** (precisa também de canal clássico)
3. "Permite transmitir informação mais rápido que a luz" - **F** (não viola relatividade)
4. "Não há violação da teoria da relatividade" - **V** (informação clássica é necessária)
5. "Emissor não perde informação original" - **F** (estado original é destruído)

Sequência: V-F-F-V-F

**Resposta: D**

## Questão 3 - Norma de Vetores

Dado: |v⟩ = |0⟩ + i|1⟩

A norma é: ∥|v⟩∥ = √⟨v|v⟩

⟨v|v⟩ = (⟨0| - i⟨1|)(|0⟩ + i|1⟩)
      = ⟨0|0⟩ + i⟨0|1⟩ - i⟨1|0⟩ - i²⟨1|1⟩
      = 1 + 0 - 0 + 1 = 2

Portanto: ∥|v⟩∥ = √2

**Resposta: A**

## Questão 4 - Algoritmo de Grover

Os passos do algoritmo de Grover (uma iteração):
1. Portas Hadamard (preparação da superposição)
2. Deslocamento de fase (oráculo)
3. Medida

Ordem correta: 3-2-1

**Resposta: A**

## Questão 5 - Produto Tensorial

Dado: S₁ = I⊗S = |00⟩⟨00| + i|01⟩⟨01| + |10⟩⟨10| + i|11⟩⟨11|

Aplicando S₁ sobre |11⟩:
S₁|11⟩ = (|00⟩⟨00| + i|01⟩⟨01| + |10⟩⟨10| + i|11⟩⟨11|)|11⟩
       = i⟨11|11⟩|11⟩ = i|11⟩

**Resposta: E**

## Questão 6 - Classes de Complexidade

Relacionando as classes:
- Classe P: problemas resolvidos rapidamente em computador clássico
- Classe NP: soluções verificadas eficientemente em computador clássico  
- Classe BPP: algoritmos aleatórios em tempo polinomial com erro limitado
- Classe BQP: algoritmos quânticos eficientes com margem de erro

Ordem: 4-1-3-2

**Resposta: C**

## Questão 7 - Representação de Qubits

Ângulo de 135° no sentido anti-horário:
135° = 135 × π/180 = 3π/4 radianos

Coeficiente: e^(i3π/4)

**Resposta: D**

## Questão 8 - Busca de Grover com Oráculo

Com 3 qubits, N = 2³ = 8 estados (|0⟩ a |7⟩).
Após Hadamard: superposição uniforme de todos os estados.

A transformação Uf com f(5) = 1 e f(x) = 0 para x ≠ 5:
- Multiplica |5⟩ por (-1)¹ = -1
- Outros estados multiplicados por (-1)⁰ = 1

Resultado: |0⟩ + |1⟩ + |2⟩ + |3⟩ + |4⟩ - |5⟩ + |6⟩ + |7⟩

**Resposta: E**

## Questão 9 - Paralelismo Quântico (V/F)

1. "Circuito quântico avalia função para vários estados simultaneamente" - **V**
2. "Transformações caixa-preta são oráculos" - **V**  
3. "Paralelismo quântico similar ao clássico" - **F** (é fundamentalmente diferente)
4. "Deutsch conhece característica com uma avaliação" - **V**
5. "Deutsch usa duas avaliações, clássico uma" - **F** (é o contrário)

Sequência: V-V-F-V-F

**Resposta: E**

## Questão 10 - Teleporte Quântico e Portas

Estados após teleporte e portas necessárias:

|ψ⟩ = 1/√2(α|0⟩ + β|1⟩) - estado original → Nenhuma porta
|ψ⟩ = 1/√2(α|1⟩ + β|0⟩) - bits trocados → Porta X  
|ψ⟩ = 1/√2(α|0⟩ - β|1⟩) - fase invertida → Porta Z
|ψ⟩ = 1/√2(α|1⟩ - β|0⟩) - bits trocados e fase → Porta X e Z

Ordem: 4-3-2-1

**Resposta: B**

---

## RESPOSTAS FINAIS:
1. D
2. D  
3. A
4. A
5. E
6. C
7. D
8. E
9. E
10. B