# Due prove per dicembre 2026

[Metodo generale](README.md) · [Commissioni e fonti](../selection-guidelines/commissioni-colloqui-dicembre-2026.md)

## Milano-Bicocca · 16 dicembre

La convocazione prevede circa 15 minuti più domande su Webex e consente di condividere un file. **Presentazione approvata il 15 dicembre 2026**, con 12:40 di contenuto stimato. Vedi la [scaletta](../interview-structure.md). [Istruzioni della selezione](../selection-guidelines/2026-Bicocca-info.md)

### Variante precedente per ripassare le slide di riserva

| Tempo | Passaggio | Cosa deve restare |
| --- | --- | --- |
| 0:00-1:15 | Mostrare gli anelli borromei. Togliendo un anello, gli altri due si separano. I tre linking numbers sono zero, mentre $\bar\mu_{123}=\pm1$ secondo l'orientazione. | Quale informazione perdiamo se guardiamo solo le coppie? [DeTurck et al., p. 1](https://arxiv.org/pdf/0901.1612#page=1) |
| 1:15-3:30 | Passare dall'analogia al problema. Quando si identificano stati per simmetria, quali operazioni sulle osservabili rimangono ben definite? | In un modello con vincolo $p_2=0$, $q_1$ è costante lungo $q_2$, mentre $q_2$ dipende dal rappresentante. |
| 3:30-7:30 | Un solo risultato con Leonid Ryvkin. Per un'algebra di Gerstenhaber e un modulo BV con vincoli e un cociclo ammissibile, le osservabili formano un'algebra $L_\infty$ con vincoli. | Le operazioni superiori passano al quoziente algebrico. L'esempio dei link motiva l'attenzione alle operazioni superiori, senza identificare il triplo di Milnor con una di queste parentesi. [Teorema C, lemma 4.5](https://arxiv.org/pdf/2506.00234#page=4) |
| 7:30-11:30 | Idea della prova. Sostituire un ingresso ammissibile con un altro della stessa classe. Per multilinearità, la differenza contiene un ingresso nullo nel quoziente. La compatibilità con i vincoli la rende nulla. | Il lavoro è dimostrare questa compatibilità per le operazioni costruite per contrazione. Precisare a voce il contributo individuale effettivo, da confermare con l'autore. |
| 11:30-13:30 | Illustrare il test qui sotto. | Quale quantità misurare e come interpretare un esito negativo. |

### Test proposto, ancora da eseguire

Per Klein–Gordon su un cerchio di lunghezza $2L$, restringersi ai campi pari per riflessione. È una riduzione per simmetria al settore invariante. Non c'è un gauge da eliminare. Sul semicerchio $[0,L]$ i campi lisci pari e periodici soddisfano condizioni di Neumann ai due estremi.

- **Prima ridurre.** Discretizzare sul semicerchio imponendo Neumann mediante punti fantasma speculari.
- **Prima discretizzare.** Usare differenze centrate sulla griglia periodica di $2N$ punti e restringere ai vettori pari.
- **Confronto.** Indicare con $R$ la restrizione e con $A_h$ l'operatore spaziale. Calcolare $\|R A_h^{per}u-A_h^{Neu}Ru\|_\infty$ per dati pari. Al primo nodo entrambe le seconde differenze devono dare $2(u_1-u_0)/h^2$. Verificare anche l'altro estremo. Uno scarto superiore all'arrotondamento suggerisce di controllare lo stencil al bordo. Per confrontare le forme simplettiche occorre anche pesare i nodi estremi e tener conto del fattore due dovuto alla riflessione.

## Napoli Federico II · 17 dicembre

Il bando verifica l'inglese. Non fissa la durata dell'esposizione né richiede slide. Preparare risposte autonome, utilizzabili nell'ordine delle domande. [Istruzioni della selezione](../selection-guidelines/2026-Napoli-info.md) · [Dossier, fonti e quattro risposte](napoli-palatini.md)

### Opening in English · about 90 seconds

> Which boundary data describe distinct gravitational states? In first-order gravity the coframe and the connection are independent variables. When we vary the action, the boundary term gives us a two-form on the data. Some changes of the connection are already invisible to this form. Further degeneracies appear when we impose the constraints. I would like to understand exactly which of these directions can be removed and which transformations carry a boundary charge.
>
> My background is in multisymplectic geometry and the reduction of observables. One lesson from that work is to test whether an operation is independent of representatives before assuming that the quotient is smooth. For this project I would start by specifying the space of fields and the allowed variations, then study the linearized constraints and their range.
>
> As a control problem, I would first compute the symplectic flux for a scalar field with a reflecting boundary. I would then linearize Palatini gravity around a flat solution and check which boundary conditions preserve the constraints. The crucial extra step is to separate internal Lorentz transformations from spacetime diffeomorphisms and test their boundary terms. That calculation would tell us which candidate gauge directions actually survive in the kernel.

### Tre risposte indipendenti

1. **Vincoli.** Su quale dominio si risolve $\iota_X\Omega=dH$? Mostrare dove entra la condizione di tangenza e quale stima servirebbe a controllare l'immagine.
2. **Gauge.** Specificare forma, stadio e variazioni ammesse. Calcolare la contrazione e l'eventuale termine di superficie.
3. **Quoziente.** Fissare il settore regolare, controllare stabilizzatori e sezioni locali. Distinguere la riduzione dalla proiezione della parentesi mediante connessione piatta congetturata. [Ciaglia et al., §§ 2.3-2.4](https://arxiv.org/pdf/2311.15714#page=11)
