"""Napoli, esempio puntuale BMR per Palatini (Python 3, sola libreria standard).

Verifica di componenti per il dossier, 16 dicembre 2026. Codex, su richiesta
di Antonio Miti. Le formule e le ipotesi sono in napoli-palatini.md, punto 6.
Firma (-,+,+,+), grafico di Legendre esteso. Confronto tra il riferimento
normalizzato e una tetrade non diagonale con connessione non nulla.
Il calcolo non riguarda i dati già ristretti a un'ipersuperficie.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations

axes = range(4)
planes = list(combinations(axes, 2))
eta = (-1, 1, 1, 1)
# Indici nella cobase del grafico: dx, de, d(omega).
base = list(axes)
tetrad = [4 + 4*i + m for i in axes for m in axes]
connection = [20 + 4*r + m for r in range(6) for m in axes]
all_columns = base + tetrad + connection


def sign(indices):
    inversions = sum(a > b for a, b in combinations(indices, 2))
    return (-1)**inversions


def five_form():
    # Nel punto scelto Omega_N = -dB_IJ wedge d(omega^IJ).
    # B_IJ = epsilon_IJKL e^K wedge e^L / 2, e^K = e^K_m dx^m.
    # Si somma sulle sei coppie indipendenti I<J (fattore globale omesso).
    terms = defaultdict(int)
    for r, (i, j) in enumerate(planes):
        for k, l in permutations(sorted(set(axes) - {i, j})):
            for m in axes:
                for n in axes:
                    indices = (4 + 4*k + m, m, l, 20 + 4*r + n, n)
                    if len(set(indices)) == 5:
                        terms[tuple(sorted(indices))] -= sign((i,j,k,l))*sign(indices)
    return {key: value for key, value in terms.items() if value}


def contract(form, vector):
    result = defaultdict(int)
    for key, value in form.items():
        for pos, index in enumerate(key):
            if index in vector:
                result[key[:pos]+key[pos+1:]] += (-1)**pos*vector[index]*value
    return {key: value for key, value in result.items() if value}


def contraction_rows(forms):
    # Ogni riga fissa un generatore e una componente di 3-forma.
    rows = []
    for form in forms:
        block = defaultdict(dict)
        for key, value in form.items():
            for pos, column in enumerate(key):
                block[key[:pos]+key[pos+1:]][column] = (-1)**pos*value
        rows.extend(block.values())
    return rows


def rank(rows, columns):
    pivots = {}
    for row in rows:
        work = {j: Fraction(row[j]) for j in columns if row.get(j)}
        while work:
            j = min(work)
            factor = work[j]
            if j not in pivots:
                pivots[j] = {k: v/factor for k, v in work.items()}
                break
            for k, v in pivots[j].items():
                work[k] = work.get(k, 0) - factor*v
                if not work[k]:
                    del work[k]
    return len(pivots)


def bracket(x, y):
    """Commutatore con entrambi gli indici alti nella base I<J."""
    def matrix(v):
        a = [[0]*4 for _ in axes]
        for (i, j), c in zip(planes, v):
            a[i][j], a[j][i] = c, -c
        return a
    a, b = matrix(x), matrix(y)
    return [sum(eta[k]*(a[i][k]*b[k][j] - b[i][k]*a[k][j]) for k in axes)
            for i, j in planes]


def current_derivative(e, w, lam, grad):
    """d_N(B_IJ wedge D lambda^IJ) nella carta, per lambda affine vicino a x."""
    def add(indices, coeff):
        if coeff and len(set(indices)) == 4:
            terms[tuple(sorted(indices))] += sign(indices)*coeff

    terms = defaultdict(int)
    # e[k][m] = e^k_m, w[n][r] = omega^{IJ}_n per la coppia r.
    for n in axes:
        D = [b+c for b, c in zip(grad[n], bracket(w[n], lam))]
        # Derivate rispetto a x e alle componenti di connessione.
        delta_D = {m: bracket(w[n], grad[m]) for m in axes}
        for t in range(6):
            unit = [int(s == t) for s in range(6)]
            delta_D[20+4*t+n] = bracket(unit, lam)
        for r, (i, j) in enumerate(planes):
            k, l = sorted(set(axes) - {i, j})
            orientation = sign((i, j, k, l))
            for m, p in permutations(axes, 2):
                if n in (m, p):
                    continue
                add((4+4*k+m, m, p, n), orientation*e[l][p]*D[r])
                add((4+4*l+p, m, p, n), orientation*e[k][m]*D[r])
                for index, value in delta_D.items():
                    add((index, m, p, n), orientation*e[k][m]*e[l][p]*value[r])
    return {key: value for key, value in terms.items() if value}


def check_arbitrary_frame(e, w, expected_forms=None):
    """Varia separatamente i 24 coefficienti di d lambda e i 6 di lambda."""
    forms = []
    for r in range(6):
        unit = [int(s == r) for s in range(6)]
        for m in axes:
            grad = [unit if m == n else [0]*6 for n in axes]
            forms.append(current_derivative(e, w, [0]*6, grad))
    for r in range(6):
        unit = [int(s == r) for s in range(6)]
        forms.append(current_derivative(e, w, unit, [[0]*6 for n in axes]))
    if expected_forms is not None:
        assert forms == expected_forms, "Discordanza con il calcolo tramite la 5-forma"
    first = contraction_rows(forms[:24])
    last = contraction_rows(forms[24:])
    result = (rank(first, all_columns), rank(last, connection),
              rank(first + last, all_columns))
    print("Test tramite dK: derivate, valori sul blocco connessione, totale", result)
    assert result == (20, 24, 44), result


if __name__ == "__main__":
    omega = five_form()
    # rho_lambda e = -lambda e, rho_lambda omega = d lambda nel punto.
    derivatives = [{j: 1} for j in connection]
    values = [{4+4*i+j: -eta[j], 4+4*j+i: eta[i]} for i, j in planes]
    # Controllo preliminare con lambda^{12} = x^1 e u = e.
    dilation = {4+4*i+i: 1 for i in axes}
    d_lambda = {20+4*planes.index((1,2))+1: 1}
    pairing = contract(contract(omega, d_lambda), dilation)
    assert pairing == {(0, 1, 3): -2}, pairing
    forms = [contract(omega, g) for g in derivatives + values]
    d_rows = contraction_rows(forms[:24])
    v_rows = contraction_rows(forms[24:])
    print("Ranghi esatti per blocco (x, e, omega) e rango totale")
    for title, rows, expected in (
        ("derivate", d_rows, [4, 16, 0, 20]),
        ("valori", v_rows, [4, 0, 24, 28]),
        ("primo jet", d_rows + v_rows, [4, 16, 24, 44]),
    ):
        result = [rank(rows, group) for group in
                  (base, tetrad, connection, all_columns)]
        print(title, result)
        assert result == expected, (title, result)

    identity = [[int(i == j) for j in axes] for i in axes]
    check_arbitrary_frame(identity, [[0]*6 for _ in axes], forms)
    # Tetrade di determinante 6 e componenti di connessione non commutanti.
    check_arbitrary_frame([[1, 1, 0, 0], [0, 2, 1, 0], [0, 0, 3, 1], [0, 0, 0, 1]],
                          [[1, 0, -1, 2, 0, 1], [2, 1, 0, 0, -1, 2],
                           [0, 3, 1, 1, 0, -2], [1, 0, 0, -2, 1, 1]])
