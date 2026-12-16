# Napoli Federico II · IPD-07-2026/DMA

*Hamiltonian analysis of the Einstein’s equations in General Relativity* · 17 dicembre 2026

[Zampini, Blohmann e riduzione delle osservabili](napoli-zampini-blohmann.md) · [Convocazione](../selection-guidelines/2026-Napoli-info.md) · [Apertura in inglese](dicembre-2026.md) · [Commissione](../selection-guidelines/commissioni-colloqui-dicembre-2026.md)

## A. Sintesi di una pagina

**La domanda.** Quali dati su un'ipersuperficie rappresentano stati gravitazionali distinti? In assenza di una superficie di Cauchy globale, anche una risposta completa sui dati lascia da stabilire quali soluzioni globali rappresentino.

**Il bando.** Il progetto cerca una descrizione hamiltoniana covariante della gravità su spazi-tempi non globalmente iperbolici. Parte da Yang–Mills sui fibrati di jet e dalla formulazione di Palatini. I tre obiettivi sono i seguenti. [Testo ufficiale, pp. 2-3](https://www.unina.it/documents/d/guest/IR_MA_IPD_2026_07_bando#page=2)

1. Analizzare globalmente, su varietà di Hilbert, l'algoritmo presimplettico di Palatini.
2. Caratterizzare geometricamente le simmetrie di gauge tramite il nucleo della forma presimplettica, valutando una descrizione tramite diffeomorfismi del bordo e individuando il settore di Lorentz.
3. Studiare la geometria dello spazio dei campi modulo gauge.

**Il punto di partenza dimostrato.** In quattro dimensioni Canepa, Cattaneo e Schiavina (CCS) distinguono due passaggi. Nei dati grezzi al bordo si eliminano variazioni della connessione invisibili alla forma. Nello spazio simplettico così ottenuto si impongono i vincoli di prima classe e si riduce la loro superficie lungo le direzioni caratteristiche. Il teorema richiede metrica indotta non degenere, quindi ammette un bordo spaziale o temporale. Non stabilisce che il quoziente sia una varietà di Hilbert né che ogni dato ammesso determini una soluzione globale. [CCS, §§ 2.2, 4 e 5](https://arxiv.org/pdf/2001.11004#page=6)

**L'interpretazione più vicina al bando.** Ciaglia e coautori annullano il termine quadratico nei momenti e poi vincolano i momenti alla tetrade. Questa seconda operazione cambia le variazioni ammesse. La teoria topologica libera imporrebbe curvatura nulla, mentre Palatini ammette soluzioni di vuoto con curvatura di Weyl non nulla. Il riscontro è testuale e matematico, ma il bando non cita il lavoro. [§§ 2.2-2.3, eq. (28)-(38)](https://arxiv.org/pdf/2311.15714#page=9)

**La difficoltà globale.** L'azione e le equazioni locali non richiedono un teorema di Cauchy. Per identificare dati e soluzioni servono invece esistenza, unicità modulo gauge, controllo del flusso e regolarità della restrizione. Per Peierls servono anche inversi causali del problema linearizzato opportunamente fissato. Il bando lascia aperti lo spazio-tempo modello, le condizioni al contorno e gli spazi funzionali.

**Primo calcolo proposto.** Su una striscia piatta con pareti temporali, calcolare il flusso per Klein–Gordon con Dirichlet omogenee. Passare poi a Palatini linearizzato attorno a una tetrade piatta. Cercare condizioni che conservino i vincoli e rendano nullo il flusso, calcolando a parte le trasformazioni con carica. Il passaggio alla gravità è la parte da dimostrare.

## B. Obiettivi e risultati disponibili

| Obiettivo | Risultato noto | Ipotesi | Limite | Fonte primaria |
| --- | --- | --- | --- | --- |
| 1 · Dai jet all'evoluzione | Equazioni su un collare espresse da un sistema presimplettico | Teoria del primo ordine, decomposizione trasversa locale e vincolo di Palatini | Il collare non fornisce una foliazione globale di Cauchy | [Ibort–Spivak, § 2.1, lemma 2.1 e teorema 4.1](https://arxiv.org/pdf/1605.03492#page=25) |
| 1 · Algoritmo | Vincoli successivi, dinamica e identificazione locale con Einstein nel vuoto | Tetrade invertibile, formulazione estesa vicino a una sezione | Da controllare domini, immagini e tangenza nel completamento di Hilbert | [Ciaglia et al., § 2.3, (38)-(52)](https://arxiv.org/pdf/2311.15714#page=11) |
| 2 · Nucleo | Traslazioni della connessione e successiva coisotropia dei vincoli | In 4D, coframe al bordo iniettivo e metrica indotta non degenere per i teoremi 17 e 22 | Bordo nullo escluso da questi teoremi. I due nuclei hanno significati diversi | [CCS, (6), (17), (20), teoremi 17 e 22](https://arxiv.org/pdf/2001.11004#page=11) |
| 2 · Cariche | Un generatore può lasciare un termine di superficie | Variazioni ammesse, potenziale e termini di bordo fissati | Un'azione formale sui campi non basta a stabilire che sia gauge | [Harlow–Wu, (2.23)-(2.25), (2.47)-(2.51)](https://arxiv.org/pdf/1906.08616#page=15) |
| 3 · Quoziente | Stratificazione per tipo d'orbita in dimensione infinita | Azione propria, slice a ogni punto, proprietà di approssimazione | Le ipotesi vanno verificate per il gruppo effettivamente scelto | [Diez–Rudolph, teorema 4.6, p. 39](https://arxiv.org/pdf/1812.04698#page=39) |
| 3 · Parentesi | Proiezione da un ampliamento simplettico su $M_\infty$ sotto ipotesi di piattezza | Fibrato regolare e connessione piatta | Esistenza e interpretazione della condizione di DeWitt congetturate | [Ciaglia et al., § 2.4, p. 15](https://arxiv.org/pdf/2311.15714#page=15) |

### Che cosa viene ridotto in CCS

Con $\Lambda=0$, a fattori convenzionali vicino, in quattro dimensioni

$$
S[e,\omega]=\frac12\int_M\langle e\wedge e\wedge F_\omega\rangle,\qquad
\alpha_\Sigma=\frac12\int_\Sigma\langle e\wedge e\wedge\delta\omega\rangle .
$$

Le parentesi contraggono gli indici interni con il volume di Minkowski. Il coframe $e:TM\to V$ è invertibile, la connessione ortogonale $\omega$ è indipendente. Variando $\omega$ si ottiene $D_\omega(e\wedge e)=0$, equivalente qui a torsione nulla. Variando $e$ si ottiene l'equazione di Einstein in forma tetradica $e\wedge F_\omega=0$, con prodotto esterno anche negli indici interni. È la formulazione tetradica suggerita dal settore di Lorentz. [CCS, § 2.1, (4)-(5)](https://arxiv.org/pdf/2001.11004#page=5)

1. Su $\Sigma=\partial M$, $e|_{T\Sigma}$ è iniettivo. Sui campi di prebordo il nucleo di $\delta\alpha_\Sigma$ è $(0,v)$ con $e\wedge v=0$. Eliminare le traslazioni $\omega\mapsto\omega+v$ dà lo spazio di fase geometrico. La scelta di un complemento $e_n$ all'immagine di $e$ e il vincolo strutturale (17) selezionano il rappresentante della connessione. L'iniettività da sola non esclude un piano nullo. Si assume anche $g_\Sigma=e^*\eta$ non degenere. [CCS, pp. 6-7 e 11, teorema 17](https://arxiv.org/pdf/2001.11004#page=6)
2. I vincoli $L_c,P_\xi,H_\lambda$ descrivono il settore interno, quello tangenziale e la deformazione trasversa rispetto al complemento scelto. Definiscono una superficie coisotropa $C$. Il secondo quoziente è $C/\ker(\Omega_{\rm geom}|_C)$. Il § 5 discute esplicitamente la regolarità assunta. Non si identificano automaticamente questo spazio, i campi fuori dalle equazioni modulo trasformazioni e le soluzioni globali modulo gauge. [CCS, teorema 22, osservazioni 24-25, pp. 12-16](https://arxiv.org/pdf/2001.11004#page=12)

Il bordo liscio del calcolo non include un'analisi di spigoli con cariche proprie. Nell'applicazione a superfici non compatte occorre inoltre specificare supporti o decadimento. Non attribuisco al teorema un'ipotesi di Cauchy o un risultato di esistenza per un problema iniziale-al-bordo.

### Perché il limite topologico è un indizio preciso

Per il fibrato delle connessioni $E\to M$, $J^1E$ registra valore e prime derivate. La curvatura usa la parte antisimmetrica delle derivate e il commutatore. Nel duale affine dei jet si accoppiano i multimomenti alle derivate in tutte le direzioni. Si quozientano i termini costanti nelle derivate e una sezione hamiltoniana ripristina la densità di azione. La variazione produce le equazioni nel volume e un potenziale al bordo. Una scelta di collare separa poi la direzione trasversa. [Ibort–Spivak, §§ 2.1.1-2.1.3, pp. 3-8](https://arxiv.org/pdf/1605.03492#page=3)

- **Costruzione documentata.** Nelle convenzioni di Ciaglia et al. il termine $P^2/(4G)$ scompare per $G\to\infty$ a campi fissati. Resta $S^0=-\int P^{\mu\nu}_{IJ}F^{IJ}_{\mu\nu}\,\mathrm{vol}$. Qui $G$ è il parametro dell'articolo. Per $O(1,3)$ si restringe poi $P^{\mu\nu}_{IJ}$ al bivettore densitizzato $\epsilon e_I^{[\mu}e_J^{\nu]}$ costruito dalla tetrade inversa. L'equazione (35) è $S_P=\mathcal P^*S^0$. Variare prima liberamente $P$ e imporre dopo il vincolo darebbe equazioni troppo forti. [§ 2.2, pp. 9-11](https://arxiv.org/pdf/2311.15714#page=9)
- **Altra lettura della stessa struttura.** Dualizzando il momento in una due-forma, il termine residuo è di tipo $B\wedge F$. Il vincolo seleziona il settore tetradico $B\sim\star(e\wedge e)$, con duale interno. È l'analogia con BF vincolata. Ibort e Spivak descrivono già la fase topologica e il vincolo. Il bando non permette di attribuirgli una specifica versione di Plebanski né un limite di famiglie di soluzioni. [Ibort–Spivak, §§ 4.2-4.3, pp. 18-19](https://arxiv.org/pdf/1605.03492#page=18)

### Algoritmo e ostacolo funzionale

Sul dominio iniziale $M_0$ della dinamica estesa, la versione a tangenza stretta cerca iterativamente

$$
M_{r+1}=\{x\in M_r:\ \exists X_x\in T_xM_r,\quad
\Omega_x(X_x,Y)=dH_x(Y)\quad\forall Y\in T_xM_0\}.
$$

L'equazione si testa sullo spazio ambiente. Restringere anzitempo anche i vettori di prova può perdere condizioni. Al primo passo $dH$ deve annullarsi sul nucleo. Per una forma debole occorre davvero $dH\in\mathrm{im}\,\Omega^\flat$, che può essere più piccola dell'annullatore. Per esempio su $\ell^2\oplus\ell^2$ l'operatore antisimmetrico $(q,p)\mapsto(-Dp,Dq)$ con $D_{nn}=1/n$ ha nucleo nullo, ma $(1/n,0)_{n\ge1}$ non è nell'immagine.

**Programma da verificare.** Fissare ordini Sobolev, tracce, domini e condizioni al bordo. Per ogni vincolo controllare se il differenziale ha immagine chiusa e un inverso a destra sul bersaglio opportuno. Verificare regolarità dei livelli, stabilizzazione, scelta liscia di $X$ e sua integrabilità. Per operatori non limitati distinguere tangenza stretta e tangenza alla chiusura nella topologia specificata. Il solo arresto dell'algoritmo non dà un flusso. [Barbero, Prieto e Villaseñor, § II.2 e pp. 31-32](https://arxiv.org/pdf/1306.5854#page=5)

### Tre distinzioni globali

| Situazione | Che cosa si può affermare | Che cosa va dimostrato |
| --- | --- | --- |
| Spazio-tempo con bordo | Un bordo temporale permette flusso entrante. Esistono anche nozioni di iperbolicità globale per varietà con bordo temporale. | Scegliere condizioni che rendano differenziabile l'azione e controllino il flusso. Il bordo da solo non seleziona la dinamica. [Dappiaggi–Drago–Ferreira, §§ 2-3](https://arxiv.org/pdf/1804.03434#page=4) |
| Sezione non di Cauchy | Anche in Minkowski un disco in $t=0$ non determina la soluzione ovunque. Dati esterni al disco possono cambiare la soluzione fuori dal dominio di dipendenza. | Studiare nucleo e immagine della restrizione delle soluzioni ai dati. Su una sezione temporale l'assegnazione arbitraria di dati può essere incompatibile con l'equazione. |
| Condizioni aggiuntive | In un modello statico si può scegliere un'estensione autoaggiunta dell'operatore spaziale. Scelte diverse possono dare evoluzioni diverse anche senza un bordo materiale. | Provare esistenza, unicità e supporto causale per il dominio scelto. [Ishibashi–Wald, § 2 e teorema 3.1](https://arxiv.org/pdf/gr-qc/0305012#page=15) |

Nessuna di queste situazioni esaurisce gli spazi-tempi non globalmente iperbolici. Un'identità variazionale locale continua a valere per variazioni a supporto compatto nell'interno. Se $d\omega_{\rm cov}=0$ sulle soluzioni linearizzate e $\partial U=\Sigma_2-\Sigma_1+B$, allora

$$
\Omega_{\Sigma_2}-\Omega_{\Sigma_1}=-\int_B\omega_{\rm cov}.
$$

Occorrono superfici omologhe, integrali definiti e flusso nullo o compensato da termini di bordo. L'indipendenza della superficie non implica che la restrizione sia biunivoca. [Harlow–Wu, § 2, eq. (2.23)-(2.25)](https://arxiv.org/pdf/1906.08616#page=15)

**Esempio positivo circoscritto.** Il teorema 30 di Dappiaggi, Drago e Ferreira tratta uno spazio-tempo statico della proposizione 9, con le ipotesi di geometria limitata e di estensione ivi indicate. Usa una terna di bordo, $\gamma_1u=\Theta\gamma_0u$, $\Theta$ autoaggiunto densamente definito ed estensione spaziale $A_\Theta$ limitata inferiormente. Ottiene gli operatori avanzato e ritardato per $\partial_t^2+A_\Theta$. Il risultato non si estende per semplice analogia all'operatore di Einstein con gauge. [Proposizione 9, p. 6 e teorema 30, pp. 15-16](https://arxiv.org/pdf/1804.03434#page=15)

### Gauge, cariche e quoziente

Una variazione di Lorentz interna agisce, in una convenzione, con $\delta_\lambda e=\lambda e$, $\delta_\lambda\omega=-D_\omega\lambda$. Lascia invariata la metrica. Un diffeomorfismo agisce per pullback e richiede un sollevamento per descriverlo sul fibrato interno. In una trivializzazione $\mathcal L_\xi\omega=\iota_\xi F_\omega+D_\omega(\iota_\xi\omega)$. Questo spiega la sovrapposizione nelle formule. Lorentz non è in generale un sottogruppo dei diffeomorfismi della base. Nel § 2.3 di Ciaglia et al. la chiusura (59) è enunciata per campi a divergenza nulla sulla sezione, con azione (60). È un punto preciso da confrontare con il più ampio obiettivo 2. [Eq. (55)-(60), pp. 13-14](https://arxiv.org/pdf/2311.15714#page=13)

Per una trasformazione tangente alle soluzioni ammesse, a parametro fissato, si calcola $\Omega_\Sigma(\delta,\delta_\epsilon)$ per ogni variazione linearizzata ammessa. Se la contrazione si riduce a $\int_{\partial\Sigma}k_\epsilon(\delta)$, un parametro a supporto compatto nell'interno elimina il termine. In generale il test è l'annullamento per ogni $\delta$. Una contrazione non nulla ed esatta definisce $\delta Q_\epsilon$ e una carica a meno di costante. Con flusso o mancata integrabilità può mancare un Hamiltoniano. Il bordo dello spazio-tempo e il bordo della sezione sono oggetti diversi. Per Lorentz, nel settore senza torsione, un termine esatto nel potenziale può cancellare cariche interne di superficie. Occorre dichiarare la scelta. [Harlow–Wu, (2.47)-(2.51)](https://arxiv.org/pdf/1906.08616#page=21) · [De Paoli–Speziale, (32)-(35)](https://arxiv.org/pdf/1804.09685#page=8)

**Tre candidati.** Lo spazio cinematico $\mathcal F/\mathcal G$ del bando va precisato. Sui dati finali si può studiare $M_\infty/\ker\Omega_\infty$, dove la barra indica le foglie connesse. Sulle soluzioni con condizioni $B$ si studia $\mathrm{Sol}_B/\mathcal G_{\rm prop}$, con le trasformazioni ammesse prive di carica variabile che si decide di identificare. Le simmetrie discrete richiedono un controllo distinto. Per confrontare i due quozienti occorre una restrizione equivarante che induca una biiezione regolare e preservi le forme.

Un modello sufficiente è una superficie finale liscia con distribuzione caratteristica liscia e scissa, foglie date dalle orbite di un'azione libera e propria con sezioni locali regolari e quoziente Hausdorff. La forma basica discende, in dimensione infinita eventualmente solo in senso debole. Stabilizzatori variabili possono produrre singolarità. Persino la stratificazione richiede ipotesi. Senza azione propria il quoziente può non essere Hausdorff. [Diez–Rudolph, teoremi 4.2 e 4.6](https://arxiv.org/pdf/1812.04698#page=35)

Il § 2.4 di Ciaglia et al. cerca una parentesi su $M_\infty$ stesso proiettandola da un ampliamento simplettico. La piattezza è sufficiente in questo procedimento. Gli autori congetturano l'esistenza della connessione adatta e l'interpretazione orizzontale della condizione di DeWitt. Questa congettura non è un prerequisito generale per ridurre una forma presimplettica regolare. [§ 2.4, p. 15](https://arxiv.org/pdf/2311.15714#page=15)

## C. Cinque letture in ordine di priorità

Pagine del PDF arXiv, contando da uno. Il bando alle pp. 2-3 precede queste letture.

1. **[Canepa, Cattaneo, Schiavina, Boundary structure of General Relativity in tetrad variables](https://arxiv.org/pdf/2001.11004#page=5)**, pp. 5-7, 11-12 e 16. Ricostruire i due nuclei, il ruolo di $e_n$ e l'ipotesi sul bordo. Leggere gli enunciati 17 e 22 prima delle prove.
2. **[Ciaglia et al., The Geometry of the solution space … III](https://arxiv.org/pdf/2311.15714#page=11)**, prima pp. 11-15, poi 9-11. Segnare (38), (46), (52), (58)-(60) e l'ultimo paragrafo del § 2.4. Tornare a (35) per il limite vincolato.
3. **[Barbero, Prieto, Villaseñor, Hamiltonian treatment of linear field theories in the presence of boundaries](https://arxiv.org/pdf/1306.5854#page=5)**, pp. 5-8, 13-16 e 31-32. Ricostruire il dominio del campo hamiltoniano nel modello di Dirichlet e la tangenza alla chiusura.
4. **[Harlow, Wu, Covariant phase space with boundaries](https://arxiv.org/pdf/1906.08616#page=15)**, pp. 15-16 e 20-23. Confrontare corrente corretta e termine di carica (2.51).
5. **[Khavkine, Covariant phase space, constraints, gauge and the Peierls formula](https://arxiv.org/pdf/1402.1282#page=16)**, pp. 16-17, 46-50. Seguire i lemmi 2.4-2.5, il teorema 3.2 e l'esempio scalare. Evidenziare le ipotesi globali.

## D. Quattro domande di prova

Risposte pensate per 45-60 secondi ciascuna, da cronometrare a voce.

### 1. In what sense is gravity a topological limit of Yang–Mills theory?

I would distinguish two operations. In the first-order action, sending the parameter G to infinity removes the term quadratic in the momenta. What remains pairs an independent momentum with the curvature. If I vary that momentum freely, I obtain flatness, which is much stronger than the vacuum Einstein equations. The decisive step is to restrict the momentum to the densitized bivector built from an invertible tetrad before varying. The allowed variations then come from tetrad variations. The connection equation gives zero torsion, and the tetrad equation gives the vacuum Einstein equation. So the limit identifies a parent action. The constraint changes its dynamics.

### 2. Quale punto dell'algoritmo richiede davvero analisi funzionale?

Guarderei il primo passo. Se contraggo la forma presimplettica con un vettore, ottengo un covettore che annulla il nucleo. In dimensione infinita il viceversa può fallire. Basta un operatore diagonale con coefficienti uno su enne su uno spazio di successioni quadrato-sommabili. È iniettivo, ma la successione uno su enne non ha controimmagine in quello spazio. Per Palatini fisserei quindi gli spazi di Sobolev e le tracce prima di calcolare i vincoli. Studierò l'immagine dell'operatore e la possibilità di scegliere soluzioni tangenti che dipendano regolarmente dal dato. Anche dopo la stabilizzazione, l'esistenza di un flusso richiede una prova separata.

### 3. Does every local Lorentz transformation define a gauge direction?

I would first specify the phase space and the boundary conditions. A local Lorentz rotation preserves the metric, but that alone does not tell us whether it is a null direction. I would check that it preserves the allowed data and pair it with every admissible linearized solution. On shell, the pairing may reduce to a surface term. If the parameter has compact support in the interior, that term vanishes. At a corner, a nonzero integrable term may instead define a charge. In tetrad gravity even the choice of symplectic potential matters. I would also distinguish these rotations from the connection shifts removed in the first boundary reduction.

### 4. Quando il quoziente rappresenta davvero lo spazio delle soluzioni fisiche?

Partirei dai dati finali e identificherei le foglie del nucleo della forma ristretta. In un settore regolare cercherei sezioni locali trasverse alle orbite e controllerei gli stabilizzatori. Se il tipo di orbita cambia, il quoziente può avere strati diversi. Poi confronterei questo quoziente con le soluzioni globali modulo gauge. La mappa naturale restringe una soluzione alla sezione. Bisogna mostrare che ogni dato ammesso si estende e che due estensioni differiscono soltanto per gauge. Su una sezione non di Cauchy entrambe le proprietà richiedono una verifica. La regolarità geometrica del quoziente, da sola, non dimostra l'unicità dell'evoluzione.

## Collegamento con il mio lavoro

Nella riduzione multisimplettica con Leonid Ryvkin controllo quali osservabili e operazioni discendono al quoziente algebrico. In Palatini partirei dalle osservabili invarianti lungo le direzioni nulle effettive e verificherei se la loro parentesi è indipendente dai rappresentanti. È un trasferimento di metodo. [Miti–Ryvkin, lemma 4.5 e corollario 4.15](https://arxiv.org/pdf/2506.00234#page=20)

Per Klein–Gordon reale su uno spazio-tempo globalmente iperbolico senza bordo, scelgo $P=\partial_t^2+A$ nel modello ultrastatico, $E=G_{\rm ret}-G_{\rm adv}$ e dati a supporto spazialmente compatto. Con $n$ normale futura, per $Pu=0$ e $f$ test compatta l'identità di Green dà

$$
\sigma_\Sigma(u,Ef)
=\int_\Sigma (u\nabla_n Ef-Ef\nabla_n u)\,d\Sigma
=\int_M uf\,dV .
$$

Si integra la divergenza della corrente di $u$ e $G_{\rm ret}f$ fino a una superficie futura al supporto della sorgente, dove $Ef=G_{\rm ret}f$, poi si usa la conservazione. Il propagatore realizza così, con questa convenzione, la dualità tra la derivata dell'osservabile lineare e la forma sui dati. Per $F_f(\phi)=\int f\phi$ la parentesi nella convenzione $\{F_f,F_g\}=\sigma_\Sigma(Ef,Eg)$ vale $\int gEf$. L'identificazione usa l'esattezza della sequenza causale e l'unicità di Cauchy. [Bär, esempio 3.3, corollario 3.12 e teorema 3.22](https://arxiv.org/pdf/1310.0738#page=17) · [Khavkine, lemmi 2.4-2.5 e teorema 3.2](https://arxiv.org/pdf/1402.1282#page=47)

Il punto da portare a Napoli è il passaggio da una corrente locale a una dualità globale. Senza iperbolicità globale possono mancare propagatori canonici, estensione unica dei dati o controllo del flusso. Inoltre in gravità il sistema linearizzato ha gauge. Occorre controllare fissaggio, propagazione dei vincoli e indipendenza delle osservabili dalla scelta. Nel teorema 3.2 la parametrizzabilità globale dei vincoli e la riconoscibilità globale del gauge sono ipotesi sostanziali. La corrispondenza scalare è un controllo del metodo, non una soluzione del progetto.
