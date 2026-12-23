"""Gera os gráficos dos cards em cards/img/.

Requisitos: pip install numpy opencv-python-headless matplotlib
"""
from pathlib import Path

import cv2
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

SAIDA = Path(__file__).resolve().parent.parent / "cards" / "img"
rng = np.random.default_rng(7)
GRAFICOS = {}


def grafico(nome, paineis=1):
    def registrar(f):
        GRAFICOS[nome] = (f, paineis)
        return f
    return registrar


def linhas(ax, x, series, xlabel="", ylabel="", titulo=""):
    for rotulo, y in series.items():
        ax.plot(x, y, label=rotulo)
    ax.set(xlabel=xlabel, ylabel=ylabel, title=titulo)
    ax.grid(alpha=.3)
    if len(series) > 1:
        ax.legend()


def imagens(eixos, itens):
    for ax, (titulo, img) in zip(eixos, itens):
        ax.imshow(img, cmap="gray", vmin=0, vmax=255)
        ax.set_title(titulo)
        ax.axis("off")


def matriz(ax, m, titulo, fmt="{:.0f}", cmap="Blues"):
    m = np.asarray(m, float)
    ax.imshow(m, cmap=cmap)
    for (i, j), v in np.ndenumerate(m):
        ax.text(j, i, fmt.format(v), ha="center", va="center",
                color="white" if v > (m.max() + m.min()) / 2 else "black")
    ax.set_title(titulo)
    ax.set_xticks([])
    ax.set_yticks([])


def cena(ruido=0):
    img = np.full((96, 96), 50, np.uint8)
    cv2.rectangle(img, (12, 12), (52, 52), 200, -1)
    cv2.circle(img, (64, 64), 22, 140, -1)
    return np.clip(img + rng.normal(0, ruido, img.shape), 0, 255).astype(np.uint8)


# ---------- IA ----------
@grafico("regressao-classificacao", 2)
def _(e):
    x = rng.uniform(0, 10, 40); y = 2 * x + 1 + rng.normal(0, 2, 40)
    e[0].scatter(x, y); e[0].plot([0, 10], [1, 21], "r"); e[0].set_title("Regressão: prevê um número")
    a = rng.normal(3, 1, (30, 2)); b = rng.normal(6, 1, (30, 2))
    e[1].scatter(*a.T); e[1].scatter(*b.T, marker="x"); e[1].plot([1, 8], [8, 1], "k--")
    e[1].set_title("Classificação: separa classes")


@grafico("retorno-descontado")
def _(e):
    k = np.arange(30)
    linhas(e[0], k, {f"γ = {g}": g ** k for g in (.5, .9, .99)}, "passos no futuro", "peso da recompensa")


@grafico("kmeans", 2)
def _(e):
    X = np.vstack([rng.normal(c, .7, (50, 2)) for c in ((0, 0), (4, 4), (0, 5))])
    C = np.array([[1., 1.], [2., 2.5], [0., 3.]])
    e[0].scatter(*X.T, s=10, c="gray"); e[0].scatter(*C.T, c="red", marker="X", s=100)
    e[0].set_title("Centros iniciais")
    for _i in range(20):
        g = ((X[:, None] - C) ** 2).sum(-1).argmin(1)
        C = np.array([X[g == k].mean(0) if (g == k).any() else C[k] for k in range(3)])
    e[1].scatter(*X.T, s=10, c=g); e[1].scatter(*C.T, c="red", marker="X", s=100)
    e[1].set_title("Depois de convergir")


@grafico("matriz-confusao")
def _(e):
    matriz(e[0], [[40, 20], [10, 930]], "linhas: real · colunas: previsto")
    for (i, j), r in zip(((0, 0), (0, 1), (1, 0), (1, 1)), ("VP", "FN", "FP", "VN")):
        e[0].text(j, i + .25, r, ha="center", color="gray")


@grafico("acuracia-desbalanceada")
def _(e):
    nomes = ["acurácia", "recall", "acurácia\nbalanceada"]
    e[0].bar(nomes, [.99, 0, .5]); e[0].set_ylim(0, 1.05)
    e[0].set_title("Modelo que sempre responde “negativo” (1% de positivos)")


def pontuacoes():
    neg = rng.normal(0, 1, 2000); pos = rng.normal(1.8, 1, 2000)
    t = np.linspace(-4, 6, 200)
    tpr = np.array([(pos >= v).mean() for v in t])
    fpr = np.array([(neg >= v).mean() for v in t])
    prec = np.array([(pos >= v).sum() / max((pos >= v).sum() + (neg >= v).sum(), 1) for v in t])
    return t, tpr, fpr, prec


@grafico("precisao-recall")
def _(e):
    t, tpr, _f, prec = pontuacoes()
    m = tpr > .01
    linhas(e[0], t[m], {"precisão": prec[m], "recall": tpr[m]}, "limiar de decisão", "valor")


@grafico("f1")
def _(e):
    r = np.linspace(.01, 1, 100)
    linhas(e[0], r, {"média aritmética": (.9 + r) / 2, "F1 (harmônica)": 2 * .9 * r / (.9 + r)},
           "recall (com precisão fixa em 0,9)", "resultado")


@grafico("roc")
def _(e):
    _t, tpr, fpr, _p = pontuacoes()
    auc = -np.trapezoid(tpr, fpr)
    linhas(e[0], fpr, {f"modelo (AUC ≈ {auc:.2f})": tpr}, "taxa de falsos positivos", "taxa de verdadeiros positivos")
    e[0].plot([0, 1], [0, 1], "k--", label="acaso (AUC 0,5)"); e[0].legend()


@grafico("mae-rmse")
def _(e):
    x = np.linspace(-4, 4, 200)
    linhas(e[0], x, {"erro absoluto |e|": abs(x), "erro quadrático e²": x ** 2}, "erro", "penalidade")


@grafico("kfold")
def _(e):
    for i in range(5):
        for j in range(5):
            e[0].add_patch(Rectangle((j, 4 - i), .95, .8, color="tab:orange" if i == j else "tab:blue"))
        e[0].text(-.1, 4.4 - i, f"rodada {i + 1}", ha="right", va="center")
    e[0].set(xlim=(-1.2, 5), ylim=(0, 5), title="azul: treino · laranja: validação")
    e[0].axis("off")


@grafico("entropia-cruzada")
def _(e):
    p = np.linspace(.01, 1, 200)
    linhas(e[0], p, {"-ln(p)": -np.log(p)}, "probabilidade dada à classe correta", "perda")


@grafico("overfitting", 3)
def _(e):
    x = np.sort(rng.uniform(0, 1, 14)); y = np.sin(2 * np.pi * x) + rng.normal(0, .25, 14)
    xx = np.linspace(x.min(), x.max(), 300)
    for ax, g, t in zip(e, (1, 3, 11), ("grau 1: underfitting", "grau 3: bom ajuste", "grau 11: overfitting")):
        ax.scatter(x, y); ax.plot(xx, np.polynomial.Polynomial.fit(x, y, g)(xx), "r")
        ax.set(title=t, ylim=(-2, 2))


@grafico("vies-variancia")
def _(e):
    c = np.linspace(1, 10, 100)
    v2 = 4 / c ** 1.5; var = .02 * c ** 2; ruido = np.full_like(c, .3)
    linhas(e[0], c, {"viés²": v2, "variância": var, "ruído": ruido, "erro total": v2 + var + ruido},
           "complexidade do modelo", "erro (ilustrativo)")


@grafico("l1-l2", 2)
def _(e):
    t = np.linspace(0, 2 * np.pi, 200)
    for ax, (nome, x, y) in zip(e, (("L1: losango", [1, 0, -1, 0, 1], [0, 1, 0, -1, 0]),
                                    ("L2: círculo", np.cos(t), np.sin(t)))):
        ax.plot(x, y); ax.axhline(0, c="gray", lw=.5); ax.axvline(0, c="gray", lw=.5)
        w1, w2 = np.meshgrid(np.linspace(-1.5, 2.5, 200), np.linspace(-1.5, 2.5, 200))
        ax.contour(w1, w2, (w1 - 1.8) ** 2 + 3 * (w2 - .7) ** 2, [.25, .7, 1.3], colors="red")
        ax.set(title=nome, xlabel="w1", ylabel="w2", aspect="equal")


def rede(ax, mortos, titulo):
    cam = [3, 5, 5, 2]
    pos = [[(i, j - (n - 1) / 2) for j in range(n)] for i, n in enumerate(cam)]
    for a in range(3):
        for i, p in enumerate(pos[a]):
            for j, q in enumerate(pos[a + 1]):
                if (a, i) not in mortos and (a + 1, j) not in mortos:
                    ax.plot(*zip(p, q), c="gray", lw=.6)
    for a, c in enumerate(pos):
        for i, p in enumerate(c):
            ax.scatter(*p, s=150, c="lightgray" if (a, i) in mortos else "tab:blue", zorder=3)
    ax.set_title(titulo); ax.axis("off")


@grafico("dropout", 2)
def _(e):
    rede(e[0], set(), "Rede completa (inferência)")
    rede(e[1], {(1, 0), (1, 3), (2, 1), (2, 4)}, "Um passo de treino com dropout")


@grafico("early-stopping")
def _(e):
    ep = np.arange(1, 61)
    tr = .1 + np.exp(-ep / 10); va = tr + .00012 * ep ** 2
    linhas(e[0], ep, {"treino": tr, "validação": va}, "época", "perda (ilustrativa)")
    e[0].axvline(ep[va.argmin()], ls="--", c="k")


@grafico("normalizacao", 2)
def _(e):
    for ax, (t, k) in zip(e, (("Escalas diferentes", 15), ("Escalas parecidas", 1.2))):
        g = np.linspace(-3, 3, 200); a, b = np.meshgrid(g, g)
        ax.contour(a, b, a ** 2 + k * b ** 2, 10)
        w = np.array([-2.5, 1.2]); h = [w.copy()]
        for _i in range(25):
            w = w - (.9 / k) * np.array([2 * w[0], 2 * k * w[1]]) / 2; h.append(w.copy())
        ax.plot(*np.array(h).T, "r.-"); ax.set_title(t)


@grafico("neuronio")
def _(e):
    ax = e[0]
    for y, t in ((1, "x1 = 2"), (0, "x2 = 1"), (-1, "viés = 0,5")):
        ax.annotate("", (1.7, 0), (0, y), arrowprops={"arrowstyle": "->"}); ax.text(-.05, y, t, ha="right", va="center")
    ax.text(.8, .65, "w1 = 0,5"); ax.text(.8, .08, "w2 = −1")
    ax.text(2, 0, "Σ\nz = 0,5", ha="center", va="center", bbox={"boxstyle": "circle", "fc": "#cde"})
    ax.annotate("", (3.2, 0), (2.35, 0), arrowprops={"arrowstyle": "->"})
    ax.text(3.55, 0, "σ(z)\n0,62", ha="center", va="center", bbox={"boxstyle": "circle", "fc": "#fdc"})
    ax.set(xlim=(-1, 4.2), ylim=(-1.4, 1.4)); ax.axis("off")


@grafico("ativacoes", 3)
def _(e):
    z = np.linspace(-6, 6, 300)
    for ax, (n, y) in zip(e, (("sigmoide", 1 / (1 + np.exp(-z))), ("tanh", np.tanh(z)), ("ReLU", np.maximum(0, z)))):
        linhas(ax, z, {n: y}, "z", titulo=n)


@grafico("softmax", 2)
def _(e):
    z = np.array([2., 1., .1]); p = np.exp(z) / np.exp(z).sum()
    e[0].bar(["gato", "cão", "ave"], z); e[0].set_title("logits z")
    e[1].bar(["gato", "cão", "ave"], p); e[1].set_title("probabilidades (somam 1)")
    for i, v in enumerate(p):
        e[1].text(i, v, f"{v:.2f}", ha="center", va="bottom")


@grafico("gradiente", 3)
def _(e):
    x = np.linspace(-5, 5, 200)
    for ax, eta in zip(e, (.05, .4, 1.05)):
        w = [4.]
        for _i in range(8):
            w.append(w[-1] - eta * 2 * w[-1])
        w = np.array(w)
        ax.plot(x, x ** 2); ax.plot(w, w ** 2, "r.-"); ax.set(title=f"η = {eta}", xlim=(-7, 7), ylim=(0, 45))


@grafico("backprop")
def _(e):
    ax = e[0]
    for i, t in enumerate(("w = 0,5\nx = 2", "z = w·x\n1,0", "a = σ(z)\n0,731", "L = ½(a−1)²\n0,036")):
        ax.text(i * 2, 0, t, ha="center", va="center", bbox={"boxstyle": "round", "fc": "#cde"})
    for i, g in enumerate(("∂z/∂w = 2", "∂a/∂z = 0,197", "∂L/∂a = −0,269")):
        ax.annotate("", (i * 2 + 1.45, .15), (i * 2 + .55, .15), arrowprops={"arrowstyle": "->"})
        ax.annotate("", (i * 2 + .55, -.15), (i * 2 + 1.45, -.15), arrowprops={"arrowstyle": "->", "color": "red"})
        ax.text(i * 2 + 1, -.45, g, ha="center", color="red", fontsize=9)
    ax.set(xlim=(-.7, 6.8), ylim=(-.8, .8), title="preto: passo direto · vermelho: gradientes")
    ax.axis("off")


@grafico("gradiente-some")
def _(e):
    n = np.arange(1, 21)
    linhas(e[0], n, {"fator 0,25 (máx. da sigmoide)": .25 ** n, "fator 1,0": 1.0 ** n, "fator 1,5": 1.5 ** n},
           "número de camadas", "tamanho relativo do gradiente")
    e[0].set_yscale("log")


@grafico("batchnorm", 2)
def _(e):
    x = rng.normal(8, 4, 3000)
    e[0].hist(x, 40); e[0].set_title("ativações antes")
    e[1].hist((x - x.mean()) / x.std(), 40); e[1].set_title("depois de normalizar")


@grafico("sgd-adam")
def _(e):
    g = np.linspace(-4, 4, 200); a, b = np.meshgrid(g, g / 2)
    e[0].contour(a, b, a ** 2 / 10 + 4 * b ** 2, 15, alpha=.5)
    grad = lambda w: np.array([w[0] / 5, 8 * w[1]])
    w = np.array([-3.5, 1.5]); h = [w]
    for _i in range(60):
        w = w - .2 * grad(w); h.append(w)
    e[0].plot(*np.array(h).T, ".-", label="SGD")
    w = np.array([-3.5, 1.5]); h = [w]; m = v = 0
    for t in range(1, 61):
        gr = grad(w); m = .9 * m + .1 * gr; v = .999 * v + .001 * gr ** 2
        w = w - .2 * (m / (1 - .9 ** t)) / (np.sqrt(v / (1 - .999 ** t)) + 1e-8); h.append(w)
    e[0].plot(*np.array(h).T, ".-", label="Adam"); e[0].legend()


@grafico("atencao")
def _(e):
    t = ["o", "gato", "bebeu", "porque", "ele", "tinha sede"]
    a = rng.uniform(.02, .1, (6, 6)) + np.eye(6) * .4
    a[4, 1] = 1.1
    a /= a.sum(1, keepdims=True)
    e[0].imshow(a, cmap="Blues")
    e[0].set_xticks(range(6), t, rotation=45, ha="right"); e[0].set_yticks(range(6), t)
    e[0].set_title("pesos ilustrativos: “ele” olha para “gato”")


@grafico("cosseno")
def _(e):
    for nome, v in (("rei", (3, 2.6)), ("rainha", (2.5, 3)), ("banana", (3.5, -.8))):
        e[0].annotate("", v, (0, 0), arrowprops={"arrowstyle": "->"}); e[0].text(*v, nome)
    e[0].set(xlim=(-.5, 4.5), ylim=(-1.5, 3.8), aspect="equal", title="embeddings em 2D (ilustrativo)")


# ---------- Visão computacional ----------
@grafico("hsv")
def _(e):
    h = np.tile(np.arange(180, dtype=np.uint8), (30, 1))
    hsv = np.dstack([h, np.full_like(h, 255), np.full_like(h, 255)])
    e[0].imshow(cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB), aspect="auto")
    e[0].set(title="matiz (H) no OpenCV: 0 a 179", xlabel="H"); e[0].set_yticks([])


@grafico("equalizacao", 4)
def _(e):
    img = (cena(8) * .3 + 70).astype(np.uint8); eq = cv2.equalizeHist(img)
    imagens(e[:1], [("original", img)]); e[1].hist(img.ravel(), 64, range=(0, 256)); e[1].set_title("histograma")
    imagens(e[2:3], [("equalizada", eq)]); e[3].hist(eq.ravel(), 64, range=(0, 256)); e[3].set_title("histograma")


@grafico("otsu", 3)
def _(e):
    img = cena(15)
    t, m = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    imagens(e[:1], [("original", img)])
    e[1].hist(img.ravel(), 64, range=(0, 256)); e[1].axvline(t, c="red"); e[1].set_title(f"limiar de Otsu = {t:.0f}")
    imagens(e[2:], [("binária", m)])


@grafico("suavizacao", 4)
def _(e):
    img = cena(); s = rng.random(img.shape); img[s < .05] = 0; img[s > .95] = 255
    imagens(e, [("sal e pimenta", img), ("média 5x5", cv2.blur(img, (5, 5))),
                ("gaussiano 5x5", cv2.GaussianBlur(img, (5, 5), 0)), ("mediana 5x5", cv2.medianBlur(img, 5))])


@grafico("sobel", 4)
def _(e):
    img = cena(4)
    gx = cv2.Sobel(img, cv2.CV_64F, 1, 0); gy = cv2.Sobel(img, cv2.CV_64F, 0, 1)
    n = lambda a: np.clip(np.abs(a) / 3, 0, 255)
    imagens(e, [("original", img), ("|Gx|: bordas verticais", n(gx)),
                ("|Gy|: horizontais", n(gy)), ("magnitude", n(np.hypot(gx, gy)))])


@grafico("canny", 3)
def _(e):
    img = cena(15); suave = cv2.GaussianBlur(img, (5, 5), 1.4)
    imagens(e, [("original", img), ("suavizada", suave), ("Canny (60, 150)", cv2.Canny(suave, 60, 150))])


@grafico("morfologia", 4)
def _(e):
    img = np.zeros((60, 60), np.uint8); cv2.rectangle(img, (12, 12), (46, 46), 255, -1)
    img[rng.random(img.shape) < .02] = 255; img[24:27, 24:27] = 0
    k = np.ones((3, 3), np.uint8)
    imagens(e, [("original", img), ("erosão", cv2.erode(img, k)), ("dilatação", cv2.dilate(img, k)),
                ("abertura", cv2.morphologyEx(img, cv2.MORPH_OPEN, k))])


@grafico("harris", 2)
def _(e):
    img = cena(); r = cv2.cornerHarris(np.float32(img), 2, 3, .04)
    imagens(e[:1], [("original", img)]); imagens(e[1:], [("cantos (R alto)", img)])
    y, x = np.nonzero(r > .1 * r.max()); e[1].scatter(x, y, s=8, c="red")


@grafico("ransac", 2)
def _(e):
    x = rng.uniform(0, 10, 60); y = x + rng.normal(0, .3, 60)
    y[:18] = rng.uniform(0, 3, 18); x[:18] = rng.uniform(5, 10, 18)
    a, b = np.polyfit(x, y, 1)
    melhor = None
    for _i in range(100):
        i, j = rng.choice(60, 2, replace=False)
        m = (y[j] - y[i]) / (x[j] - x[i]); c = y[i] - m * x[i]
        ok = abs(y - (m * x + c)) < .6
        if melhor is None or ok.sum() > melhor.sum():
            melhor = ok
    r = np.polyfit(x[melhor], y[melhor], 1)
    t = np.array([0, 10])
    e[0].scatter(x, y, s=12); e[0].plot(t, a * t + b, "r"); e[0].set_title("mínimos quadrados")
    e[1].scatter(x, y, s=12, c=np.where(melhor, "tab:green", "gray")); e[1].plot(t, np.polyval(r, t), "r")
    e[1].set_title("RANSAC (verde: inliers)")


@grafico("hog", 2)
def _(e):
    img = cena()
    gx = cv2.Sobel(np.float32(img), cv2.CV_32F, 1, 0); gy = cv2.Sobel(np.float32(img), cv2.CV_32F, 0, 1)
    mag, ang = cv2.cartToPolar(gx, gy, angleInDegrees=True)
    imagens(e[:1], [("imagem", img)])
    e[1].hist(ang.ravel() % 180, 9, range=(0, 180), weights=mag.ravel()); e[1].set_title("orientações (9 faixas)")


@grafico("stride-padding", 2)
def _(e):
    for ax, (s, t) in zip(e, ((1, "stride 1: saída 5x5"), (2, "stride 2: saída 3x3"))):
        for i in range(7):
            for j in range(7):
                ax.add_patch(Rectangle((j, i), 1, 1, fc="#ddd" if i in (0, 6) or j in (0, 6) else "#cde", ec="gray"))
        for k, cor in ((0, "red"), (s, "green")):
            ax.add_patch(Rectangle((k, 0), 3, 3, fill=False, ec=cor, lw=2.5))
        ax.set(xlim=(0, 7), ylim=(7, 0), aspect="equal", title=t); ax.axis("off")


@grafico("pooling", 2)
def _(e):
    m = np.array([[1, 3, 2, 0], [5, 2, 1, 4], [0, 1, 7, 2], [2, 6, 3, 1]])
    matriz(e[0], m, "entrada 4x4")
    matriz(e[1], m.reshape(2, 2, 2, 2).max((1, 3)), "max pooling 2x2")


@grafico("campo-receptivo")
def _(e):
    for y, n, t in ((2, 5, "entrada: 5 valores"), (1, 3, "após conv 3"), (0, 1, "após 2ª conv 3")):
        xs = np.arange(n) - (n - 1) / 2
        e[0].scatter(xs, [y] * n, s=180)
        e[0].text(3, y, t, va="center")
        if n > 1:
            for x in np.arange(n - 2) - (n - 3) / 2:
                for d in (-1, 0, 1):
                    e[0].plot([x, x + d], [y - 1, y], c="gray", lw=.6, zorder=0)
    e[0].set(xlim=(-3, 5.5), ylim=(-.5, 2.5)); e[0].axis("off")


@grafico("resnet")
def _(e):
    n = np.arange(1, 31)
    linhas(e[0], n, {"sem atalho: 0,8ⁿ": .8 ** n, "com atalho: parcela da identidade": np.ones_like(n, float)},
           "blocos", "gradiente que chega (ilustrativo)")


@grafico("iou")
def _(e):
    e[0].add_patch(Rectangle((0, 0), 4, 4, fill=False, ec="blue", lw=2))
    e[0].add_patch(Rectangle((1, 1), 4, 4, fill=False, ec="red", lw=2))
    e[0].add_patch(Rectangle((1, 1), 3, 3, color="purple", alpha=.3))
    e[0].text(2.5, 2.5, "interseção = 9\nunião = 23\nIoU ≈ 0,39", ha="center", va="center")
    e[0].set(xlim=(-.5, 5.5), ylim=(-.5, 5.5), aspect="equal")


@grafico("nms", 2)
def _(e):
    for ax, t, caixas in ((e[0], "antes", ((0, 0, .9), (.4, .3, .75), (-.3, .2, .6), (6, 0, .8))),
                          (e[1], "depois", ((0, 0, .9), (6, 0, .8)))):
        for x, y, s in caixas:
            ax.add_patch(Rectangle((x, y), 4, 4, fill=False, ec="red", lw=2))
            ax.text(*{.9: (.1, 4.2), .75: (3.2, 4.7), .6: (-1, 4.7), .8: (6.1, 4.2)}[s], f"{s}")
        ax.set(xlim=(-1, 11), ylim=(-1, 6), aspect="equal", title=t)


@grafico("interpolacao", 4)
def _(e):
    img = np.array([[0, 255, 60], [180, 90, 0], [30, 200, 255]], np.uint8)
    f = lambda m: cv2.resize(img, (90, 90), interpolation=m)
    imagens(e, [("original 3x3", img), ("vizinho mais próximo", f(cv2.INTER_NEAREST)),
                ("bilinear", f(cv2.INTER_LINEAR)), ("bicúbica", f(cv2.INTER_CUBIC))])


@grafico("distorcao", 3)
def _(e):
    for ax, (k, t) in zip(e, ((-.25, "barril (k1 < 0)"), (0, "sem distorção"), (.25, "almofada (k1 > 0)"))):
        s = np.linspace(-1, 1, 50)
        for c in np.linspace(-1, 1, 7):
            for x, y in ((s, np.full_like(s, c)), (np.full_like(s, c), s)):
                f = 1 + k * (x ** 2 + y ** 2)
                ax.plot(x * f, y * f, c="tab:blue", lw=.8)
        ax.set(title=t, aspect="equal"); ax.axis("off")


# ---------- cards dos livros ----------
def curvas(nome, x, series, xl="", yl="", log=False, titulo=""):
    @grafico(nome)
    def _(e):
        linhas(e[0], x, series, xl, yl, titulo)
        if log:
            e[0].set_yscale("log")


_n = np.arange(1, 1001)
curvas("busca-logaritmica", _n, {"linear: n": _n, "binária: log2 n + 1": np.floor(np.log2(_n)) + 1}, "elementos", "passos no pior caso", True)
_m = np.arange(2, 65)
curvas("crescimento", _m, {"lg n": np.log2(_m), "n": _m, "n lg n": _m * np.log2(_m), "n²": _m ** 2.}, "n", "operações", True)
_k = np.arange(1, 130)
curvas("altura-arvore", _k, {"rubro-negra: 2·lg(n+1)": 2 * np.log2(_k + 1), "degenerada: n": _k * 1.}, "nós", "altura máxima", True)
_p = np.arange(1, 65)
curvas("amdahl", _p, {f"f = {f}": 1 / ((1 - f) + f / _p) for f in (.5, .9, .95)}, "núcleos", "ganho de velocidade")
_d = np.linspace(2, 30, 200)
curvas("pinhole", _d, {"f = 1000 px, altura 1,8 m": 1000 * 1.8 / _d}, "distância (m)", "altura na imagem (px)")
curvas("lambert", np.linspace(0, 90, 100), {"ρE·cos θ": 200 * np.cos(np.radians(np.linspace(0, 90, 100)))}, "ângulo de incidência (graus)", "brilho")
curvas("disparidade", np.linspace(5, 100, 200), {"Z = 700·0,12/d": 84 / np.linspace(5, 100, 200)}, "disparidade (px)", "profundidade (m)")
_f = np.linspace(0, 10, 200)
curvas("bm25", _f, {f"k1 = {k}": _f * (k + 1) / (_f + k) for k in (.5, 1.2, 2.0)}, "ocorrências do termo", "fator de frequência")
_s = np.logspace(0, 4, 100)
curvas("escala", _s, {"ilustrativo: 1,69 + 6/N^0,35": 1.69 + 6 / _s ** .35, "piso irredutível 1,69": np.full_like(_s, 1.69)}, "tamanho do modelo (relativo)", "perda")
curvas("potencia", np.arange(1, 11), {"ângulo até o autovetor (graus)": np.degrees(np.arctan(.5 ** np.arange(1, 11)))}, "iteração", "erro", True)
_r = np.arange(1, 9)
curvas("lora", _r, {"LoRA: 2·4096·r": 2 * 4096 * 2 ** (_r - 1.), "camada completa: 4096²": np.full(8, 4096 ** 2.)}, "passo (r = 1, 2, 4, … 128)", "parâmetros treináveis", True)


@grafico("amortizado")
def _(e):
    custo = [1 + (i - 1 if i > 1 and (i - 1) & (i - 2) == 0 else 0) for i in range(1, 70)]
    e[0].bar(range(1, 70), custo); e[0].plot(range(1, 70), np.cumsum(custo) / np.arange(1, 70), "r", label="média")
    e[0].set(xlabel="inserção", ylabel="custo"); e[0].legend()


@grafico("fluxo")
def _(e):
    g = np.linspace(-1, 1, 11); x, y = np.meshgrid(g, g)
    e[0].quiver(x, y, -y, x); e[0].set(aspect="equal", title="vetores (u, v) por posição")


@grafico("homografia", 2)
def _(e):
    img = np.full((120, 120), 40, np.uint8)
    for i in range(6):
        for j in range(6):
            if (i + j) % 2:
                img[20 + 13 * i:33 + 13 * i, 20 + 13 * j:33 + 13 * j] = 220
    a = np.float32([[0, 0], [119, 0], [119, 119], [0, 119]]); b = np.float32([[25, 10], [95, 25], [119, 115], [5, 95]])
    imagens(e, [("original", img), ("após H", cv2.warpPerspective(img, cv2.getPerspectiveTransform(a, b), (120, 120)))])


@grafico("piramide", 4)
def _(e):
    g = [cena().astype(np.float32)]
    for _i in range(3):
        g.append(cv2.pyrDown(g[-1]))
    det = [g[i] - cv2.pyrUp(g[i + 1], dstsize=g[i].shape[::-1]) for i in range(3)]
    imagens(e, [(f"detalhe L{i}", np.clip(d + 128, 0, 255)) for i, d in enumerate(det)] + [("base", g[3])])


@grafico("fourier", 2)
def _(e):
    t = np.linspace(0, 1, 500, endpoint=False)
    s = np.sin(2 * np.pi * 5 * t) + .5 * np.sin(2 * np.pi * 40 * t) + rng.normal(0, .2, 500)
    e[0].plot(t, s, lw=.8); e[0].set_title("sinal")
    e[1].plot(np.arange(80), np.abs(np.fft.rfft(s))[:80] / 250); e[1].set(title="espectro", xlabel="Hz")


@grafico("hdr")
def _(e):
    r = np.logspace(1, 5, 300)
    for t in (1 / 10, 1 / 100, 1 / 1000):
        e[0].semilogx(r, np.minimum(r * t, 255), label=f"1/{round(1 / t)} s")
    e[0].set(xlabel="radiância da cena", ylabel="valor do pixel"); e[0].legend()


@grafico("aliasing")
def _(e):
    t = np.linspace(0, 1, 1000); k = np.arange(11) / 10
    e[0].plot(t, np.sin(2 * np.pi * 7 * t), lw=1, label="7 Hz")
    e[0].plot(t, -np.sin(2 * np.pi * 3 * t), "--", label="3 Hz (falsa)")
    e[0].plot(k, np.sin(2 * np.pi * 7 * k), "ko", label="amostras a 10 Hz"); e[0].legend(loc="upper right")


@grafico("hough", 2)
def _(e):
    pts = [(1, 4), (2, 3), (3, 2), (4, 1)]
    e[0].scatter(*zip(*pts)); e[0].set_title("pontos em uma reta")
    t = np.linspace(0, np.pi, 200)
    for x, y in pts:
        e[1].plot(np.degrees(t), x * np.cos(t) + y * np.sin(t))
    e[1].plot(45, 5 / np.sqrt(2), "ko"); e[1].set(title="votos no espaço (θ, ρ)", xlabel="θ (graus)")


@grafico("patches", 2)
def _(e):
    img = cena()
    imagens(e, [("imagem", img), ("dividida em patches", img)])
    for v in range(0, 97, 16):
        e[1].axhline(v - .5, c="yellow", lw=1); e[1].axvline(v - .5, c="yellow", lw=1)


@grafico("posicional")
def _(e):
    p = np.arange(50)[:, None]; i = np.arange(32)[None]
    m = p / 10000 ** (2 * (i // 2) / 32)
    e[0].imshow(np.where(i % 2, np.cos(m), np.sin(m)), aspect="auto", cmap="RdBu")
    e[0].set(xlabel="dimensão", ylabel="posição")


@grafico("topp")
def _(e):
    p = [.5, .3, .15, .05]
    e[0].bar(range(4), p, color=["tab:blue"] * 3 + ["lightgray"], label="probabilidade")
    e[0].plot(range(4), np.cumsum(p), "ko-", label="acumulada"); e[0].axhline(.9, ls="--", c="r"); e[0].legend()
    e[0].set_xticks(range(4), ["casa", "rua", "praia", "lua"])


@grafico("quantizacao")
def _(e):
    x = np.linspace(-1, 1, 300); s = 2 / 7
    linhas(e[0], x, {"original": x, "3 bits (8 níveis)": np.round((x + 1) / s) * s - 1}, "valor do peso", "valor guardado")


@grafico("perceptron")
def _(e):
    X = np.vstack([rng.normal((1, 1), .5, (30, 2)), rng.normal((3.5, 3), .5, (30, 2))]); y = np.r_[np.zeros(30), np.ones(30)]
    Xb = np.c_[X, np.ones(60)]; w = np.zeros(3)
    for _i in range(500):
        for xi, yi in zip(Xb, y):
            w += (yi - (w @ xi > 0)) * xi
    e[0].scatter(*X.T, c=y); g = np.array([0, 4.5]); e[0].plot(g, -(w[0] * g + w[2]) / w[1], "r"); e[0].set_ylim(X[:, 1].min() - .5, X[:, 1].max() + .5)


@grafico("superposicao")
def _(e):
    for k, a in enumerate((90, 210, 330)):
        v = (np.cos(np.radians(a)), np.sin(np.radians(a)))
        e[0].annotate("", v, (0, 0), arrowprops={"arrowstyle": "->", "lw": 2}); e[0].text(v[0] * 1.15, v[1] * 1.15, f"conceito {k + 1}", ha="center")
    e[0].set(xlim=(-1.5, 1.5), ylim=(-1, 1.4), aspect="equal", xlabel="neurônio 1", ylabel="neurônio 2")


@grafico("clip")
def _(e):
    m = rng.uniform(.05, .3, (4, 4)) + np.eye(4) * .6
    matriz(e[0], m, "similaridade (ilustrativa): linhas imagens, colunas textos", "{:.2f}")


@grafico("difusao", 4)
def _(e):
    x0 = cena().astype(float) / 127.5 - 1; eps = rng.normal(0, 1, x0.shape)
    imagens(e, [(f"ᾱ = {a}", np.clip((np.sqrt(a) * x0 + np.sqrt(1 - a) * eps + 1) * 127.5, 0, 255)) for a in (1, .7, .25, .01)])


@grafico("ulp")
def _(e):
    v = np.logspace(-6, 12, 200)
    e[0].loglog(v, np.spacing(v)); e[0].set(xlabel="valor", ylabel="distância até o próximo double")


@grafico("condicao", 2)
def _(e):
    t = np.linspace(0, 2 * np.pi, 200); c = np.array([np.cos(t), np.sin(t)])
    A = np.array([[2, 1.6], [0, .4]])
    e[0].plot(*c); e[0].set(title="círculo unitário", aspect="equal", xlim=(-3, 3), ylim=(-2, 2))
    e[1].plot(*(A @ c)); e[1].set(title=f"A·x (cond ≈ {np.linalg.cond(A):.1f})", aspect="equal", xlim=(-3, 3), ylim=(-2, 2))


@grafico("svd", 4)
def _(e):
    img = cena().astype(float); U, s, Vt = np.linalg.svd(img)
    imagens(e, [(f"k = {k}", np.clip((U[:, :k] * s[:k]) @ Vt[:k], 0, 255)) for k in (1, 5, 15, 96)])


@grafico("newton")
def _(e):
    x = np.linspace(.3, 2.2, 100); e[0].plot(x, x ** 2 - 2); e[0].axhline(0, c="gray", lw=.8)
    v = .5
    for _i in range(3):
        n = v - (v * v - 2) / (2 * v)
        e[0].plot([v, v, n], [0, v * v - 2, 0], "r.--", lw=.8); v = n
    e[0].set(xlabel="x", ylabel="x² − 2", ylim=(-2.2, 3))


@grafico("cg")
def _(e):
    A = np.array([[1., 0], [0, 12]]); g = np.linspace(-4, 4, 200); a, b = np.meshgrid(g, g / 2.5)
    e[0].contour(a, b, a ** 2 + 12 * b ** 2, 14, alpha=.4)
    x = np.array([3.5, .5]); h = [x]
    for _i in range(25):
        r = -A @ x; x = x + (r @ r) / (r @ A @ r) * r; h.append(x)
    e[0].plot(*np.array(h).T, ".-", label="gradiente descendente")
    x = np.array([3.5, .5]); h = [x]; r = -A @ x; p = r
    for _i in range(2):
        al = (r @ r) / (p @ A @ p); x = x + al * p; rn = r - al * A @ p; p = rn + (rn @ rn) / (r @ r) * p; r = rn; h.append(x)
    e[0].plot(*np.array(h).T, "o-", label="gradiente conjugado"); e[0].legend()


@grafico("lagrange")
def _(e):
    x = np.linspace(.5, 10, 200)
    for c in (10, 25, 40):
        e[0].plot(x, c / x, label=f"xy = {c}")
    e[0].plot(x, 10 - x, "k", label="x + y = 10"); e[0].plot(5, 5, "ro")
    e[0].set(xlim=(0, 10), ylim=(0, 10), aspect="equal"); e[0].legend()


@grafico("pl")
def _(e):
    v = np.array([(0, 0), (4, 0), (4, 3), (2, 6), (0, 6)])
    e[0].fill(*v.T, alpha=.3); e[0].plot(*v.T, "o")
    x = np.linspace(0, 7, 50); e[0].plot(x, (36 - 3 * x) / 5, "r--", label="3x + 5y = 36"); e[0].plot(2, 6, "r*", ms=14)
    e[0].set(xlim=(0, 7), ylim=(0, 8), xlabel="x", ylabel="y"); e[0].legend()


if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, (desenhar, n) in GRAFICOS.items():
        fig, eixos = plt.subplots(1, n, figsize=(6 if n == 1 else min(2.8 * n, 9), 3.4 if n < 3 else 2.8), squeeze=False)
        desenhar(eixos[0])
        fig.tight_layout()
        fig.savefig(SAIDA / f"{nome}.png", dpi=100)
        plt.close(fig)
    print(len(GRAFICOS), "gráficos")
