# Determinação da Equação de Diferenças do Sistema

## 📋 Estrutura Fornecida

O sistema possui 5 parâmetros identificados como **A**, **B**, **C**, **D**, **E** através dos links fornecidos:

- **A**: https://univirtus.uninter.com/ava/repositorio/SistemaRepositorioPublico/?id=JcbQ9MzjileoVGF47aHO9r3WYRPEF6pYecLLl3Acbx7g698B+QyLkOavgfgZf0nCWxC/sZxP1iw9ATeg6ygmv2GyKhPnnjNHPTqgKEuBvkas0Vue7zHA3XmFgMZy5KQOWjiK91h80Tw4qYNmULPTrA==
- **B**: https://univirtus.uninter.com/ava/repositorio/SistemaRepositorioPublico/?id=JcbQ9MzjileoVGF47aHO9jqYBXjLxiO9YQ8/MuimjtFb6IbRmH9LX1kYo3Ps9yeDN6O/RZFyj/mQpw3pLQDj1+na2NOwVgCHoYUtJcst7iUNs/t50JiWmCj8lBaZwQJN9HSTEZRDmGWKeZGcDLmPtg==
- **C**: https://univirtus.uninter.com/ava/repositorio/SistemaRepositorioPublico/?id=JcbQ9MzjileoVGF47aHO9lw93q+S1Ogz3Qgh2jZiizqLPqUQ62ozAJv3TtJTnLuImPdVxGxGxSGEt5+a03GbiaXIblTcGp/XYFo+gjCwTR+27gNuVQT8qByGzAzIGxcdm9Hawal/5htWljWEsnHcNw==
- **D**: https://univirtus.uninter.com/ava/repositorio/SistemaRepositorioPublico/?id=JcbQ9MzjileoVGF47aHO9p9T0NxS5tm5KPu0GA5+aOPQ0ETe9Jw34rYkqKljYROiVyPBNOPLrq6Xk/5djnOq0VZbSGg0hQMRMPwUl7Ul+X6SB5Xf49QSebNY4ALKq2n+ESZYEad71yJiTrnWwS81MQ==
- **E**: https://univirtus.uninter.com/ava/repositorio/SistemaRepositorioPublico/?id=JcbQ9MzjileoVGF47aHO9vqwJEiKpJRQZ8Bwf5tazGZLANBgLI1K1mMz584i0jA5H62eOdJUO4nwehFE7kxBOonQqNNDRSELbWsi0F349O/yFymAoYMgBcB3azNYj2/CZidPitsHFru0JGRNGAxpiA==

## 🔍 Análise da Ordem do Sistema

Com 5 parâmetros, temos **duas possibilidades principais**:

### 1️⃣ Sistema de 2ª Ordem
```
y(k) + A·y(k-1) + B·y(k-2) = C·u(k) + D·u(k-1) + E·u(k-2)
```
- **2 coeficientes de saída** (A, B)
- **3 coeficientes de entrada** (C, D, E)

### 2️⃣ Sistema de 1ª Ordem com Múltiplas Entradas
```
y(k) + A·y(k-1) = B·u(k) + C·u(k-1) + D·u(k-2) + E·u(k-3)
```
- **1 coeficiente de saída** (A)
- **4 coeficientes de entrada** (B, C, D, E)

## 📐 Forma Padrão da Equação de Diferenças

**Forma geral:**
```
y(k) + a₁y(k-1) + a₂y(k-2) + ... + aₙy(k-n) = 
b₀u(k) + b₁u(k-1) + b₂u(k-2) + ... + bₘu(k-m)
```

## 🎯 Interpretação dos Parâmetros

| Parâmetro | Interpretação (2ª ordem) | Interpretação (1ª ordem) |
|-----------|---------------------------|---------------------------|
| **A**     | Coeficiente de y(k-1)     | Coeficiente de y(k-1)     |
| **B**     | Coeficiente de y(k-2)     | Coeficiente de u(k)       |
| **C**     | Coeficiente de u(k)       | Coeficiente de u(k-1)     |
| **D**     | Coeficiente de u(k-1)     | Coeficiente de u(k-2)     |
| **E**     | Coeficiente de u(k-2)     | Coeficiente de u(k-3)     |

## 🔬 Método de Determinação

1. **Acessar o conteúdo dos links fornecidos**
2. **Identificar os valores numéricos dos parâmetros A, B, C, D, E**
3. **Determinar qual estrutura se aplica:**
   - Se A e B são coeficientes de y(k-1) e y(k-2) → **2ª ordem**
   - Se apenas A é coeficiente de y(k-1) → **1ª ordem**
4. **Formular a equação de diferenças específica**
5. **Verificar a estabilidade do sistema**

## 📊 Análise de Estabilidade

Para verificar a estabilidade, analisamos as raízes da equação característica:

- **Sistema de 2ª ordem:** `z² + A·z + B = 0`
- **Sistema de 1ª ordem:** `z + A = 0`

O sistema será **estável** se todas as raízes estiverem dentro do círculo unitário `|z| < 1` no plano complexo.

## 💡 Exemplo Prático

Se os parâmetros fossem: **A = -0.5, B = 0.3, C = 1.0, D = 0.2, E = 0.1**

### Equação de Diferenças (2ª ordem):
```
y(k) - 0.5·y(k-1) + 0.3·y(k-2) = 1.0·u(k) + 0.2·u(k-1) + 0.1·u(k-2)
```

### Equação de Diferenças (1ª ordem):
```
y(k) - 0.5·y(k-1) = 1.0·u(k) + 0.2·u(k-1) + 0.3·u(k-2) + 0.1·u(k-3)
```

## 🎯 Conclusão

Para determinar a **equação de diferenças exata** do sistema fornecido, é necessário:

1. **Acessar o conteúdo específico dos links** para obter os valores numéricos dos parâmetros A, B, C, D, E
2. **Aplicar a estrutura apropriada** baseada na ordem do sistema identificada
3. **Verificar a estabilidade** e características do sistema resultante

## 📝 Próximos Passos

1. ✅ Acessar cada link fornecido
2. ✅ Extrair os valores numéricos dos parâmetros
3. ✅ Determinar a ordem do sistema
4. ✅ Formular a equação de diferenças específica
5. ✅ Verificar a estabilidade e características do sistema
6. ✅ Implementar simulação se necessário

---

**Nota:** Este documento fornece a estrutura metodológica para determinar a equação de diferenças. Os valores numéricos específicos dos parâmetros A, B, C, D, E devem ser obtidos acessando os links fornecidos.