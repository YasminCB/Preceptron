import math
import random

# ===========================
# DADOS (copiados do seu input)
# ===========================
X = [
    [2, -1, 3, 8, 1, 8],
    [2, 8, 3, 9, 0, 7],
    [1, 4, 7, -2, 7, 0],
    [8, -1, 3, 6, 5, 8],
    [4, 6, 5, 0, 0, 1],
    [4, 7, -2, -2, 9, 1],
    [8, 9, 3, 8, 2, -1],
    [-2, 2, 8, 2, 1, 2],
    [5, 8, 5, 3, 9, 8],
    [5, -1, -2, 4, -1, -2],
    [1, 9, -2, 6, 4, 7],
    [-2, 3, 4, 3, -1, 8],
    [9, 9, 9, 9, 2, 1],
    [6, 0, 1, 2, 9, 9],
    [1, 4, 7, 9, -2, 2],
    [5, 0, 5, -2, -1, 5],
    [-2, 1, 6, -1, 6, 0],
    [4, -1, 8, 9, 6, 3],
    [5, 6, 1, 3, 1, 8],
    [7, 4, -1, -2, 4, -1],
    [2, 5, -2, 0, 4, 3],
    [8, 3, 0, 7, 9, 1],
    [0, 6, 1, 7, 1, 4],
    [5, 6, 6, 8, 4, 5],
    [4, -2, 2, 6, 1, 8],
    [3, 5, -1, 4, 2, 7],
    [9, -1, -1, 5, 4, 8],
    [0, 1, 9, 3, 7, 3],
    [-2, 0, 4, 7, 2, 6],
    [7, -1, 1, 8, 7, -1],
    [1, 8, 9, 0, 2, 5],
    [1, 6, 9, 1, -1, 3],
    [4, -1, 9, 4, 6, 1],
    [7, 5, 4, 4, 8, 6],
    [6, 4, 4, 5, 9, 5],
    [-2, 2, -2, 5, 6, -2],
    [7, 2, 4, 6, 1, 8],
    [1, 0, 9, 9, -2, 2],
    [1, 7, -1, 3, -1, -1],
    [3, 3, -1, -1, 4, 4],
    [6, 5, 0, 4, -1, 6],
    [-1, -1, 3, 3, -2, 3],
    [7, 9, -1, 7, 5, 8],
    [4, 7, 5, -1, 9, 2],
    [9, -2, 2, 0, 6, -1],
    [5, 7, -1, 6, 4, 2],
    [6, 3, -1, 9, 0, 7],
    [6, 3, 7, 7, 4, 2],
    [4, 3, 8, 0, 9, 9],
    [5, 5, -2, 0, 0, 7],
    [-1, -2, 7, 5, 8, 1],
    [1, 6, 4, 9, 9, 9],
    [8, 7, 1, -1, 0, 9],
    [6, 0, -2, 2, 8, 4],
    [3, 6, 2, 0, 0, 1],
    [8, 8, 5, 9, 4, 5],
    [0, 8, 2, 3, 4, 1],
    [-1, 3, 6, 0, 7, 6],
    [2, -1, 5, 8, -2, 5],
    [9, 2, 3, 2, 6, 6],
    [-1, 7, 2, 0, 6, 0],
    [3, 6, 7, 9, 3, 6],
    [7, 9, 2, 7, 9, 9],
    [2, 9, 0, 4, 1, 4],
    [6, 7, -1, 9, 2, 5],
    [0, 5, 8, 9, -1, -2],
    [-1, 8, 0, 0, 9, -1],
    [7, -2, 9, 9, 0, 1],
    [-2, -2, -1, 2, 0, 3],
    [-1, -2, -2, 2, 0, 8],
    [-2, 0, 0, 1, 0, -2],
    [7, 4, 0, 7, 3, 8],
    [8, 5, 5, 6, 8, 2],
    [5, 7, 5, 1, -1, 2],
    [7, 5, -2, 4, 8, -1],
    [5, 8, 3, 6, 9, 4],
    [8, 7, 5, 0, 8, 1],
    [-1, 5, 4, 1, 7, 5],
    [-1, -1, 7, 3, 9, -2],
    [1, 1, 1, 7, -1, 4],
    [8, -1, -2, -2, -1, 9],
    [7, -1, 9, 0, 9, 1],
    [2, 0, 4, 7, 3, 9],
    [1, 4, 0, -1, 6, -2],
    [5, 9, 9, 0, -2, 9],
    [3, 5, 6, -1, 2, 1],
    [3, 8, 2, 4, 5, 3],
    [-1, -1, 2, 8, 8, 8],
    [-2, 8, 4, -2, -2, -2],
    [-1, 9, -2, -1, 3, -1],
    [1, 1, 9, 3, 6, 5],
    [3, 7, 3, -1, 0, -2],
    [7, 7, 2, 2, -2, 8],
    [5, 2, -2, -2, 4, -1],
    [4, 3, 3, -1, 8, 1],
    [5, 4, 1, 6, 2, -2],
    [5, 5, 7, 2, -1, 8],
    [0, -1, -2, -1, 8, 5],
    [-2, 3, 1, -2, 3, 2],
    [5, 6, -1, 9, 0, 1],
]

y = [
    -1, -1, 1, -1, 1, -1, -1, 1, 1, -1,
    -1, -1, 1, 1, 1, -1, -1, 1, -1, -1,
    -1, 1, -1, 1, -1, -1, -1, 1, -1, 1,
    -1, -1, 1, 1, 1, -1, 1, 1, -1, -1,
    -1, -1, 1, -1, -1, 1, 1, 1, 1, -1,
    1, 1, -1, -1, -1, 1, -1, -1, -1, 1,
    -1, 1, 1, -1, 1, 1, -1, 1, -1, -1,
    -1, 1, 1, -1, 1, 1, 1, -1, 1, -1,
    -1, 1, 1, -1, -1, -1, -1, 1, -1, -1,
    1, -1, -1, -1, -1, -1, -1, -1, -1, 1,
]

# ===========================
# Funções utilitárias
# ===========================
def transpose(matrix):
    return list(map(list, zip(*matrix)))

def mean_std_columns(mat):
    # mat: lista de linhas
    cols = transpose(mat)
    means = []
    stds = []
    n = len(mat)
    for c in cols:
        m = sum(c) / n
        means.append(m)
        # desvio padrão (populacional)
        var = sum((xi - m) ** 2 for xi in c) / n
        s = math.sqrt(var) if var > 0 else 0.0
        stds.append(s)
    return means, stds

def scale_X(mat, means, stds):
    scaled = []
    for row in mat:
        r = []
        for xi, m, s in zip(row, means, stds):
            if s == 0:
                r.append(0.0)
            else:
                r.append((xi - m) / s)
        scaled.append(r)
    return scaled

def dot(vec_a, vec_b):
    return sum(a*b for a,b in zip(vec_a, vec_b))

def tanh(x):
    return math.tanh(x)

def tanh_deriv(x):
    t = math.tanh(x)
    return 1 - t*t

def sign(x):
    return 1 if x >= 0 else -1

# ===========================
# StandardScaler manual
# ===========================
means, stds = mean_std_columns(X)
X_scaled = scale_X(X, means, stds)

# transforma y para lista de ints (já está assim), verifica tamanho
n_samples = len(X_scaled)
n_features = len(X_scaled[0])
assert n_samples == len(y), "X e y têm tamanhos diferentes"

# ===========================
# Inicialização dos pesos
# ===========================
random.seed(42)
weights = [random.gauss(0, 1) for _ in range(n_features)]
bias = random.gauss(0, 1)

# ===========================
# Hiperparâmetros
# ===========================
lr = 0.01
epochs = 2000

# ===========================
# Treinamento (batch gradient-like, usando soma sobre amostras)
# ===========================
for epoch in range(epochs):
    # calcular somas e saídas para todas as amostras
    somas = []
    saidas = []
    for i in range(n_samples):
        s = dot(weights, X_scaled[i]) + bias
        somas.append(s)
        saidas.append(tanh(s))
    # erro e atualização (computamos o gradiente sobre o batch)
    # delta_w_j = lr * sum_i( x_ij * (y_i - yhat_i) * tanh_deriv(soma_i) )
    delta_ws = [0.0] * n_features
    delta_b = 0.0
    for i in range(n_samples):
        err = y[i] - saidas[i]  # y é -1 ou 1
        deriv = tanh_deriv(somas[i])
        for j in range(n_features):
            delta_ws[j] += X_scaled[i][j] * err * deriv
        delta_b += err * deriv
    # aplicar atualização
    for j in range(n_features):
        weights[j] += lr * delta_ws[j]
    bias += lr * delta_b

# ===========================
# Avaliação
# ===========================
preds = []
for i in range(n_samples):
    s = dot(weights, X_scaled[i]) + bias
    out = tanh(s)
    preds.append(sign(out))

# acurácia
correct = sum(1 for i in range(n_samples) if preds[i] == y[i])
accuracy = correct / n_samples

# matriz de confusão simples para classes -1 e 1
# ordem: [-1, 1]
tp_neg = sum(1 for i in range(n_samples) if y[i] == -1 and preds[i] == -1)  # verdadeiro -1
fp_neg = sum(1 for i in range(n_samples) if y[i] == 1 and preds[i] == -1)   # previu -1 mas era 1
fn_neg = sum(1 for i in range(n_samples) if y[i] == -1 and preds[i] == 1)   # previu 1 mas era -1

tp_pos = sum(1 for i in range(n_samples) if y[i] == 1 and preds[i] == 1)    # verdadeiro 1
fp_pos = sum(1 for i in range(n_samples) if y[i] == -1 and preds[i] == 1)   # previu 1 mas era -1
fn_pos = sum(1 for i in range(n_samples) if y[i] == 1 and preds[i] == -1)   # previu -1 mas era 1

conf_matrix = [[tp_neg, fp_neg], [fp_pos, tp_pos]]

# precision, recall, f1 para cada classe
def precision(tp, fp):
    return tp / (tp + fp) if (tp + fp) > 0 else 0.0

def recall(tp, fn):
    return tp / (tp + fn) if (tp + fn) > 0 else 0.0

prec_neg = precision(tp_neg, fp_neg)
rec_neg = recall(tp_neg, fn_neg)
f1_neg = 2 * prec_neg * rec_neg / (prec_neg + rec_neg) if (prec_neg + rec_neg) > 0 else 0.0

prec_pos = precision(tp_pos, fp_pos)
rec_pos = recall(tp_pos, fn_pos)
f1_pos = 2 * prec_pos * rec_pos / (prec_pos + rec_pos) if (prec_pos + rec_pos) > 0 else 0.0

# print resultados
print("Acurácia:", accuracy)
print("\nMatriz de confusão:")
print(f"[[{tp_neg} {fp_neg}]")
print(f" [{fp_pos} {tp_pos}]]")
print("\nRelatório de classificação:")
print(f"classe -1: precision={prec_neg:.2f}, recall={rec_neg:.2f}, f1={f1_neg:.2f}, support={sum(1 for v in y if v==-1)}")
print(f"classe  1: precision={prec_pos:.2f}, recall={rec_pos:.2f}, f1={f1_pos:.2f}, support={sum(1 for v in y if v==1)}")





