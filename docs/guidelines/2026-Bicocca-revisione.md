# Milano-Bicocca · Revisione per il colloquio del 16 dicembre 2026

**Bozza del 15 dicembre · Antonio Michele Miti · 15 minuti per l’esposizione**

[Scaletta, fonti e stato delle approvazioni](../selection-guidelines/2026-Bicocca-info.md) · [Sorgente Beamer](../../Archive-Interview/Post-AI/2026-Bicocca-interview.tex)

## Come usare questa scheda

Ogni codice identifica una singola decisione. Nella scheda interessata metti una `x` in una sola casella e scrivi, se serve, nella riga **Follow-up**. Puoi anche rispondere in chat, per esempio «C01 approvo» o «N09 rivedi, conserva la frase sui jet finiti». Una scheda vuota resta sospesa. Se scegli **Rivedi**, la nuova versione torna in lettura prima di entrare nel sorgente. Le decisioni sul testo proiettato e sulle note sono separate.

Per riprendere il lavoro in chat puoi usare questo messaggio.

> Leggi `docs/guidelines/2026-Bicocca-revisione.md`. Applica soltanto le voci approvate, rispettando i miei follow-up. Se una nota contraddice una spunta, lascia sospesa quella voce. Confronta la versione corrente con la scheda prima di ogni modifica. Mostrami una proposta per volta per le voci da rivedere. Ricompila le versioni interessate e verifica le pagine modificate. Non fare commit o push.

**Stato di partenza.** Contenuti fino alla 5, testo proiettato della 6, slide 7–8 e sezione 4 (9–11) approvati. Nessuna di queste slide è stata modificata. Le note 6–11 restano in revisione. Nella 12 è già visibile il richiamo al lavoro con M. Spera richiesto da Antonio. La formulazione del blocco con Spera è in revisione. Il blocco su Cristadoro nel file Beamer resta invariato. Tutte le schede qui sotto sono proposte. I riferimenti di pagina indicano il PDF di revisione, salvo diversa indicazione.

## Giudizio d’insieme

La domanda della copertina funziona perché la slide 6 le dà una risposta precisa. Il punto delicato è tenere il pubblico con sé nei passaggi successivi. La 7 cambia problema, la 8 propone un’applicazione e la 9 apre un nuovo programma. Conviene dire a voce che cosa si conserva in ciascun passaggio. Per chiudere, partirei da un risultato già mostrato e da un caso concreto del gruppo ospite.

**Ordine consigliato per la chat** — [C01](#c01), [N12](#n12), [N09](#n09), [S06](#s06), [N05](#n05), [F12](#f12). Il resto può aspettare una prova a voce. L’intervento con il miglior rapporto tra tempo e chiarezza è accorciare la 9. Il rischio scientifico principale è che il pubblico confonda l’immersione della 6 con un isomorfismo generale, o gli integrali in involuzione della 12 con la completa integrabilità.

### Tempi e navigazione

| Slide | Pagina | Note PDF | Parole circa | Tempo assegnato | Parole/min richieste |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 3 | 4 | 88 | 1:00 | 88 |
| 3 | 5 | 7 | 67 | 0:35 | 115 |
| 4 | 6 | 9 | 55 | 0:30 | 110 |
| 5 | 7 | 11 | 97 | 0:40 | 146 |
| 6 | 9 | 14 | 180 | 2:00 | 90 |
| 7 | 10 | 16 | 169 | 1:45 | 97 |
| 8 | 11 | 18 | 143 | 1:30 | 95 |
| 9 | 13 | 21 | 150 | 0:55 | 164 |
| 10 | 14 | 23 | 98 | 0:45 | 131 |
| 11 | 15 | 25 | 96 | 0:45 | 128 |
| 12 | 17 | 28 | 137 | 2:15 | 61 |

Le note contengono circa 1.280 parole. Conteggio dal sorgente, con ogni formula in linea contata come una parola. Il parlato matematico richiede tempo per leggere gli indici e indicare le frecce. A 110 parole/min il testo da solo occupa circa 11:38. La scaletta assegna 12:40 alle sezioni e 2:20 ad apertura, passaggi e chiusura. Sono stime, la prova cronometrata resta da fare. Il margine della 12 va in parte alla conclusione.

I divisori occupano le pp. 2, 4, 8, 12 e 16. La parte da esporre finisce a p. 17. Il PDF delle note ha una numerazione diversa. Per le domande usare l’indice in fondo a questa scheda.

## Prima decisione · quale interazione proporre a Cristadoro?

Il testo attuale passa dalla dispersione ai tempi di uscita senza dire quale informazione viene perduta. Il caso più vicino alla domanda della copertina è un sistema periodico. Due posizioni che differiscono per una cella vengono identificate. Una traiettoria può allora chiudersi nel quoziente pur avendo cambiato cella.

| Punto di contatto | Dato già presente nella letteratura | Possibile contributo da discutere | Valutazione |
| --- | --- | --- | --- |
| Trasporto periodico | [R. Artuso e G. Cristadoro, eq. (2)–(7) e fig. 1](https://arxiv.org/pdf/nlin/0302013#page=1) distinguono posizione nella cella e indice della cella. A un’orbita periodica associano lo spostamento intero. | Distinguere le osservabili definite sul quoziente dai dati che richiedono anche i salti lungo la traiettoria. Confrontare lo spostamento netto e il primo attraversamento. | **Prima scelta.** La riduzione è visibile già nel modello. |
| Mappa che preserva l’area | [R. Artuso, L. Cavallasca e G. Cristadoro, §V, eq. (29)](https://adams.dm.unipi.it/~fismat/papers/Cristadoro/paper.pdf#page=6) aggiungono un indice intero alla dinamica sul toro. | Usare il modello come esempio per confrontare osservabili della dinamica di base e osservabili del moto tra celle. | Buona riserva se chiedono un esempio esplicito. Non serve proiettare la mappa. |
| Primo passaggio di passeggiate aleatorie | [M. Radice e G. Cristadoro](https://www.boa.unimib.it/handle/10281/605501) studiano tempo e posizione del primo superamento di una soglia. | Precisare quali dati servono per distinguere i due osservabili prima di tentare un confronto con il caso deterministico. | Collegamento più indiretto. Le ipotesi probabilistiche cambiano. Eviterei di presentarlo come applicazione del formalismo multisimplettico. |

**Esempio per le domande.** Seguendo la posizione modulo una cella, un’orbita può tornare al punto di partenza nella cella di riferimento. Se la traiettoria sollevata termina due celle più avanti, il suo spostamento intero è $+2$. Per sapere *quando* ha superato una soglia lungo il percorso occorre distinguere il totale a fine ciclo dalla sequenza dei salti. È un esempio illustrativo. La rappresentazione mediante salti è già nel lavoro citato. La possibile interazione consiste nel confrontare, per una stessa riduzione, i dati necessari a osservabili diverse. Non si presume una struttura hamiltoniana per la mappa ridotta, né una nuova applicazione già dimostrata delle triple di vincoli.

<a id="c01"></a>

### C01 · Un’orbita chiusa nella cella può trasportare una particella

**Slide 12 · p. 17 · secondo blocco · priorità alta**

Sostituire solo il cappello e i due punti sotto *Dynamical systems and transport*. Conservare il nome di G. Cristadoro e la linea orizzontale. La prima domanda riprende la copertina. La seconda introduce il primo passaggio come possibile confronto.

```latex
\drafttext In his work with R.~Artuso, a trajectory can be periodic
when viewed in a single cell yet drift across the lattice.
\par\smallskip
\begin{itemize}\setlength{\itemsep}{.45em}
  \item \proposaltext Which transport observables survive reduction
    to one cell?
  \item \proposaltext What must we retain about the jumps between
    cells to tell when a particle first crosses a boundary?
\end{itemize}
```

[Anteprima locale della sola proposta C01](../../build/Bicocca-C01-review.png). La scheda resta leggibile anche senza i file di compilazione locali.

- [x] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up C01** — …

<a id="n12"></a>

### N12 · Accompagnare C01 con un esempio orale

**Note 12 · p. 28 del PDF con note · solo se si sceglie C01**

Sostituire il paragrafo *Transport*. L’esempio chiarisce che lo spostamento tra celle è già considerato in letteratura. La domanda proposta riguarda l’informazione necessaria per un evento lungo la traiettoria.

```latex
\textbf{Transport.} In the work of R.~Artuso and G.~Cristadoro,
a trajectory can return to the same position in a reference cell
while moving to a different cell. The net displacement tells us
where it ends up relative to its starting point. I would ask what information we
need to retain about the order of the jumps to tell when the
particle first crossed a threshold.
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N12** — …

<a id="f12"></a>

### F12 · Tenere distinti il risultato con Spera e il problema di Poisson

**Slide 12 · p. 17 · primo blocco**

Il collegamento con Spera è già inserito. La seconda domanda passa direttamente da “this example” a “both Poisson brackets”. Si potrebbe intendere che nel lavoro con Spera compaiano proprio le due parentesi studiate a Bicocca. Cambiare solo il secondo punto.

```latex
\item \proposaltext For a compatible pair of Poisson brackets, can we
  use the same constraint triple to reduce both?
```

Nel [teorema 4.2 di Miti e Spera](https://iris.uniroma1.it/retrieve/03fd01a5-96fb-4d15-a4ea-38ed342ecc90/Miti_A-hydrodynamical-homotopy_2022.pdf#page=17) le 1-forme della costruzione sono conservate e in involuzione. Il [§5](https://iris.uniroma1.it/retrieve/03fd01a5-96fb-4d15-a4ea-38ed342ecc90/Miti_A-hydrodynamical-homotopy_2022.pdf#page=18) lascia spazio alla domanda sull’integrabilità. Il confronto con le [parentesi compatibili di Falqui e Lorenzoni](https://arxiv.org/abs/1106.1546) è una proposta distinta.

- [x] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up F12** — …

<a id="z12"></a>

### Z12 · Concludere rispondendo alla domanda iniziale

**Note 12 · dopo il secondo tema · 12–15 secondi**

La presentazione attuale termina con una domanda locale. Chiudere tornando al risultato più forte e al programma di candidatura. Lasciare proiettata la slide 12.

> In my work on reduction, the key step is to identify which observables we can keep and which differences we can ignore. At Bicocca, I would like to bring that question to concrete models of fields and fluids. Thank you.

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up Z12** — …

## Esposizione · revisioni per singola slide

<a id="n02"></a>

### N02 · Collegare la traiettoria alla proposta depositata

**Slide 2 · p. 3 · solo ultima frase delle note**

La copertina e il profilo sono chiari. Le date dei sei passaggi corrispondono al CV. La frase finale restringe il programma ai fluidi, mentre il progetto inviato parte dal confronto fra correnti locali e cariche. La riserva Q8 ne contiene già un esempio. Sostituire l’ultima frase.

> At Bicocca I would like to study how local currents give rise to measurable charges, and which of these charges survive symmetry reduction.

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N02** — …

<a id="n03"></a>

### N03 · Passare dal pendolo ai campi senza anticipare i jet

**Slide 3 · p. 5 · solo parte finale delle note**

Il pendolo dà un significato immediato ai tre blocchi. Il jet, nominato nella frase successiva, ricompare soltanto nella 9. Dopo “generates the motion” userei questa transizione.

> For a field, we may want to describe its dynamics without choosing a preferred time direction. What takes the place of the symplectic form, and what plays the role of a Hamiltonian function?

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N03** — …

<a id="s04"></a>

### S04 · Esplicitare su quale complesso vive la struttura superiore

**Slide 4 · p. 6 · testo approvato · precisione matematica**

Nella formulazione attuale il pubblico può leggere la sola componente delle forme hamiltoniane come tutto il complesso. Le note dicono già “on the complex of observables”. Sostituire il corpo del teorema conservando il segno e la dimensione del blocco. [Rogers, teorema 5.2](https://arxiv.org/pdf/1005.2230#page=13).

```latex
\centering
The bracket $\{\sigma_1,\sigma_2\}=-\iota_{\vHam_1}\iota_{\vHam_2}\omega$\\
extends to an $L_\infty$-structure on the complex of observables.
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up S04** — …

<a id="e04"></a>

### E04 · Precisare l’esempio multicotangente

**Slide 4 · p. 6 · ultimo esempio · testo approvato**

Esplicitare l’intervallo di gradi utile. Se $n>\dim Q$ le fibre esterne sono nulle e l’esempio non esprime più la costruzione voluta. Conservare il collegamento bibliografico già presente.

```latex
\item[$\bullet$] For $1\le n\le\dim Q$, the multicotangent bundle
  $\Lambda^n T^*Q$ carries a canonical $n$-plectic form
  \emph{(see the \href{https://arxiv.org/abs/physics/9801019}{GIMMSY}
  construction for classical field theories)}.
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up E04** — …

<a id="n05"></a>

### N05 · Leggere il triangolo e annunciare i due risultati

**Slide 5 · p. 7 · note · priorità alta**

La versione corrente richiede circa 146 parole/min prima di indicare il diagramma. In 40 secondi punterei sulla freccia tratteggiata, poi sulla sequenza 6–7. Sostituzione integrale proposta.

```latex
Start with the infinitesimal action $v$. The dashed arrow lifts it
to observables. Its first component assigns to $\xi$ a Hamiltonian
form whose vector field is $v_\xi$. The higher components encode
compatibility with the brackets. I will focus on two questions.
Can we reduce observables when the quotient is singular?
And how far can we take the familiar construction of
prequantization?
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N05** — …

<a id="s05"></a>

### S05 · Distinguere l’azione dal vincolo singolare

**Slide 5 · p. 7 · primo Outlook · testo approvato**

La definizione chiama il sollevamento “homotopy comomentum map”, mentre il primo Outlook dice “singular homotopy momentum maps”. Per far capire subito che cosa può essere singolare, formulare la domanda sul vincolo. [Callies et al., def./prop. 5.1](https://arxiv.org/pdf/1304.2051#page=12) e [Blacker, Miti e Ryvkin, §3.4](https://arxiv.org/pdf/2206.03137#page=18).

```latex
\centering Can we reduce observables when the constraint defined\\
by a homotopy comomentum map is singular?
```

- [x] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up S05** — …

<a id="s06"></a>

### S06 · Rendere visibili le ipotesi del caso regolare

**Slide 6 · p. 9 · testo approvato · priorità alta**

Le note dicono già che il gruppo è connesso e che $N$ è una sottovarietà chiusa invariante. Il riquadro a schermo enuncia il risultato con meno ipotesi. Nel [§3.5 di Blacker, Miti e Ryvkin](https://arxiv.org/pdf/2206.03137#page=19) la connessione del gruppo serve nel passaggio dai dati infinitesimali alla proiettabilità. Sostituire la frase che precede la freccia, conservando il diagramma, e verificare lo spazio in compilazione.

```latex
\textbf{Theorem (regular case).} Let a connected Lie group $G$
act on $M$, freely and properly on a closed invariant submanifold
$j\colon N\hookrightarrow M$. For the projection
$\pi\colon N\to N/G$, assume $j^*\omega=\pi^*\omega_N$.
Then we obtain a strict $L_\infty$-embedding
```

Per le domande, [teorema 3.40 e osservazione 3.41](https://arxiv.org/pdf/2206.03137#page=21) per nucleo e immersione. Non affermare che tutte le osservabili sul quoziente si sollevino.

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up S06** — …

<a id="i06"></a>

### I06 · Dire in quale algebra si prende l’ideale

**Slide 6 · p. 9 · ultima frase del teorema · testo approvato**

Il commento LaTeX dopo “ideal” nasconde anche il punto finale. La precisazione serve per giustificare la definizione del primo blocco. [Miti e Ryvkin, lemma 4.5](https://arxiv.org/pdf/2506.00234#page=20).

```latex
The trivial observables form an ideal in the reducible
$L_\infty$-subalgebra, so all brackets descend to the quotient.
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up I06** — …

<a id="n06"></a>

### N06 · Far sentire subito la differenza fra riducibile e banale

**Slide 6 · p. 9 · apertura delle note**

L’esempio di traslazione arriva ora dopo il confronto regolare. Portarlo davanti al quoziente. Sostituire il primo paragrafo con quello seguente, poi riprendere da “Now let a connected Lie group”. Nell’ultimo paragrafo ripartire da “With L. Ryvkin”. Resta disponibile la tabella Q2.

```latex
Take translations in $q_2$ on $T^*\mathbb R^2$ and impose $p_2=0$.
We keep $q_1$, identify $p_2$ with zero and discard $q_2$ because
it varies along the orbits. This is the idea behind our quotient.
With C.~Blacker and L.~Ryvkin we defined it directly on $M$,
assuming the infinitesimal action is tangent to $N$ and $\omega$
is reducible. The orbit space can be singular.
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N06** — …

<a id="n07"></a>

### N07 · Collegare la domanda sulla quantizzazione al caso costante

**Slide 7 · p. 10 · attacco delle note**

La slide contiene già l’esempio giusto. Per esplicitare il ritorno alla seconda domanda della 5, sostituire le prime due frasi delle note. Conservare il resto, compresa la correzione esatta e il secondo morfismo.

```latex
Let me turn to the second question, starting with prequantization.
Why keep the function as well as its vector field? Take $f=1$.
Its Hamiltonian vector field vanishes, but the lift still rotates
the circle fibre.
```

Il passaggio da $\psi$ a $\Phi$ merita una pausa. La formula per la parte lineare di $\Phi$ nelle note va mantenuta con la precisazione “up to homotopy”. [Fiorenza e Miti, fine §3.3](https://arxiv.org/pdf/2602.14702#page=14).

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N07** — …

<a id="n08"></a>

### N08 · Separare la trasgressione dall’involuzione

**Slide 8 · p. 11 · chiusura delle note**

Il trifoglio illustra un filamento. Le forme in involuzione appartengono alla costruzione sui link. Dire a voce quando si passa dal teorema visualizzato al secondo risultato. Sostituire le due frasi da “For links” alla fine.

> There is a second result in the same paper. In the Massey construction for links, we found Hamiltonian one-forms that are conserved along the flow and have vanishing pairwise brackets. I will return to this example when I discuss integrability at Bicocca.

[Trasgressione, teorema 2.1](https://arxiv.org/pdf/1805.01696#page=8) e [involuzione, teorema 4.2](https://arxiv.org/pdf/1805.01696#page=16) sono due passaggi distinti.

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N08** — …

<a id="n09"></a>

### N09 · Ridurre il testo orale conservando i tre obiettivi

**Slide 9 · p. 13 · note · priorità alta**

La versione corrente occupa circa 82 secondi a 110 parole/min. Questa versione lascia il tempo di mostrare la proiezione e la prima componente di $f$. Restano i rappresentanti a ordine finito, la covarianza gauge-natural e la domanda sul tensore.

```latex
With F.~Zanello, we study multisymplectic geometry on the infinite
jet bundle. Which forms come from a finite jet bundle, and what
order do we need?
\par\smallskip
In the gauge-natural framework of L.~Fatibene and M.~Francaviglia,
principal bundle automorphisms lift to the fields and the
Lagrangian is covariant under these lifts. We seek a homotopy
comomentum map for the induced action on jets.
\par\smallskip
Usually we contract the stress-energy tensor with a vector field
to obtain a current. Can we recover the tensor from the
comomentum map?
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N09** — …

<a id="n10"></a>

### N10 · Far capire perché compare il gruppoide

**Slide 10 · p. 14 · sostituzione delle note**

Tenere la distinzione essenziale fra frecce e bisezioni olonome. Evitare di suggerire che ogni isometria ammetta automaticamente un sollevamento per una struttura spin assegnata.

```latex
In Minkowski space, an event, its image and a linear isometry
of their tangent spaces determine a unique Poincar\'e transformation.
In curved spacetime these data still compose, even when there is
no global isometry. This gives our finite-dimensional groupoid.
\par\smallskip
A bisection recovers an isometry when its arrows are the actual
derivatives of the underlying diffeomorphism. For a chosen spin
structure, we want to describe the lifts of the isometries
that preserve it.
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N10** — …

<a id="s11"></a>

### S11 · Riparare la frase interrotta dalla prima formula

**Slide 11 · p. 15 · testo approvato**

Nel PDF, il punto dopo $T^*M$ precede “is a higher Dirac structure”. La soluzione seguente rende la formula autonoma e lascia invariata la convenzione di segno.

```latex
A multisymplectic $(n+1)$-form $\omega$ defines a higher Dirac
structure via its graph
\[
  L_\omega=\{X+\iota_X\omega\mid X\in TM\}
  \subset TM\oplus\textstyle\bigwedge^n T^*M .
\]
The Hamiltonian equation reads
```

- [x] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up S11** — …

<a id="n11"></a>

### N11 · Dare un significato preciso a “homotopy fibre” nel parlato

**Slide 11 · p. 15 · note · da validare con l’autore**

Un esperto può chiedere “fibra di quale morfismo?”. La slide distingue correttamente il caso untwisted dal programma twisted. Per il risultato in preparazione occorre una formulazione che l’autore ritenga divulgabile. Non ricostruire il morfismo dai risultati pubblicati su Courant. Per ora userei questo passaggio breve al posto del secondo paragrafo.

> M. Zambon constructed an algebra of observables using Hamiltonian forms. We keep the vector fields as well. With D. Fiorenza and A. Basu, we have proved a homotopy-fibre description of this model for untwisted higher Dirac structures.

**Per l’autore** — Se vuoi identificare il morfismo a voce, indica nel follow-up dominio, codominio e convenzione. [Zambon, teorema 6.7](https://arxiv.org/abs/1003.1004) riguarda il modello sulle forme.

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up N11** — …

## Finitura e gestione delle domande

<a id="v04"></a>

### V04 · Uniformare maiuscole e inglese dei titoli

**Slide 4 · p. 6 · tipografia su testo approvato**

Il titolo alterna maiuscole e minuscole. Userei la stessa grafia delle slide 6–11. Non cambierei la sezione “Research Context”, già scelta dall’autore.

```latex
\begin{frame}{A multisymplectic approach to classical field theory}
\begin{defblock}[Multisymplectic manifold \emph{(Cantrijn, Ibort, de Le\'on)}]
```

Le due righe sostituiscono le rispettive intestazioni. Conservare il comando di dimensione e il contenuto intermedio.

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up V04** — …

<a id="v05"></a>

### V05 · Uniformare il colore dei riferimenti bibliografici

**Slide 5 · p. 7 · grafica su testo approvato**

Nel PDF gli autori della definizione sono ancora colorati esplicitamente con `red!70!black`. La slide è approvata. Togliere solo il colore forzato e mantenere il collegamento al paper, come per il riferimento della 9.

```latex
\begin{defblock}[Homotopy comomentum map \emph{(\href{https://arxiv.org/pdf/1304.2051\#page=12}{Callies, Fr\'egier, Rogers, Zambon})}]
```

- [x] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up V05** — …

<a id="v07"></a>

### V07 · Usare la stessa grafia di fibre nelle slide 7 e 11

**Slide 7 · p. 10 · tipografia su testo approvato**

Nel primo blocco compare “fibre rotation”, nell’ultimo “homotopy fibers”. Adottare la grafia già usata nella 11 per il solo titolo della 7.

```latex
\begin{thmblock}[From twisted to untwisted Courant algebras via \emph{homotopy fibres}]
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up V07** — …

<a id="q09"></a>

### Q09 · Rendere autonoma la riserva numerica

**Solo PDF extras · p. 9**

Dopo la rimozione dell’esercizio dalla slide 12, “both routes” non ha più un antecedente visibile. Sostituire la prima frase nella sola riserva. La formula resta un controllo locale. Evitare di presentarlo come validazione numerica dell’intero schema.

```latex
For Klein--Gordon on a circle, compare restricting to even fields
before and after spatial discretization. At $x=0$, both routes give
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up Q09** — …

<a id="d48"></a>

### D48 · Precisare la provenienza delle immagini e dei materiali di riserva

**PDF principale · p. 48 · disclosure**

La voce “Examples” cita il diagramma borromeo e il test, entrambi negli extras. Il trifoglio della slide 8 è invece visibile a tutti. La provenienza è già nell’intestazione del sorgente. Sostituire solo questa voce, conservando il resto della disclosure e il link al registro.

```latex
\item \textbf{Figures and examples.} Codex redrew the trefoil on slide 8.
The separate Q\&A deck includes a Borromean diagram drawn by
Codex and a numerical check it suggested.
```

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up D48** — …

<a id="t01"></a>

### T01 · Provare due punti di controllo sul tempo

**Solo scaletta e prova orale**

Per una prima prova userei due riferimenti, lasciando invariati i tempi di sezione nel sorgente.

- All’ingresso della slide 6, mirare a 3:15. Se si è già oltre i 4 minuti, rinviare l’esempio delle traslazioni alla riserva Q2.
- All’ingresso della slide 9, mirare a 8:45. Se si è oltre i 10 minuti, mantenere per ogni lavoro in corso un obiettivo e una sola spiegazione orale della formula.
- Entrare nella slide 12 entro 12:00. Dedicare circa un minuto a ciascun tema, poi chiudere. Fermarsi sulla p. 17.

**Prova effettiva** — ingresso 6 `mm:ss` · ingresso 9 `mm:ss` · ingresso 12 `mm:ss` · fine `mm:ss`

- [ ] Approvo
- [ ] Mantieni la versione attuale
- [ ] Rivedi

**Follow-up T01** — …

## Verifiche e riserva

- **PDF principale, 48 pagine.** Controllate le pagine renderizzate. Il titolo e le cinque pagine di sezione sono leggibili e distinti. La parte espositiva non presenta avvisi di sforamento nel log finale. Le pagine 9 e 10 sono le più dense. Terrei i due livelli di risultati e la riga dei coautori sopra ciascun risultato.
- **Appendice, pp. 18–48.** I sette frame del Corpus conservano i numeri originali. Nel log restano avvisi orizzontali delle figure nelle sovrapposizioni, fino a circa 16,7 pt. Il controllo visivo non ha mostrato una perdita delle formule principali. Usare le pagine indicate sotto senza riscrivere il Corpus. La p. 47 è una motivazione storica di MultiPlexus e ha un’affermazione programmatica ampia. Eviterei di usarla per riassumere la candidatura corrente.
- **Note, 43 pagine.** Verificato l’abbinamento con la parte proiettata. Le pagine 14, 16 e 28 sono dense. Le note del Corpus sono materiale di riserva, fuori dalla stima di 1.280 parole. L’ultima nota del Corpus, p. 42, ha tempi e istruzioni del talk di origine.
- **Extras, 9 pagine.** Le pagine 2–6 permettono di rispondere senza aggiungere dimostrazioni nel tempo principale. La p. 8 è il raccordo più diretto con i progetti A e B della proposta. La p. 9 rimane esterna alla presentazione.
- **Candidatura.** Riscontro con il CV locale, il piano inviato `2026-Proposal-Unimib.tex` e la [scheda della selezione](../selection-guidelines/2026-Bicocca-info.md). Non ho identificato una lettera UniMiB separata. Il progetto C comprende sistemi di tipo KdV, leggi di conservazione e fluidi. L’interazione con Cristadoro è esplorativa. Il risultato in preparazione con A. Basu e D. Fiorenza segue il piano dell’autore e non è stato controllato su un manoscritto inedito.
- **Limiti del controllo.** Restano da verificare la resa nella condivisione Webex effettiva e il tempo a voce. Il file per la revisione è `build/2026-Bicocca-interview-review.pdf`. Nella cartella di build principale esiste anche una copia senza suffisso, precedente alla revisione. Per le domande, aprire separatamente `build/2026-Bicocca-interview-extras.pdf`.

| Se chiedono di… | Aprire | Primo punto da mostrare |
| --- | --- | --- |
| distinguere un dato locale da un dato di Cauchy | p. 19 o Q7 | un evento e l’intera superficie di Cauchy |
| ricostruire la convenzione simplettica | p. 22 | $\omega=d\theta$ e $\iota_{v_f}\omega=-df$ |
| spiegare la non degenerazione e gli esempi | p. 28 | iniettività della contrazione |
| confrontare parentesi e Jacobi | p. 34 | termine omotopico e assenza di un prodotto ordinario fra forme dello stesso grado |
| passare da simmetrie a quantità conservate | pp. 35 e 40 | ipotesi d’invarianza e ciclo di Lie |
| espandere il triangolo della 5 | p. 46 | identità delle componenti della mappa |
| motivare l’esempio dei link | Q1 | il dato triplo distingue le configurazioni |
| capire il quoziente della 6 | Q2, poi Q3–Q5 | $q_1$, $p_2$, $q_2$ e il nucleo della restrizione |
| tornare alla mappa in dimensione tre | Q6 | l’effetto dell’esattezza su una curva chiusa |
| illustrare il progetto da fare in Bicocca | Q8 | da una corrente locale a una carica su una superficie di Cauchy |
| chiarire l’ordine fra riduzione e discretizzazione | Q9 | test locale all’estremo della griglia, con le ipotesi della scheda Q09 |

La sigla **Q** indica la pagina del PDF separato degli extras. Per l’appendice del PDF principale si usano i numeri di pagina del lettore.

## Istruzioni aggiuntive dell’autore

**Priorità o esclusioni** — …

**Frasi da conservare alla lettera** — …

**Altre osservazioni dopo la prova** — …
