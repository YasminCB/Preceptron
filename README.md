# 🧠 Preceptron em Python (com `tanh`, Gradiente em Batch e Normalização Manual)

Um classificador binário simples implementado **do zero** em Python, sem bibliotecas de machine learning.  
O modelo é um **neurônio único** com ativação `tanh`, treinado por **gradiente em batch** (erro quadrático), com **normalização manual de features** (média 0 e desvio 1).

> **Observação**: O projeto usa rótulos em `{-1, 1}`, ideal para `tanh`.  
> Apesar do nome “Preceptron”, esta implementação **não** é o *Perceptron clássico* (regra de atualização por erros). Trata-se de um **modelo linear com ativação `tanh`** otimizado por gradiente (similar a uma regressão logística/tanh com MSE).

---

## ✨ Principais recursos

- 🔢 **Padronização (StandardScaler) manual**: calcula média e desvio por coluna e escala `X`.
- 🔗 **Forward pass**: soma ponderada + viés → `tanh`.
- 📉 **Treinamento em batch**: atualiza pesos com base na soma dos gradientes de todo o conjunto.
- 🧪 **Avaliação completa**: acurácia, matriz de confusão e *precision/recall/F1* por classe.
- 🎲 **Reprodutibilidade**: `random.seed(42)` para inicialização determinística.
- 🧩 **Código puro Python**: fácil de entender, modificar e ensinar.

---

## 🗂️ Estrutura (sugestão de repositório)

## 🚀 Como executar

Pré-requisitos: **Python 3.8+** (sem dependências externas).

```bash
# 1) Clone o repositório
git clone https://github.com/<seu-usuario>/<seu-repo>.git
cd <seu-repo>

# 2) Execute
python preceptron.py

Acurácia: 0.93

Matriz de confusão:
[[TN FP]
 [FP TP]]

Relatório de classificação:
classe -1: precision=..., recall=..., f1=..., support=...
classe  1: precision=..., recall=..., f1=..., support=...

# Semente (para reprodutibilidade)
random.seed(42)

# Hiperparâmetros
lr = 0.01      # taxa de aprendizado
epochs = 2000  # número de épocas
``
