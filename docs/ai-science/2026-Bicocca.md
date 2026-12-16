# Milano-Bicocca · 2026

[Tutte le schede](../README.md#interazioni-scientifiche) · [Sorgente del talk](../../Archive-Interview/Post-AI/2026-Bicocca-interview.tex) · [Scaletta e tempi](../guidelines/2026-Bicocca.md) · [Selezione](../selection-guidelines/2026-Bicocca-info.md)

**Quali osservabili sopravvivono alla riduzione?** La [slide 12 approvata](../../Archive-Interview/Post-AI/2026-Bicocca-interview.tex#L582-L609) propone un confronto con Gregorio Falqui e Paolo Lorenzoni sui sistemi integrabili e con Renzo Ricca sulla topologia dei vortici. Le [note orali](../../Archive-Interview/Post-AI/2026-Bicocca-interview.tex#L611-L629) aggiungono Giampaolo Cristadoro sul trasporto tra celle. Sono piste per il [gruppo di Fisica matematica](https://www.matapp.unimib.it/it/ricerca/linee-ricerca/fisica-matematica). Gli articoli citati documentano i risultati di partenza. Le domande di Antonio restano proposte.

[Poisson](#fasci-di-poisson) · [Vortici](#topologia-dei-vortici) · [Trasporto](#trasporto-tra-celle) · [Profili della commissione](#profili-della-commissione) · [Klein–Gordon](#riduzione-e-discretizzazione) · [Lavori e fonti](#risultati-e-fonti)

## Fasci di Poisson

**G. Falqui e P. Lorenzoni.** Il loro [lavoro sui fasci di Poisson](https://arxiv.org/abs/1106.1546) studia il ruolo di parentesi compatibili nei sistemi integrabili. Antonio potrebbe proporre di confrontare le riduzioni di più parentesi mediante una stessa tripla di vincoli e discutere quali quantità conservate si recuperino dall’algebra ridotta.

**Legame con il lavoro su fluidi e nodi.** [Miti e Spera, teorema 4.2, p. 351](https://iris.uniroma1.it/retrieve/03fd01a5-96fb-4d15-a4ea-38ed342ecc90/Miti_A-hydrodynamical-homotopy_2022.pdf#page=17) dimostrano che le 1-forme della costruzione di Massey sono integrali primi in involuzione per il flusso considerato. Il [§5, p. 352](https://iris.uniroma1.it/retrieve/03fd01a5-96fb-4d15-a4ea-38ed342ecc90/Miti_A-hydrodynamical-homotopy_2022.pdf#page=18) propone di approfondire il significato di integrabilità in geometria multisimplettica. Lasciare aperta la questione della completa integrabilità. Il confronto con la riduzione è uno spunto per il colloquio.

**Come verificare che entrambe le parentesi discendano?** Per la [riduzione bi-hamiltoniana](https://www.boa.unimib.it/handle/10281/18561) di un [fascio di Poisson](https://boa.unimib.it/handle/10281/44713), verificare la chiusura di $A_{\rm N}$ e la proprietà di ideale di $A_0$ in $A_{\rm N}$ per ciascuna parentesi. Per linearità queste condizioni valgono per tutto il fascio. Vedi anche gli [invarianti dei fasci ridotti](https://www.boa.unimib.it/handle/10281/251796).

Nell’[esempio della prima bozza](https://github.com/MasterToninus/Slides_PostDoc-Interview/blob/345b1a77918463df335ee66ab37e503bd2dc7314/Archive-Interview/Post-AI/2026-Bicocca-interview.tex#L548-L565) $p_2$ rappresenta zero. Aggiungendo $\partial_{q_1}\wedge\partial_{p_2}$ al bivettore canonico si ottiene $\{q_1,p_2\}=1$. Il secondo bivettore viola la condizione di ideale per lo stesso quoziente.

## Topologia dei vortici

**R. Ricca.** Collegare [elicità e nodi fluidi](https://boa.unimib.it/handle/10281/49448) al filamento della slide 8 e agli [invarianti di concatenamento studiati con M. Spera](https://arxiv.org/abs/1805.01696). Quali invarianti si possono ancora calcolare dopo la riduzione per simmetria?

**Che cosa distingue tre anelli borromei da tre anelli separati?** Il [lavoro di Ricca, Zhong e Zhan sugli anelli ottici](https://www.boa.unimib.it/handle/10281/619482) offre un confronto sulla [topologia delle curve](https://www.unimib.it/renzo-ricca). Per i fluidi il punto di partenza è il lavoro di [Miti e Spera](https://doi.org/10.1017/S1446788720000518). Tre componenti ordinate e orientate con allacciamenti a coppie nulli ammettono un [invariante triplo intero](https://arxiv.org/abs/0901.1612). Fissato il modello di fluido, occorre verificare se questo invariante sia costante sulle fibre della riduzione proposta.

## Trasporto tra celle

**Solo nelle note orali, G. Cristadoro.** Il [lavoro con R. Artuso](https://arxiv.org/abs/nlin/0302013) motiva una domanda esplorativa sulle osservabili di trasporto recuperabili dalla dinamica ridotta in modelli hamiltoniani.

Consideriamo un sistema periodico. Due posizioni che differiscono per una cella vengono identificate. Una traiettoria può allora chiudersi nel quoziente pur avendo cambiato cella.

| Punto di contatto | Dato già presente nella letteratura | Possibile contributo da discutere | Valutazione |
| --- | --- | --- | --- |
| Trasporto periodico | [R. Artuso e G. Cristadoro, eq. (2)–(7) e fig. 1](https://arxiv.org/pdf/nlin/0302013#page=1) distinguono posizione nella cella e indice della cella. A un’orbita periodica associano lo spostamento intero. | Distinguere le osservabili definite sul quoziente dai dati che richiedono anche i salti lungo la traiettoria. Confrontare lo spostamento netto e il primo attraversamento. | **Esempio delle note.** La riduzione è visibile già nel modello. |
| Mappa che preserva l’area | [R. Artuso, L. Cavallasca e G. Cristadoro, §V, eq. (29)](https://adams.dm.unipi.it/~fismat/papers/Cristadoro/paper.pdf#page=6) aggiungono un indice intero alla dinamica sul toro. | Usare il modello come esempio per confrontare osservabili della dinamica di base e osservabili del moto tra celle. | La mappa fornisce un esempio esplicito di salti tra celle. |
| Primo passaggio di passeggiate aleatorie | [M. Radice e G. Cristadoro](https://www.boa.unimib.it/handle/10281/605501) studiano tempo e posizione del primo superamento di una soglia. | Precisare quali dati servono per distinguere i due osservabili prima di tentare un confronto con il caso deterministico. | Collegamento più indiretto. Il modello assume incrementi indipendenti e identicamente distribuiti. |

**Esempio per le domande.** Seguendo la posizione modulo una cella, un’orbita può tornare al punto di partenza nella cella di riferimento. Se la traiettoria sollevata termina due celle più avanti, il suo spostamento intero è $+2$. Per sapere *quando* ha superato una soglia lungo il percorso occorre distinguere il totale a fine ciclo dalla sequenza dei salti. È un esempio illustrativo. La rappresentazione mediante salti è già nel lavoro citato. La possibile interazione consiste nel confrontare, per una stessa riduzione, i dati necessari a osservabili diverse. Non si presume una struttura hamiltoniana per la mappa ridotta, né una nuova applicazione già dimostrata delle triple di vincoli.

### Un esempio di primo passaggio

Le [note della prima bozza](https://github.com/MasterToninus/Slides_PostDoc-Interview/blob/345b1a77918463df335ee66ab37e503bd2dc7314/Archive-Interview/Post-AI/2026-Bicocca-interview.tex#L548-L565) propongono il seguente test a partire da [Artuso, Cavallasca e Cristadoro, eq. (2), (3) e (29)](https://adams.dm.unipi.it/~fismat/papers/Cristadoro/paper.pdf#page=6). La scelta del quoziente $u\sim -u$ e il calcolo dei tempi sono esempi preparati per il colloquio.

Con $\gamma=3$ e in unità di $\pi$, su $[-1,1)^2$ si itera $T(x,y)=(x+y+x^3,y+x^3)$ modulo 2. Prima di ogni passo si somma allo spostamento $S_n$ il salto $\operatorname{sgn}(x)$ se $xy\geq0$, zero altrimenti. L’inversione commuta con la dinamica e inverte i salti quasi ovunque. Ne segue che il tempo di uscita da $(-a,a)$ è invariante quasi ovunque. Il tempo del primo arrivo a $+a$ può dipendere dal rappresentante.

| Punto iniziale con $S_0=0$ | Prima uscita da $(-3,3)$ | Primo arrivo a $+3$ |
| --- | ---: | ---: |
| $(0.04,0.4)$ | 3 | 3 |
| $-(0.04,0.4)$ | 3 | 15 |

## Profili della commissione

Gli spunti servono a preparare il confronto. Le fonti documentano gli interessi scientifici dei singoli, senza anticipare domande della commissione o accordi di collaborazione. [Nomine e ruoli](../selection-guidelines/commissioni-colloqui-dicembre-2026.md)

| Commissario | Profilo documentato | Possibile tema di discussione |
| --- | --- | --- |
| Gregorio Falqui | Sistemi integrabili, [riduzione di Poisson e strutture bi-hamiltoniane](https://arxiv.org/abs/nlin/0204050), [fluidi stratificati](https://arxiv.org/abs/2604.22622). | Precisare quali osservabili sono costanti sulle foglie e come si definisce la parentesi sul quoziente. |
| Milvia Francesca Rossini | [Analisi numerica, interpolazione con kernel](https://www.unimib.it/milvia-francesca-rossini), [adattività e stabilità per PDE ellittiche](https://doi.org/10.1007/s10915-018-0851-2). | Proporre un test su Klein–Gordon con una simmetria esplicita, confrontando i due ordini di riduzione e discretizzazione. |
| Giampaolo Cristadoro | [Sistemi dinamici e fisica statistica](https://www.unimib.it/giampaolo-cristadoro), [trasporto anomalo e orbite periodiche](https://boa.unimib.it/handle/10281/185398). | Confrontare il primo passaggio e lo spostamento netto. La prima traccia di ripasso usava anche gli anelli borromei come esempio di informazione collettiva invisibile a coppie. |
| Paolo Lorenzoni (supplente) | [Gerarchie bi-hamiltoniane](https://arxiv.org/pdf/nlin/0309011). | Distinguere la discesa di una parentesi dalla compatibilità di due parentesi ridotte. |

### Tre punti di ripasso

1. Mostrare su un osservabile perché la parentesi ridotta è indipendente dai rappresentanti.
2. Per il test proposto, scegliere una simmetria spaziale che preservi la griglia e misurare lo scarto fra le due evoluzioni a passo decrescente.
3. Per gli anelli borromei, confrontare i tre linking numbers nulli con l'invariante triplo di [Milnor non nullo](https://arxiv.org/pdf/0901.1612#page=1).

## Riduzione e discretizzazione

**Test proposto, ancora da eseguire.** Il confronto con gli interessi di Milvia Francesca Rossini riguarda l’ordine fra riduzione e discretizzazione. La verifica locale è nella riserva Q9.

Per Klein–Gordon su un cerchio di lunghezza $2L$, restringersi ai campi pari per riflessione. È una riduzione per simmetria al settore invariante. Non c'è un gauge da eliminare. Sul semicerchio $[0,L]$ i campi lisci pari e periodici soddisfano condizioni di Neumann ai due estremi.

- **Prima ridurre.** Discretizzare sul semicerchio imponendo Neumann mediante punti fantasma speculari.
- **Prima discretizzare.** Usare differenze centrate sulla griglia periodica di $2N$ punti e restringere ai vettori pari.
- **Confronto.** Indicare con $R$ la restrizione e con $A_h$ l'operatore spaziale. Calcolare $\|R A_h^{per}u-A_h^{Neu}Ru\|_\infty$ per dati pari. Al primo nodo entrambe le seconde differenze devono dare $2(u_1-u_0)/h^2$. Verificare anche l'altro estremo. Uno scarto superiore all'arrotondamento suggerisce di controllare lo stencil al bordo. Per confrontare le forme simplettiche occorre anche pesare i nodi estremi e tener conto del fattore due dovuto alla riflessione.

## Risultati e fonti

La proposta `2026-Proposal-Unimib` collega osservabili, simmetrie e fluidi. Il progetto C comprende sistemi di tipo KdV, leggi di conservazione e fluidi. I riferimenti seguenti distinguono risultati pubblicati e lavori in corso.

- **P. 7, slide 5.** [Callies, Frégier, Rogers e Zambon, def./prop. 5.1](https://arxiv.org/pdf/1304.2051#page=12) per il sollevamento dell'azione infinitesimale. Il triangolo riassume il diagramma del frame 23 in appendice. Le due domande riguardano le osservabili ridotte per mappe momento omotopiche anche singolari e la generalizzazione degli schemi di quantizzazione geometrica e algebrica ai dati multisimplettici.
- **P. 9, slide 6.** Blacker, Miti e Ryvkin [definiscono l’algebra ridotta anche per vincoli singolari](https://arxiv.org/pdf/2206.03137#page=16) (def. 3.23). Nel caso regolare provano che il morfismo stretto di riduzione ha nucleo $I(N)$ e induce [l’immersione nelle osservabili di $N/G$](https://arxiv.org/pdf/2206.03137#page=21) (teorema 3.40, osservazione 3.41). Perché questo quoziente? [Miti e Ryvkin, teorema C e lemma 4.5](https://arxiv.org/pdf/2506.00234#page=20) ricavano dalle triple di vincoli sui dati di partenza una tripla sulle osservabili. Le riducibili formano una sottoalgebra e le banali un ideale in essa. Il [corollario 4.15](https://arxiv.org/pdf/2506.00234#page=24) recupera la definizione precedente. Per le domande, l’[esempio 4.25](https://arxiv.org/pdf/2506.00234#page=27) mostra che l’immersione può non essere suriettiva.
- **P. 10, slide 7.** La [prequantizzazione simplettica](https://arxiv.org/pdf/2209.05836#page=5) associa a $f$ la coppia $(X_f,f)$ e preserva la parentesi. Passando a $(X_\alpha,\alpha)$ compare un termine esatto. La componente $\psi_2$ dell’[immersione di Miti e Zambon, teorema 4.20](https://arxiv.org/pdf/2209.05836#page=22) ne tiene conto. [Fiorenza e Miti, teoremi A–C](https://arxiv.org/pdf/2602.14702#page=3) usano i limiti omotopici per ricavare l’immersione e un secondo morfismo verso l’algebra di Courant non twistata di grado superiore. La parte lineare del secondo morfismo è [omotopa alla mappa di complessi](https://arxiv.org/pdf/2602.14702#page=14) dell’[eq. (11)](https://arxiv.org/pdf/2602.14702#page=9), che in grado zero manda $(X,\alpha)$ in $(X,d\alpha)$. La domanda di p. 7 sulla quantizzazione resta aperta.
- **P. 11, slide 8.** Il trifoglio illustra un filamento vorticoso orientato. [Miti e Spera, eq. (2.4)–(2.7)](https://arxiv.org/pdf/1805.01696#page=6) descrivono la forma simplettica sullo spazio dei nodi. Il [teorema 2.1](https://arxiv.org/pdf/1805.01696#page=8) fornisce la mappa di comomento omotopica e la sua trasgressione. Il [teorema 4.2](https://arxiv.org/pdf/1805.01696#page=16) riguarda gli integrali primi in involuzione per il flusso associato alla costruzione di Massey per link.
- **P. 13, slide 9.** Lavoro in corso con F. Zanello, secondo le indicazioni di Antonio del 15 dicembre e il progetto B della proposta Bicocca. Sviluppare la teoria multisimplettica su $J^\infty E$ e discutere i rappresentanti a ordine finito. Per le teorie di campo gauge-natural, costruire la mappa di comomento omotopica e ricavarne il tensore energia-impulso. Il pullback riguarda una forma generica $\beta$. La slide lascia aperti sia l’ordine necessario sia la ricostruzione del tensore.
  - **Teorie gauge-natural.** Nel [formalismo di L. Fatibene e M. Francaviglia](https://doi.org/10.1007/978-94-017-2384-8), gli automorfismi di $P\to X$ inducono canonicamente trasformazioni del fibrato dei campi. La lagrangiana è covariante rispetto a queste trasformazioni. Vedi anche [Fatibene, Francaviglia e Palese, §3](https://arxiv.org/pdf/math-ph/0311028#page=5) e [Fatibene, §2.1](https://www.fatibene.org/media/files/Book2.pdf#page=118).
- **P. 14, slide 10.** Con A. Frabetti, S. Amiel e M. D’Agostino. In Minkowski il valore e il differenziale in un evento determinano la trasformazione di Poincaré. Nel caso curvo si compongono isometrie lineari fra spazi tangenti. Il gruppoide è di dimensione finita e le sue bisezioni olonome restituiscono le isometrie. Per il criterio di olonomia si veda [A. D. Blaom, appendice A](https://sigma-journal.com/2016/114/sigma16-114.pdf#page=25) nel caso riemanniano. Per il passaggio a Spin si restringono le frecce a quelle che preservano orientazione e orientazione temporale. L’obiettivo è descrivere il gruppo dei sollevamenti delle isometrie compatibili con la struttura spin scelta.
- **P. 15, slide 11.** Il grafico di $\omega$ traduce l’equazione della slide 4 in $X-d\alpha\in L_\omega$. Per un $L$ generale si conservano le coppie hamiltoniane. Distinguere il modello sulle forme di [M. Zambon, teorema 6.7](https://arxiv.org/abs/1003.1004) dal risultato sulle coppie con A. Basu e D. Fiorenza, in preparazione, riportato nel piano di ricerca 2026 dell’autore (linea di ricerca 1a). La proprietà di fibra omotopica vale per tutte le strutture di Dirac superiori nel caso non twistato. L’estensione al caso di una parentesi twistata da una forma chiusa resta aperta.
