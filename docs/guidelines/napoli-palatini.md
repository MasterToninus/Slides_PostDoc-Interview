# Napoli Federico II · IPD-07-2026/DMA

*Hamiltonian analysis of the Einstein’s equations in General Relativity* · 17 dicembre 2026

[Riduzione BMR di Palatini](#riduzione-bmr-di-palatini) · [Rango sul grafico esteso](#il-rango-su-tutto-il-grafico-di-legendre) · [Osservabili e ideale per $n=4$](#6-osservabili-riducibili-e-banali-per-la-5-forma) · [Test della 5-forma](#test-di-orizzontalità-della-5-forma) · [Bando e contributo personale](#dal-bando-al-mio-contributo) · [Fibrato e forme geometriche](#palatini-in-breve) · [Tetrade e metrica](#tetrade-e-metrica) · [Trasgressione e nucleo](#trasgressione-e-calcolo-del-nucleo) · [Come ricavo la dinamica](#da-palatini-alle-equazioni-del-moto) · [Zampini, Blohmann e riduzione delle osservabili](napoli-zampini-blohmann.md) · [Convocazione](../selection-guidelines/2026-Napoli-info.md) · [Apertura in inglese](dicembre-2026.md) · [Commissione](../selection-guidelines/commissioni-colloqui-dicembre-2026.md)

## A. Sintesi di una pagina

**La domanda.** Quali dati su un'ipersuperficie rappresentano stati gravitazionali distinti? In assenza di una superficie di Cauchy globale, anche una risposta completa sui dati lascia da stabilire quali soluzioni globali rappresentino.

**Il bando.** Il progetto cerca una descrizione hamiltoniana covariante della gravità su spazi-tempi non globalmente iperbolici. Parte da Yang–Mills sui fibrati di jet e dalla formulazione di Palatini. I tre obiettivi sono i seguenti. [Testo ufficiale, pp. 2-3](https://www.unina.it/documents/d/guest/IR_MA_IPD_2026_07_bando#page=2)

1. Analizzare globalmente, su varietà di Hilbert, l'algoritmo presimplettico di Palatini.
2. Caratterizzare geometricamente le simmetrie di gauge tramite il nucleo della forma presimplettica, valutando una descrizione tramite diffeomorfismi del bordo e individuando il settore di Lorentz.
3. Studiare la geometria dello spazio dei campi modulo gauge.

**Il punto di partenza dimostrato.** In quattro dimensioni Canepa, Cattaneo e Schiavina (CCS) distinguono due passaggi. Nei dati grezzi al bordo si eliminano variazioni della connessione invisibili alla forma. Nello spazio simplettico così ottenuto si impongono i vincoli di prima classe e si riduce la loro superficie lungo le direzioni caratteristiche. Il teorema richiede metrica indotta non degenere, quindi ammette un bordo spaziale o temporale. Non stabilisce che il quoziente sia una varietà di Hilbert né che ogni dato ammesso determini una soluzione globale. [CCS, §§ 2.2, 4 e 5](https://arxiv.org/pdf/2001.11004#page=6)

**L'interpretazione più vicina al bando.** Ciaglia e coautori annullano il termine quadratico nei momenti e poi vincolano i momenti alla tetrade. Questa seconda operazione cambia le variazioni ammesse. La teoria topologica libera imporrebbe curvatura nulla, mentre Palatini ammette soluzioni di vuoto con curvatura di Weyl non nulla. Il riscontro è testuale e matematico, ma il bando non cita il lavoro. [§§ 2.2-2.3, eq. (28)-(38)](https://arxiv.org/pdf/2311.15714#page=9)

**La difficoltà globale.** L'azione e le equazioni locali non richiedono un teorema di Cauchy. Per identificare dati e soluzioni servono invece esistenza, unicità modulo gauge, controllo del flusso e regolarità della restrizione. Per Peierls servono anche inversi causali del problema linearizzato opportunamente fissato. Il bando lascia aperti lo spazio-tempo modello, le condizioni al contorno e gli spazi funzionali.

**Due esempi per domande diverse.** Per capire quali trasformazioni di Lorentz eliminare, partirei dal termine di superficie qui sotto. Per studiare il flusso tra due sezioni, userei prima Klein–Gordon su una striscia piatta con condizioni di Dirichlet omogenee. La propagazione dei vincoli in gravità richiede un’analisi propria.

## Dal bando al mio contributo

**Il nesso più diretto è tra gli obiettivi 2 e 3.** Individuare le direzioni di gauge stabilisce quali variazioni di un dato si vogliono identificare. Il lavoro con Casey Blacker e Leonid Ryvkin suggerisce la domanda successiva. Quali osservabili distinguono le classi e quali operazioni tra osservabili restano ben definite? Una funzione costante lungo il gauge è un primo candidato. Per costruire una parentesi su una classe di funzioni serve un controllo ulteriore.

### Quale progetto?

Il [bando IPD-07-2026/DMA, pp. 2–3](https://www.unina.it/documents/d/guest/IR_MA_IPD_2026_07_bando#page=2) indica Davide Franco come responsabile. L’antecedente scientifico più vicino che ho identificato è [Ciaglia, Di Cosmo, Ibort, Marmo, Schiavone e Zampini, parte III](https://arxiv.org/pdf/2311.15714#page=10). La corrispondenza si vede nella sequenza delle costruzioni. Il bando non rinvia esplicitamente all’articolo.

| Obiettivo del bando | Fin dove arriva la parte III | Primo controllo che proporrei |
| --- | --- | --- |
| 1. Algoritmo presimplettico su varietà di Hilbert | [§2.2 e inizio del §2.3](https://arxiv.org/pdf/2311.15714#page=10). Gli autori rinviano la scelta analitica dello spazio delle tetradi. Vincolano il momento del limite topologico di Yang–Mills e trattano formalmente i dati estesi. | Scegliere una sezione $\Sigma$, spazi di Sobolev e condizioni al bordo. Per la versione con tangenza stretta, verificare $dH_x\in\Omega_x^\flat(T_x M_r)$ come covettore sullo spazio di partenza. Per forme deboli il solo annullamento sul nucleo può essere insufficiente. Verificare regolarità di ogni stadio e dipendenza liscia delle soluzioni tangenti. [Esempio e ipotesi analitiche](https://arxiv.org/pdf/1306.5854#page=5), riserva 2. |
| 2. Gauge, Lorentz e possibili diffeomorfismi del bordo | [§2.3, (53)–(62)](https://arxiv.org/pdf/2311.15714#page=13). Il calcolo sul vincolo finale individua generatori interni e tangenziali. La relazione (59) è enunciata per campi a divergenza nulla su $\Sigma$. | Per ciascun generatore verificare che preservi vincoli, dominio e tracce. Calcolare poi la contrazione con **tutte** le variazioni ammesse. Va controllato anche il viceversa, ossia se i generatori così ottenuti esauriscono il nucleo. |
| 3. Geometria del quoziente | [§2.4](https://arxiv.org/pdf/2311.15714#page=15). Gli autori discutono anche una parentesi su $M_\infty$ ottenuta da un ampliamento simplettico. Congetturano l’esistenza della connessione piatta appropriata e il legame con la condizione di DeWitt. | Precisare quale spazio si sta riducendo. In un settore regolare studiare le foglie di $K=\ker\Omega_\infty$, la proiezione e la forma indotta. In parallelo individuare le funzioni ammissibili, i generatori proiettabili e l’ideale delle osservabili banali. La congettura di piattezza riguarda l’altra costruzione. |

**Quale spazio si quozienta?** Nel modello dell’articolo si restringe la forma sui dati estesi a $M_\infty$ tramite $i_\infty$, ottenendo $\Omega_\infty=i_\infty^*\Omega_{\rm ext}$. In [Canepa–Cattaneo–Schiavina](https://arxiv.org/pdf/2001.11004#page=6) i sei spostamenti della connessione a tetrade fissa compaiono già sui dati tangenziali grezzi. Sono due stadi diversi. Inoltre, fissate condizioni $\mathcal B$ e una mappa di restrizione ben definita, si può chiedere se

$$
r_\Sigma:\mathrm{Sol}_{\mathcal B}\longrightarrow M_\infty
$$

induca una corrispondenza tra le rispettive classi di gauge. Occorrono compatibilità delle azioni, estensione dei dati e unicità modulo gauge. L’assenza di una superficie di Cauchy globale impedisce di dare questi ultimi due punti per acquisiti. Anche l’identificazione tra foglie connesse e orbite dell’intero gruppo va verificata.

### Un primo calcolo per il colloquio

Con la convenzione $\Omega_\Sigma=\delta\alpha_\Sigma$ del dossier, il potenziale tetradico non corretto e un parametro di Lorentz fissato $\lambda$, sulle soluzioni e per variazioni linearizzate ammesse si ha, nella normalizzazione qui adottata,

$$
\delta_\lambda g=0,\qquad
\Omega_\Sigma(\delta,\delta_\lambda)
=-\int_{\partial\Sigma}\lambda^{IJ}\,\delta B_{IJ}.
$$

È il [test di superficie di Oliveri e Speziale, (VI.23)–(VI.28)](https://arxiv.org/pdf/1912.01016#page=28). Qui $\Sigma$ può essere una faccia del bordo dello spaziotempo e $\partial\Sigma$ il suo spigolo. Se $\lambda$ si annulla allo spigolo, il termine sparisce. Se la traccia può variare, bisogna valutare l’integrale. Basta una variazione ammessa con accoppiamento non nullo per escludere la direzione dal nucleo di questa forma. Cambiando potenziale può cambiare il risultato. Prima di trasferire il test a $M_\infty$ occorre confrontare le due forme e i domini. Il calcolo è un esempio per l’obiettivo 2, non la classificazione del gauge del progetto.

### Che cosa trasferire dalla riduzione multisimplettica?

1. **Dalla corrente alla funzione.** Controllare che $Q_j[\phi]=\int_\Sigma j[\phi]$ sia definita e dipenda solo dai dati scelti. Per un cambiamento $j\mapsto j+d\beta$ la differenza è $\int_{\partial\Sigma}\beta$. L’esattezza locale da sola non determina la classe ridotta.
2. **Dalla funzione alla classe.** Verificare $dQ_j(K)=0$ sulle direzioni nulle effettive e l’invarianza sotto eventuali componenti disconnesse. Per una forma debole verificare anche che la funzione ammetta un generatore hamiltoniano nel dominio scelto.
3. **Dalle classi alla parentesi.** Individuare generatori proiettabili e controllare che le modifiche banali formino un ideale tra le osservabili riducibili. In [Blacker–Miti–Ryvkin, §3.5, teorema 3.40](https://arxiv.org/pdf/2206.03137#page=21) il confronto regolare dà un morfismo stretto e iniettivo di algebre $L_\infty$ verso le osservabili del quoziente. Non garantisce che ogni osservabile del quoziente si sollevi. [Miti–Ryvkin, lemma 4.5 e corollario 4.15](https://arxiv.org/pdf/2506.00234#page=20) formalizzano la riduzione delle operazioni. Applicare questo schema ai funzionali di Palatini richiede verifiche analitiche e geometriche proprie.

[Bernardy, §4](https://arxiv.org/pdf/2505.09492#page=18) pone esplicitamente il confronto fra riduzione dei campi e delle osservabili. [Blohmann, teoremi 4.1–4.2](https://arxiv.org/pdf/2103.07670#page=25) fornisce correnti di riferimento per i diffeomorfismi nella formulazione metrica. Il settore interno di Lorentz è invisibile alla metrica. Terrei questo confronto per le domande sulle simmetrie di spaziotempo. [Risposta in inglese e approfondimenti](napoli-zampini-blohmann.md#risposta-breve-in-inglese).

## Riduzione BMR di Palatini

[Dati e gruppo](#1-ambiente-vincolo-e-gruppo) · [Ideale](#2-quali-osservabili-sono-banali) · [Esempio](#3-una-parentesi-in-cui-si-vede-il-quoziente) · [Progetto di Napoli](#4-come-cambia-la-scelta-per-il-progetto-di-napoli) · [5-forma](#5-che-cosa-diventa-bmr-prima-della-trasgressione)

**Scelta per il colloquio.** Partirei dalla legge di Gauss di Lorentz sui dati di una sezione. Si può scrivere il vincolo, indicare un elemento dell’ideale e vedere il suo effetto su una parentesi già calcolata in letteratura. È una **riduzione parziale**, dopo la trasgressione. Nei punti 4–6 distinguo questa scelta dalla riduzione covariante delle 3-forme e dalla riduzione di tutti i vincoli del progetto di Napoli.

Solo in questa sezione $X$ indica lo spaziotempo, $M$ l’ambiente di Blacker–Miti–Ryvkin (BMR), $P\to X$ il fibrato principale di Lorentz. Fisso $\Sigma^3$ compatta, orientata, senza bordo e con metrica indotta non degenere. Uso la costruzione di [Canepa–Cattaneo–Schiavina (CCS), §§2.2 e 4](https://arxiv.org/pdf/2001.11004#page=6) e la notazione del dossier per $B_{IJ}=\tfrac12\epsilon_{IJKL}e^K\wedge e^L$. Qui $e$ e $\omega$ sono già ristretti a $\Sigma$.

### 1. Ambiente, vincolo e gruppo

| Dato BMR | Scelta per il settore di Lorentz |
| --- | --- |
| $M$ | Spazio di fase geometrico $\mathcal F^\partial_{\rm PC}$ di CCS. I punti sono $(e,[\omega]_e)$, con $e:T\Sigma\hookrightarrow V\vert_\Sigma$ e $\omega\sim_e\omega+v$ se $e\wedge v=0$. |
| $\Omega$ | La 2-forma $\Omega_{\rm geom}$ che sui dati grezzi si tira indietro a $\delta\int_\Sigma B_{IJ}\wedge\delta\omega^{IJ}$. La riduzione BMR qui ha $n=1$. |
| $G$ | $\mathcal G_{\rm L}=\Gamma(\Sigma,\operatorname{Ad}P_\Sigma)_0$, componente dell’identità del gruppo di gauge verticale di $P_\Sigma=P\vert_\Sigma$. In una trivializzazione globale è $C^\infty(\Sigma,SO(1,3))_0$. |
| $\mathfrak g$ | $\Gamma(\Sigma,\operatorname{ad}P_\Sigma)$, parametri infinitesimi locali di Lorentz. |
| $N$ | $N_{\rm L}=\{(e,[\omega]_e)\in M:D_\omega B(e)=0\}$, livello zero del momento di Lorentz. |
| $N/G$ | Dati che soddisfano la legge di Gauss modulo rotazioni e boost locali connessi all’identità. Restano da trattare le deformazioni tangenziali e trasverse. |

Il primo quoziente di CCS ha già eliminato le sei traslazioni della connessione a tetrade fissa. Il gruppo della tabella agisce anche sulla tetrade. In un riferimento locale l’azione è

$$
g\cdot(e,[\omega]_e)=
\bigl(ge,[\,g\omega g^{-1}-(dg)g^{-1}\,]_{ge}\bigr).
$$

Il vincolo $D_\omega B=0$ equivale alla condizione invariante $e\wedge D_\omega e=0$ di CCS, mediante la dualità interna. È ben definito sulla classe della connessione. Per scrivere $D_\omega e=0$ su $\Sigma$ serve anche il rappresentante selezionato dal vincolo strutturale. La tetrade tangenziale ha rango tre. [CCS, (16)–(17), teorema 17 e (20a)](https://arxiv.org/pdf/2001.11004#page=11).

**Momento e segni.** Nel resto del dossier $\delta_\lambda=(\lambda e,-D_\omega\lambda)$ deriva da $\exp(t\lambda)$. Per l’azione sinistra [BMR, Notation and conventions, p. 5](https://arxiv.org/pdf/2206.03137#page=5) usano $\exp(-t\lambda)$. Quindi $\rho_\lambda=-\delta_\lambda$, modulo le traslazioni già eliminate. Con $\Omega_\Sigma=\delta\alpha_\Sigma$ e $\lambda$ indipendente dai campi, la componente del momento nella convenzione BMR è

$$
J_\lambda=\alpha_\Sigma(\rho_\lambda)
=\int_\Sigma B_{IJ}\wedge D_\omega\lambda^{IJ}
=-\int_\Sigma \lambda^{IJ}D_\omega B_{IJ},
\qquad \iota_{\rho_\lambda}\Omega_{\rm geom}=-\delta J_\lambda .
$$

Qui il potenziale è valutato sui dati grezzi lungo il sollevamento naturale di $\rho_\lambda$. L’ultima espressione dà il funzionale sulle classi. La formula usa l’invarianza del potenziale e $\partial\Sigma=\varnothing$. A meno del segno e della normalizzazione del parametro, si tratta del vincolo $L_c$ di CCS. Identificare $N_{\rm L}=J^{-1}(0)$ significa imporre $J_\lambda=0$ **per ogni** $\lambda$. [BMR, lemma 2.15](https://arxiv.org/pdf/2206.03137#page=10) · [CCS, (20a)–(22)](https://arxiv.org/pdf/2001.11004#page=12).

### 2. Quali osservabili sono banali?

Si parte dalle coppie hamiltoniane $(U,F)$ su $M$, con $\iota_U\Omega_{\rm geom}=-\delta F$. Per una forma debole si devono scegliere funzionali ammissibili per i quali esista un tale campo regolare. Scrivo

$$
\mathcal D_{\rm L}=\operatorname{span}_{C^\infty(M)}
\{\rho_\lambda:\lambda\in\mathfrak g\},
\qquad
\mathcal V_{\rm L}=\mathcal D_{\rm L}+\mathfrak X_0(N_{\rm L}),
$$

dove $\mathfrak X_0(N_{\rm L})$ è lo spazio dei campi su $M$ che si annullano sul vincolo. Questa è la formulazione per moduli di [BMR, definizioni 3.14, 3.18 e 3.21](https://arxiv.org/pdf/2206.03137#page=14). In dimensione infinita l’identificazione con tutti i campi verticali lisci può richiedere un’estensione del modulo. La sola appartenenza puntuale allo spazio tangente all’orbita non risolve tale questione.

Nel settore regolare la sottalgebra $\mathcal A_{\rm red}$ delle coppie **riducibili** richiede tre controlli, per ogni $\lambda$,

$$
U\vert_{N_{\rm L}}\in\mathfrak X(N_{\rm L}),\qquad
[U,\rho_\lambda]\in\mathcal V_{\rm L},\qquad
(\rho_\lambda F)\vert_{N_{\rm L}}=0.
$$

Il primo conserva il vincolo, il secondo consente di proiettare il generatore, il terzo esprime l’invarianza infinitesimale della funzione sul vincolo. L’orizzontalità di una 0-forma è automatica. Fra queste coppie l’**ideale delle osservabili banali** è

$$
\boxed{\displaystyle
I^0_{\rm BMR}(N_{\rm L})=
\{(U,F)\in\mathcal A_{\rm red}:
 F\vert_{N_{\rm L}}=0,\quad U\in\mathcal V_{\rm L}\}.}
$$

Due coppie riducibili danno la stessa classe quando le funzioni coincidono su $N_{\rm L}$ e i campi differiscono, lungo il vincolo, per una direzione di Lorentz nel senso del modulo precedente. La parentesi si calcola sui rappresentanti e se ne prende la classe,

$$
\big\{[(U,F)],[(W,H)]\big\}_{\rm red}=
\big[([U,W],\Omega_{\rm geom}(U,W))\big]
\ \in\ \mathcal A_{\rm red}/I^0_{\rm BMR}(N_{\rm L}).
$$

**Tre ideali da distinguere.** $I_J$ è l’ideale associativo generato dalle componenti $J_\lambda$, $I_N$ comprende tutte le funzioni che si annullano su $N_{\rm L}$, mentre $I^0_{\rm BMR}$ è un ideale di coppie riducibili. Ogni $(\rho_\lambda,J_\lambda)$ è l’esempio fondamentale di coppia banale. Per un coefficiente ammissibile $a$ con campo $U_a$, il generatore di $aJ_\lambda$ è $a\rho_\lambda+J_\lambda U_a$, quindi sul vincolo resta $a\rho_\lambda$. Questo spiega il ruolo delle combinazioni dei vincoli. Per identificare ogni funzione nulla con una tale combinazione servirebbe un risultato di generazione dell’ideale. [BMR, (4.1), definizione 4.6 e teorema 4.7](https://arxiv.org/pdf/2206.03137#page=23).

Se si dimostra che $\ker(i^*\Omega_{\rm geom})$ è esattamente il modulo verticale lungo $i:N_{\rm L}\hookrightarrow M$, per una coppia riducibile con $i^*F=0$ la verticalità segue da $\iota_{U\vert_{N_{\rm L}}}i^*\Omega_{\rm geom}=-\delta(i^*F)=0$. Questo è il controllo che permette di semplificare l’ideale nel caso regolare. Il [teorema 4.17 di BMR](https://arxiv.org/pdf/2206.03137#page=29) dà il confronto con Marsden–Weinstein nel caso simplettico regolare delle sue ipotesi. Sullo spazio di campi restano da stabilire regolarità, proprietà dell’azione, classe dei funzionali e chiusura delle operazioni.

### 3. Una parentesi in cui si vede il quoziente

Si possono usare direttamente i vincoli di [CCS, (20a–c), teorema 22 e osservazione 25](https://arxiv.org/pdf/2001.11004#page=12). $L_c$ genera Lorentz, $P_\xi$ le deformazioni tangenziali corrette tramite una connessione di riferimento $\omega_0$ e $H_\nu$ quelle trasverse. Qui $\nu$ indica il parametro scalare di integrazione. Considero solo la riduzione per $L_c$.

| Funzionale | Che cosa dicono le parentesi di CCS | Interpretazione per BMR |
| --- | --- | --- |
| $L_c$ | La parentesi con un altro $L$ è ancora un vincolo di Lorentz. | È nullo su $N_{\rm L}$ e il suo generatore è verticale. La coppia rappresenta zero. |
| $P_\xi$ | $\{L_c,P_\xi\}$ è ancora di tipo $L$. | Preserva il vincolo di Gauss e normalizza i generatori interni. È candidato a discendere e non si impone $P_\xi=0$ in questa fase. |
| $H_\nu$ | $\{L_c,H_\nu\}$ contiene anche termini di tipo $P$ e $H$. | L’invarianza sul solo $N_{\rm L}$ non segue da questa algebra. Occorre controllare il ruolo del complemento interno scelto e gli altri vincoli. |

Il passaggio utile al colloquio è l’equazione (21a). Nella notazione graduata di CCS, con parametro dispari $\xi$,

$$
\{P_\xi,P_\xi\}
=\tfrac12 P_{[\xi,\xi]}
-\tfrac12 L_{\iota_\xi\iota_\xi F_{\omega_0}} .
$$

Il termine di curvatura è un generatore di Lorentz con parametro fissato da $\xi,\omega_0$. Perciò è precisamente un termine del tipo eliminato dall’ideale. Con due campi ordinari si polarizza la formula come nell’osservazione 20 di CCS. A livello delle classi resta il generatore del commutatore, nella convenzione delle parentesi di CCS. Non occorre imporre $F_{\omega_0}=0$. Analogamente $P_\xi$ e $P_\xi+L_c$ rappresentano la stessa osservabile ridotta, per $c$ fissato. È un esempio di indipendenza dal rappresentante che usa le parentesi pubblicate. La realizzazione su varietà di Hilbert resta da verificare.

### 4. Come cambia la scelta per il progetto di Napoli?

**Tutti i vincoli di CCS.** Si può mantenere $M=\mathcal F^\partial_{\rm PC}$ e passare a $N=C=\{L_c=P_\xi=H_\nu=0\text{ per ogni }c,\xi,\nu\}$. In questo caso si vorrebbero eliminare anche i flussi di $P$ e $H$. Il candidato geometrico è la distribuzione caratteristica di $C$. Le parentesi (21) hanno coefficienti dipendenti dai campi. Non basta scrivere $G=\mathcal G_{\rm L}\rtimes\mathrm{Diff}(\Sigma)$, perché così mancano le deformazioni trasverse. Per usare BMR occorre esibire un’azione infinitesimale sull’ambiente tangente a $C$. Si può esaminare l’algebra di Lie di campi generata dagli hamiltoniani dei vincoli e verificare quanto del nucleo produca lungo $C$. Integrare tale algebra a un gruppo globale è un problema ulteriore.

**Dati estesi della parte III.** Nella notazione del [lavoro di Napoli, §§2.3–2.4](https://arxiv.org/pdf/2311.15714#page=12) la proposta corrispondente è

$$
M=M_{\rm ext},\qquad \Omega=\Omega^{\Sigma}_{\rm ext},\qquad
N=M_\infty,\qquad K=\ker(i_\infty^*\Omega).
$$

Qui $M_{\rm ext}$ indica lo spazio dei dati con ausiliari e moltiplicatori usato per avviare l’algoritmo. Si devono selezionare i generatori di Lorentz e quelli tangenziali ammessi dalle condizioni al bordo, controllarne il sollevamento a $M_{\rm ext}$ e confrontare il modulo ristretto con $K$. La relazione (59) ha un’ipotesi di divergenza nulla. Se il modulo coincide con le sezioni di $K$, si può usare come criterio operativo per una coppia riducibile

$$
F\vert_{M_\infty}=0,\qquad U\vert_{M_\infty}\in\Gamma(K).
$$

Il nucleo è una distribuzione, non identifica da solo un gruppo agente. Se si dispone dei generatori solo sui dati finali, la scelta alternativa $M=N=M_\infty$ con $\Omega_\infty$ studia una domanda diversa. Si perde l’informazione su quali funzioni si estendano all’ambiente. Nell’ideale di coppie rimangono $(U,0)$ con $U$ nel modulo di gauge scelto. La distinzione conta per forme degeneri, per cui lo stesso funzionale può avere generatori diversi.

**Se $\Sigma$ ha bordo.** Con il potenziale del dossier il momento per $\rho_\lambda=-\delta_\lambda$ acquista $+\int_{\partial\Sigma}\lambda^{IJ}B_{IJ}$. Come prima scelta si può restringere $G$ alla componente dell’identità delle trasformazioni uguali all’identità sul bordo, compatibili con le ulteriori condizioni sui dati. Un parametro libero allo spigolo può produrre una carica variabile anche quando $D_\omega B=0$. In quel caso non appartiene all’ideale la coppia costruita con quella carica. Una costante non nulla è anch’essa distinta da zero nell’ideale BMR. [Test di superficie e convenzione opposta per $\delta_\lambda$](napoli-zampini-blohmann.md#un-primo-test-in-palatini).

### 5. Che cosa diventa BMR prima della trasgressione?

**Risposta breve.** Per il sollevamento canonico delle trasformazioni locali di Lorentz il vincolo primario di Palatini è stabile e la 5-forma ristretta è invariante. **La 5-forma non è orizzontale, quindi non è riducibile nel senso della definizione 3.12 di BMR.** Il punto decisivo è che sul vincolo si può ancora variare la tetrade. Questa variazione cambia il momento della connessione e si accoppia con una trasformazione di gauge.

Il controllo seguente usa la formulazione tetradica del dossier, con tetrade invertibile, lagrangiana $B_{IJ}\wedge F_\omega^{IJ}$ e parametri di gauge indipendenti dai campi. I riferimenti forniscono il sollevamento, i vincoli e il criterio di riducibilità. La valutazione locale esplicita il test per queste convenzioni.

#### Quale gruppo agisce sui multimomenti?

Restano fissati il fibrato principale di Lorentz $P\to X$ e il fibrato associato $V$. Ora la base è tutto lo spaziotempo $X^4$. L’ambiente BMR e la sua proiezione sono

$$
Y=\mathrm{Iso}^+(TX,V)\times_X C(P),\qquad
M=Z=\Lambda^4_1T^*Y\xrightarrow{\ \pi_{ZY}\ }Y,\qquad
\Omega=-d_Z\Theta.
$$

Un punto $z\in Z_y$ è una 4-forma su $T_yY$ che si annulla inserendo due vettori verticali per $Y\to X$. Occorre distinguere tre azioni.

| Gruppo | Azione e ruolo |
| --- | --- |
| $\operatorname{Aut}_X(P)\simeq\Gamma(X,\operatorname{Ad}P)$ | Gruppo di gauge **locale** di Lorentz. Fissa ogni punto di $X$. Per la verifica infinitesimale basta la componente dell’identità, con algebra $\Gamma(X,\operatorname{ad}P)$. Si possono prendere parametri a supporto compatto in una carta. |
| $SO^+(1,3)$ costante in una trivializzazione | Sottogruppo del modello locale. Tralascia il termine con le derivate del parametro. Non descrive da solo il gauge locale del problema. |
| $\operatorname{Aut}(P)$ | Comprende anche gli automorfismi che coprono diffeomorfismi della base compatibili con il fibrato e le orientazioni scelte. Un diffeomorfismo di $X$ richiede un sollevamento per agire sui dati interni. Non si assume una decomposizione globale in prodotto semidiretto. |

Per il gauge verticale, in una trivializzazione scrivo $f_g:Y\to Y$ per

$$
(x,e,\omega)\longmapsto
(x,ge,\ g\omega g^{-1}-(d_Xg)g^{-1}).
$$

Già sul fibrato delle connessioni l’azione al punto $x$ usa il primo jet di $g$. **Sui multimomenti agisce lo stesso gruppo**, attraverso il sollevamento canonico degli automorfismi di $Y$,

$$
\widehat f_g(z_y)=(T_{f_g(y)} f_g^{-1})^*z_y,\qquad
\widehat f_g^*\Theta=\Theta,\qquad \widehat f_g^*\Omega=\Omega .
$$

È il sollevamento di [GIMMSY I, (4B.2)–(4B.3)](https://arxiv.org/pdf/physics/9801019#page=39) e [BMR, §4.4](https://arxiv.org/pdf/2206.03137#page=33). Per vedere che cosa succede ai momenti, scrivo $y'^A=f_g^A(x,y)$ e $\Theta=p_A^\mu dy^A\wedge d^3x_\mu+p\,d^4x$. Per base fissa, i coefficienti dell’identità $\widehat f_g^*\Theta=\Theta$ danno

$$
p'{}^\mu_A\,\frac{\partial f_g^A}{\partial y^B}=p^\mu_B,\qquad
p'=p-p'{}^\mu_A\,\partial_\mu f_g^A .
$$

La derivata $\partial_\mu$ è a $y$ fissato. I momenti con indice $\mu$ seguono l’azione duale sul verticale, mentre la coordinata affine $p$ compensa la dipendenza da $x$. Trasformare soltanto gli indici interni dei momenti trascurerebbe questo termine.

#### Quale vincolo primario?

Chiamo $C$ il luogo di [Vey, (36)–(37) e §2.4](https://arxiv.org/pdf/1404.3546#page=16) dove $p_e=0$ e $p_\omega=\Pi(e)$, con coordinata affine ancora libera. Chiamo $N_{\rm PC}\subset C$ l’immagine di Legendre estesa usata qui, dove anche la coordinata affine è fissata dalla lagrangiana. Per una lagrangiana affine nelle derivate è un grafico su $Y$. Il test sotto vale per **entrambi** i luoghi. Per $C$ basta usare le stesse variazioni tangenti al grafico in esso contenuto.

La trasformazione interna manda $B$ e $F_\omega$ nelle rispettive rappresentazioni duali e mantiene la loro contrazione. L’equivarianza della trasformazione di Legendre per una lagrangiana invariante è precisata in [GIMMSY I, proposizione 4.6](https://arxiv.org/pdf/physics/9801019#page=46). In particolare i campi fondamentali sono tangenti a $N_{\rm PC}$. Indico con $i:N_{\rm PC}\hookrightarrow Z$ l’inclusione e pongo $\Theta_N=i^*\Theta$, $\Omega_N=i^*\Omega$.

Con la convenzione di [BMR, p. 5](https://arxiv.org/pdf/2206.03137#page=5), il generatore $\rho_\lambda$ viene da $\exp(-t\lambda)$. Su $Y$ ha componenti

$$
\rho_\lambda e=-\lambda e,\qquad
\rho_\lambda\omega=D_\omega\lambda=d_X\lambda+[\omega,\lambda].
$$

Il suo sollevamento a $Z$ si denota con $\widehat\rho_\lambda$ e la restrizione al grafico con $\rho_\lambda^N$. Poiché il campo è verticale rispetto a $X$, la parte $p\,d^4x$ non contribuisce alla contrazione. Nella normalizzazione del dossier la 3-forma risultante è

$$
K_\lambda
=i^*(\iota_{\widehat\rho_\lambda}\Theta)
=\Pi(e)_{IJ}^{\mu\nu}(D_\nu\lambda)^{IJ}d^3x_\mu
=B_{IJ}(e)\wedge(D_\omega\lambda)^{IJ}.
$$

Qui $\Pi^{\mu\nu}$ è il coefficiente di $d\omega_\nu\wedge d^3x_\mu$ nella forma tautologica ristretta. La 3-forma momento di BMR ha segno opposto, $\mu_\lambda^N=-K_\lambda$, perché il loro potenziale soddisfa $\Omega=d\theta$ e qui $\theta=-\Theta$. Il segno di $K_\lambda$ è quello della contrazione con il generatore scelto.

#### Test di orizzontalità della 5-forma

Per [BMR, definizione 3.12](https://arxiv.org/pdf/2206.03137#page=14) servono **due** condizioni. L’invarianza $\mathcal L_{\rho_\lambda^N}\Omega_N=0$ segue dal sollevamento. Per l’orizzontalità, la formula di Cartan e $\mathcal L_{\widehat\rho_\lambda}\Theta=0$ danno

$$
\boxed{\displaystyle
\iota_{\rho_\lambda^N}\Omega_N
=i^*(\iota_{\widehat\rho_\lambda}\Omega)
=d_N K_\lambda
=d_N\bigl(B_{IJ}\wedge(D_\omega\lambda)^{IJ}\bigr).}
$$

Qui $d_N$ è il differenziale esterno **sull’intero grafico**, comprese le direzioni di campo. Una 3-forma $K_\lambda$ non nulla potrebbe essere chiusa. Per decidere serve quindi valutare la 4-forma $d_N K_\lambda$.

**Calcolo locale.** A base fissa una variazione $(u,a)=(\delta e,\delta\omega)$ sul grafico varia anche $p_\omega$ di $D\Pi_e[u]$ e la componente affine del valore prescritto dal grafico. La 3-forma $K_\lambda$ ha solo differenziali $dx^\mu$. Inserire un vettore verticale $W=(u,a)$ nel suo differenziale equivale a variare i coefficienti,

$$
\iota_W\iota_{\rho_\lambda^N}\Omega_N
=(\delta_u B_{IJ})\wedge(D_\omega\lambda)^{IJ}
+B_{IJ}\wedge[a,\lambda]^{IJ},
\qquad
\delta_u B_{IJ}=\epsilon_{IJKL}u^K\wedge e^L.
$$

Per esempio, scelgo nel punto $x_0$ un riferimento con $e^I=dx^I$, $\epsilon_{0123}=+1$, $\omega=0$. Sia $T_{12}$ una rotazione nel piano interno $1,2$ con componente $12$ unitaria. Prendo $\lambda=(x^1-x_0^1)T_{12}$ vicino a $x_0$, moltiplicabile per una funzione di taglio uguale a uno lì. Allora

$$
\lambda(x_0)=0,\qquad D_\omega\lambda(x_0)=T_{12}\,dx^1,\qquad
B_{12}=dx^0\wedge dx^3.
$$

Uso $W$ con $u=e$ e $a=0$, cioè la derivata del cammino $e_t=(1+t)e$ con i multimomenti aggiornati lungo il grafico. In particolare $\delta_u B=2B$. Il solo contributo della coppia indipendente $12$ è

$$
2\,dx^0\wedge dx^3\wedge dx^1\ne0 .
$$

Sommando sugli indici ordinati $12$ e $21$ i due contributi si sommano. Basta quindi valutare sui sollevamenti tangenti delle direzioni $0,3,1$ per ottenere un valore non nullo. Il parametro si annulla nel punto, ma la derivata agisce sulla connessione. **È la contrazione della 5-forma ristretta a fallire il test**, senza usare equazioni del moto o condizioni al bordo.

Anche se si limitano le trasformazioni a quelle costanti in questa carta, il secondo termine del test resta disponibile. Per esempio, con $\lambda=T_{32}$ costante, $u=0$ e $a=T_{13}\,dx^1$, il commutatore ha una componente $12$ non nulla e si ottiene ancora un multiplo di $dx^0\wedge dx^3\wedge dx^1$. In questo esempio $K_\lambda$ è zero nel punto con $\omega=0$, mentre il suo differenziale non lo è.

#### Quale riduzione BMR resta disponibile?

| Passaggio | Esito per Lorentz e $N_{\rm PC}$ |
| --- | --- |
| Tangenza dell’azione e invarianza della 5-forma | Sì. Sono le ipotesi geometriche usate nella costruzione algebrica dei [§§3.2–3.3 di BMR](https://arxiv.org/pdf/2206.03137#page=15). Si possono selezionare le coppie riducibili e formare l’ideale. |
| Discesa di $\Omega_N$ al quoziente | No. Anche se esistesse una proiezione regolare $\pi:N_{\rm PC}\to N_{\rm PC}/G$, una forma del tipo $\pi^*\bar\Omega$ annullerebbe ogni generatore verticale. Manca quindi un’ipotesi del [§3.5 e del teorema 3.40](https://arxiv.org/pdf/2206.03137#page=19). |
| Livello zero canonico $N_0$ di [BMR, teorema 4.21](https://arxiv.org/pdf/2206.03137#page=33) | Su $N_0$ tutte le contrazioni $\iota_{\widehat\rho_\lambda}\Theta$ si annullano per definizione. Per l’intero gauge locale si può imporre $\lambda(x)=0$ e scegliere liberamente $d_X\lambda(x)$. Il livello zero richiede quindi $p_\omega=0$, incompatibile con $\Pi(e)$ per una tetrade invertibile. |

La distinzione tra riduzione algebrica e geometrica vale già per il sottogruppo costante del modello locale. Per il gruppo di gauge completo, l’uso dei moduli di campi fondamentali e la regolarità di eventuali quozienti richiedono le cautele del punto 2. Il calcolo locale dell’ostruzione richiede soltanto i flussi dei generatori considerati.

**Conseguenza per l’ideale.** La coppia canonica $(\widehat\rho_\lambda,-\iota_{\widehat\rho_\lambda}\Theta)$ del primo esempio ha generatore verticale per l’azione, ma la sua 3-forma non si annulla lungo $N_{\rm PC}$. Non si può eliminarla dall’algebra delle correnti con la stessa motivazione usata per $L_c$ sui dati di Gauss. Il [test di invarianza della corrente](#la-corrente-di-lorentz-supera-il-test) mostra perché le componenti di Lorentz considerate restano fuori dalla sottalgebra riducibile.

Per le coppie riducibili con $d\alpha=-\iota_U\Omega$ l’ideale del modello covariante è allora, nel caso di vincolo regolare chiuso,

$$
\begin{aligned}
 I^0&=\{(U,\alpha)\text{ riducibile}:i^*\alpha=0,\
 U\in\mathfrak X_{\mathfrak g}(Z)+\mathfrak X_0(N_{\rm PC})\},
 &&\alpha\in\Omega^3(Z),\\
 I^{-r}&=\{\beta\in\Omega^{3-r}(Z):i^*\beta=0\},
 &&r=1,2,3 .
\end{aligned}
$$

Per un sottoinsieme singolare si torna agli ideali di annullamento delle [definizioni 3.3, 3.10 e 3.21 di BMR](https://arxiv.org/pdf/2206.03137#page=12). $i^*\alpha=0$ richiede l’annullamento su **tutti** i vettori tangenti al vincolo. La relazione $j_\lambda\simeq-d(B_{IJ}\lambda^{IJ})$ riguarda invece il pullback su soluzioni. Spiega perché una carica integrata possa sparire su una sezione chiusa anche se la corrente locale non è stata identificata con zero nell’ideale superiore.

#### Perché la legge di Gauss su una sezione dà un esito diverso?

Sia $s:X\to N_{\rm PC}$ il grafico dei dati di un campo e siano ora $B,\omega$ le forme su $X$ ottenute per pullback. Per la contrazione $K_\lambda$ della convenzione precedente,

$$
s^*K_\lambda
=B_{IJ}\wedge D_\omega\lambda^{IJ}
=d_X(B_{IJ}\lambda^{IJ})-(D_\omega B_{IJ})\lambda^{IJ}.
$$

Sul vincolo di Gauss tangenziale e per $\partial\Sigma=\varnothing$, l’integrale di questa espressione su $\Sigma$ è nullo. Con bordo rimane il termine di superficie, con il segno corrispondente a $\rho_\lambda=-\delta_\lambda$. Per il calcolo sulla forma presimplettica e le variazioni ammesse si veda [Oliveri–Speziale, (VI.23)–(VI.25)](https://arxiv.org/pdf/1912.01016#page=28). Qui si sono usati pullback, un vincolo differenziale e integrazione. Il test di basicità della 5-forma sul grafico primario precede tutte e tre le operazioni.

**Per il confronto con Bernardy.** La [domanda sulle osservabili ridotte](napoli-zampini-blohmann.md#dai-campi-alle-osservabili) resta sensata confrontando le correnti ammissibili con le cariche sui dati di Gauss. Il confronto non può partire da una 5-forma indotta sul quoziente di Lorentz del solo vincolo primario. Userei la parentesi dei due $P$ come controllo dopo la trasgressione e verificherei separatamente quali rappresentanti locali soddisfano i criteri BMR.

**Se chiedono perché fallisce la riduzione covariante.**

> The local Lorentz group acts by the canonical lift of its action on coframes and connections. The primary constraint is invariant, but the restricted five-form is not horizontal. A gauge parameter can vanish at a point and still change the connection through its derivative. Pair that direction with a variation of the coframe and the contraction need not vanish. The Gauss constraint enters later, when we pull the current back to a hypersurface and integrate it.

### 6. Osservabili riducibili e banali per la 5-forma

**Esempio da ricordare.** Sul grafico primario la coppia costruita con una 3-forma chiusa della metrica e generatore nullo può dare una classe non nulla. Una corrente canonica di Lorentz, invece, può fallire già il test di invarianza rispetto alle altre trasformazioni di Lorentz. È quindi essenziale distinguere tre esiti. Una coppia può restare fuori dalla sottalgebra riducibile, appartenere al suo ideale, oppure rappresentare una classe non nulla.

**Ambito.** In questo punto $M=Z=\Lambda^4_1T^*Y$, $\Omega=-d_Z\Theta$ e $N=N_{\rm PC}\simeq Y$ è il **grafico di Legendre esteso**, con coordinata affine fissata. $i:N\hookrightarrow Z$ è l’inclusione. Si usa il gauge interno locale completo con parametri $\lambda$ indipendenti dai campi. Non si dividono i diffeomorfismi. Le coordinate e gli esempi sono locali, prima delle equazioni del moto e dell’integrazione su $\Sigma$. Il luogo di Vey con coordinata affine libera e il modello dei dati di Gauss hanno spazi tangenti diversi.

#### Il test BMR su una singola coppia

In grado zero considero $(U,\alpha)$ **su tutto l’ambiente**, con $\alpha\in\Omega^3(Z)$ e $d_Z\alpha=-\iota_U\Omega$. Posto $\mathcal V=\mathfrak X_{\mathfrak g}(Z)+\mathfrak X_0(N)$, scrivo $\alpha_N=i^*\alpha$ e indico con $U_N$ la restrizione di un campo tangente. Il primo addendo di $\mathcal V$ è il modulo generato dai campi fondamentali, il secondo contiene i campi nulli sul grafico. Le [definizioni 3.12, 3.14, 3.18 e 3.21 di BMR](https://arxiv.org/pdf/2206.03137#page=14) danno i controlli seguenti.

| Esito | Condizioni |
| --- | --- |
| Riducibile | $U$ tangente a $N$, $[U,\widehat\rho_\lambda]\in\mathcal V$, $\iota_{\rho_\lambda^N}\alpha_N=0$ e $\mathcal L_{\rho_\lambda^N}\alpha_N=0$ per ogni $\lambda$. |
| Banale nell’ideale $I^0$ | La coppia è riducibile, $U\in\mathcal V$ e $\alpha_N=0$. |
| Stessa classe | La differenza delle due coppie riducibili soddisfa la riga precedente. |

La chiusura di questa sottalgebra e la proprietà di ideale usano l’invarianza di $\Omega$ lungo $N$, come nei [lemmi 3.20 e 3.22](https://arxiv.org/pdf/2206.03137#page=15). L’orizzontalità richiesta in tabella riguarda la **3-forma della singola coppia**. Il fallimento del [test sulla 5-forma](#test-di-orizzontalità-della-5-forma) impedisce di interpretare automaticamente il risultato come osservabili di una forma discesa su $N/G$.

#### Due esempi e un falso candidato

In una carta uso $\beta=dx^1\wedge dx^2$, $h=g_{00}=\eta_{IJ}e^I_0e^J_0$ e $c=p_{e^0_0}^{\,0}$, una componente del momento della tetrade. Le funzioni e forme di base sono tirate indietro a $Z$. Sul grafico $c=0$.

1. **Riducibile, classe non nulla.** Prendo $(0,d_Z(h\beta))$. La 3-forma è chiusa, il generatore è zero e la restrizione $d_N h\wedge\beta$ è basica perché la metrica è invariante per Lorentz. La restrizione non è identicamente nulla. Al coframe identità, per una variazione tangente con $\delta e^0_0=1$ e momenti adeguati al grafico, $\delta h=-2$. Sulla variazione e sui due vettori coordinati $1,2$ il valore della 3-forma è $-2$.
2. **Riducibile, classe zero.** Prendo $(0,d_Z(c\beta))$. Pur essendo una 3-forma non nulla su $Z$, il suo pullback è $d_N((i^*c)\beta)=0$. Il generatore è zero. La coppia appartiene all’ideale. In particolare $(0,d_Z((h+c)\beta))$ e $(0,d_Z(h\beta))$ danno la stessa classe.
3. **Si annulla sul vincolo ma non è riducibile.** Per $y^A=e^0_0$ prendo la corrente canonica $\alpha_A=\sum_\mu p_A^\mu d^3x_\mu$. Dalla forma tautologica segue $U=-\partial_{y^A}$ a momenti fissi nella convenzione qui adottata. Si ha $i^*\alpha_A=0$, ma variando questa componente della tetrade a $p_\omega$ fissato si viola $p_\omega=\Pi(e)$ già al coframe identità. Il generatore non è tangente. La coppia rimane fuori dalla sottalgebra, quindi anche dall’ideale. Per i sollevamenti canonici si veda [BMR, lemma 4.20](https://arxiv.org/pdf/2206.03137#page=33).

**Perché il primo esempio conta?** Le prime due 3-forme sono entrambe esatte. La prima rappresenta una classe non nulla nel quoziente per $I^0$, ma è il differenziale della classe della 2-forma basica $h\beta$. In coomologia rappresenta zero. Su una sezione chiusa anche l’integrale di una forma globalmente esatta scompare. Sono tre operazioni diverse. Il primo esempio riguarda una classe del complesso, senza pretendere di costruire una carica fisica non nulla.

#### La corrente di Lorentz supera il test?

Per $\alpha_\lambda=-\iota_{\widehat\rho_\lambda}\Theta$ il generatore $\widehat\rho_\lambda$ preserva il grafico e normalizza il modulo fondamentale. La restrizione $\alpha_{\lambda,N}=-B_{IJ}\wedge D_\omega\lambda^{IJ}$ è orizzontale rispetto al gauge interno perché contiene soltanto $dx^\mu$. Manca il controllo dell’invarianza a **parametro $\lambda$ fissato**.

Con le convenzioni di [BMR, pp. 5 e 10](https://arxiv.org/pdf/2206.03137#page=10), l’equivarianza della corrente canonica si legge

$$
\mathcal L_{\rho_\chi^N}\alpha_{\lambda,N}=\alpha_{[\chi,\lambda],N}.
$$

L’equivarianza dell’intera famiglia non dà l’invarianza di ogni componente. Per esempio al punto $x_0$ con $e^I=dx^I$ e $\omega=0$ prendo $\lambda=T_{12}$ costante nella carta e $\chi=(x^1-x_0^1)T_{23}$ vicino al punto. Il commutatore ha derivata proporzionale a $T_{13}\,dx^1$. Il termine $B_{13}\wedge dx^1$ è non nullo. Questa corrente **non è riducibile** per l’intero gruppo locale. Dire che viene eliminata dall’ideale confonderebbe il grafico primario con il livello zero di Gauss.

**Un generatore che muove la base.** Per un sollevamento canonico $\widetilde v$ con parte di base $\partial_0$, $\alpha_v=-\iota_{\widetilde v}\Theta$ dà $\iota_{\rho_\chi^N}i^*\alpha_v=\iota_{\widetilde v\vert_N}K_\chi$ quando il sollevamento è tangente. Si può usare nella carta una traslazione coordinata con riferimento interno fissato. Prendendo $\chi=(x^1-x_0^1)T_{12}$ nel riferimento precedente si ottiene un multiplo non nullo di $\iota_{\partial_0}(dx^0\wedge dx^3\wedge dx^1)$. Qui fallisce direttamente l’orizzontalità della corrente canonica.

#### Quanto spazio resta per un generatore non nullo?

Un controllo utile prima di cercare una correzione esatta della corrente è il seguente. Per una coppia riducibile $\alpha_N$ è basica, dunque anche $d_N\alpha_N$ lo è. La condizione hamiltoniana ristretta impone

$$
d_N\alpha_N=-\iota_{U_N}\Omega_N,\qquad
\boxed{\iota_{U_N}\iota_{\rho_\lambda^N}\Omega_N=0
\quad\text{per ogni }\lambda.}
$$

È un test sul **generatore**. Sostituire $\alpha$ con $\alpha+d_Z\gamma$ lascia invariato il test. Se il test fallisce, aggiungere una forma esatta mantenendo lo stesso generatore non risolve il problema.

**Calcolo di riferimento.** Nel riferimento normalizzato $e^I=dx^I$, $\omega_\mu^{IJ}=0$ nel punto, la parte di $d_N\Theta_N$ proveniente dal termine quadratico in $\omega$ è nulla. La formula in questo riferimento è

$$
\Omega_N=-d_N B_{IJ}\wedge d_N\omega^{IJ},\qquad
d_N\omega^{IJ}=d_N\omega_\nu^{IJ}\wedge dx^\nu .
$$

Le coordinate tangenti del grafico sono $4+16+24=44$. Lo [script di controllo](napoli-bmr-check.py) (Python 3, sola libreria standard) inserisce dapprima i generatori corrispondenti alle sei componenti di $\lambda(x)$ e alle ventiquattro di $d_X\lambda(x)$, poi un vettore incognito $U_N=(v,u,a)$. Calcola con frazioni esatte il rango del sistema che annulla tutti i coefficienti delle 3-forme risultanti. I parametri sono realizzabili con tagli locali. Non si tronca il gruppo alle sole trasformazioni costanti.

| Dati del parametro usati nel test | Rango complessivo | Direzioni non escluse nel punto |
| --- | --- | --- |
| Solo $d_X\lambda$, valore zero | 20 | Le 24 variazioni della connessione |
| Solo il valore, derivata zero | 28 | Le 16 variazioni di tetrade |
| Primo jet completo | 44 | Solo il vettore nullo |

#### Il rango su tutto il grafico di Legendre

**Esito della verifica analitica.** Nel modello del punto 6 il rango del test misto è 44 in ogni punto del grafico esteso. Per una coppia BMR riducibile questo forza $U_N=0$. L’argomento riguarda il generatore della coppia, non il valore della 3-forma. Una forma chiusa e basica può continuare a rappresentare una classe non nulla.

**Stato scientifico.** Questa è la verifica del calcolo del dossier, in attesa di revisione scientifica dell’autore. Le fonti forniscono il criterio BMR e le identità lineari sulle tetradi usate nei singoli passaggi. L’applicazione al grafico di Palatini con l’intero primo jet di Lorentz è una sintesi per il colloquio. Non attribuisco agli articoli citati una classificazione delle osservabili di Palatini.

**Ipotesi essenziali.** Fisso un punto arbitrario $z=(x,e,\omega)\in N\simeq Y$, con tetrade invertibile in dimensione quattro. I momenti e la coordinata affine sono funzioni delle configurazioni sul grafico. La lagrangiana e il sollevamento canonico sono quelli del punto 5. Uso parametri di gauge locali indipendenti dai campi. In una carta pongo

$$
s=\lambda(x),\qquad b=(D_\omega\lambda)_x.
$$

Posso prescrivere indipendentemente $s\in\mathfrak{so}(1,3)$ e $b\in T_x^*X\otimes\mathfrak{so}(1,3)$. Basta scegliere $(d_X\lambda)_x=b-[\omega_x,s]$ e moltiplicare il polinomio affine così ottenuto per una funzione uguale a uno vicino a $x$ e a supporto nella carta. La scelta del parametro avviene **prima** delle variazioni. Quando si varia $\omega$, $\lambda$ resta fissato. Le 30 componenti del primo jet sono dunque disponibili anche per parametri a supporto compatto nell’interno.

**Quale applicazione ha rango 44?** Posto $K_\lambda=B_{IJ}\wedge(D_\omega\lambda)^{IJ}$, si tratta dell’applicazione lineare

$$
\begin{aligned}
\mathcal T_z:T_zN &\longrightarrow
\operatorname{Hom}\bigl(J^1_x(\operatorname{ad}P),\Lambda^3 T_z^*N\bigr),\\
\mathcal T_z(W)(j_x^1\lambda)
&=\iota_W\iota_{\rho_\lambda^N}\Omega_N(z)
=\iota_W(d_NK_\lambda)_z .
\end{aligned}
$$

Si prende il **nucleo comune** delle contrazioni al variare del parametro. Il rango 44 riguarda $\mathcal T_z$, non una singola 4-forma $d_NK_\lambda$. Il differenziale $d_N$ include le variazioni di campo e usa al più il primo jet di $\lambda$, perché $d_X^2\lambda=0$.

Per una coppia riducibile, la tangenza e l’equazione hamiltoniana danno $d_N\alpha_N=-\iota_{U_N}\Omega_N$. Per ogni $\lambda$ si ha

$$
\iota_{\rho_\lambda^N}d_N\alpha_N
=\mathcal L_{\rho_\lambda^N}\alpha_N
-d_N\iota_{\rho_\lambda^N}\alpha_N=0 .
$$

Le due condizioni di [BMR, definizione 3.12 e lemma 3.13](https://arxiv.org/pdf/2206.03137#page=14) danno quindi $\mathcal T_z(U_N(z))=0$. Per questa implicazione bastano tangenza, equazione hamiltoniana e basicità della 3-forma. La condizione di normalizzazione del modulo rimane parte della definizione di coppia riducibile.

#### Controllo dei tre blocchi in un riferimento arbitrario

Scrivo $W=(v,u,a)$ nelle coordinate locali $(x,e,\omega)$ del grafico. La componente $v$ è la proiezione su $T_xX$. Per ogni vettore verticale $A=(0,w,c)$ vale la formula del [test sulla 5-forma](#test-di-orizzontalità-della-5-forma),

$$
\iota_A d_N K_\lambda
=\langle \delta_w B\wedge b\rangle+
\langle B\wedge[c,s]\rangle,\qquad
(\delta_w B)_{IJ}=\epsilon_{IJKL}w^K\wedge e^L.
$$

Le parentesi angolari contraggono gli indici interni. Il membro destro è una 3-forma semibasica rispetto a $N\to X$. Questa formula vale a $\omega$ arbitraria. La si usa prima su una variazione ausiliaria verticale e solo dopo su $W$, una volta controllato che $v=0$.

**1. Componente di base, 4 direzioni.** Scelgo $s=0$, con $b$ arbitrario. Uso come vettore ausiliario la dilatazione $E=(0,e,0)$, con la corrispondente variazione dei momenti sul grafico. Poiché $\delta_eB=2B$, per $W$ nel nucleo comune si ha

$$
0=\iota_W\iota_E d_NK_\lambda
=2\,\iota_v\langle B\wedge b\rangle .
$$

La prima uguaglianza usa l’anticommutazione delle contrazioni. Per una tetrade invertibile le sei componenti indipendenti di $B$ sono una base di $\Lambda^2T_x^*X$. Scegliendo una componente di $b$ alla volta si ottengono per combinazione lineare tutte le 3-forme su $T_xX$. L’unico vettore che le annulla tutte per contrazione è $v=0$.

**2. Variazione della tetrade, 16 direzioni.** Ora $W$ è verticale. Ancora con $s=0$ la condizione è

$$
\langle\delta_u B\wedge b\rangle=0\quad\text{per ogni }b.
$$

Per ciascuna coppia di indici interni, una 2-forma che ha prodotto esterno nullo con ogni 1-forma è zero. Dunque $\delta_u B=0$. La dualità interna è invertibile, quindi la condizione equivale a $u\wedge e=0$, con prodotto esterno in entrambi i fattori. Qui si applica direttamente [G. Canepa, *On the properties of coframes*, teorema 1, eq. (4)](https://arxiv.org/pdf/2410.17682#page=2). Con dimensione 4, codimensione 0 e una copia di $e$, la mappa di bidegrado iniziale $(1,1)$ è iniettiva perché $1+1\leq 4-1$. Segue $u=0$. A questo stadio le 24 variazioni della connessione sono ancora libere. Il rango per i parametri a valore nullo è quindi $4+16=20$.

**3. Variazione della connessione, 24 direzioni.** Resta $W=(0,0,a)$. Posso scegliere $s$ arbitrario con $b=0$ nel punto. Il controllo diventa

$$
\langle B\wedge[a,s]\rangle=0\quad\text{per ogni }s
\quad\Longleftrightarrow\quad [a,B]=0 .
$$

Nell’ultima espressione uso l’identificazione invariante tra algebra di Lorentz e duale. L’eventuale segno nella convenzione coaggiunta è irrilevante per l’annullamento. È lo stesso operatore lineare che compare nella variazione dell’equazione della connessione in quattro dimensioni,

$$
D_{\omega+a}B-D_\omega B=[a,B],\qquad
[a,B]_{IJ}=\epsilon_{IJKL}(a^K{}_M\wedge e^M)\wedge e^L .
$$

Posto $t^K=a^K{}_M\wedge e^M$, si ottiene $t\wedge e=0$. Questa volta la mappa di bidegrado iniziale $(2,1)$ è un isomorfismo, per $2+1=4-1$. Si vedano [Canepa, corollario 2](https://arxiv.org/pdf/2410.17682#page=2) e [Canepa–Cattaneo–Schiavina, lemma 8(1)](https://arxiv.org/pdf/2001.11004#page=9). Pertanto $t=0$. Il passaggio da $t=0$ ad $a=0$ è l’unicità della connessione metrica a torsione fissata, nella forma algebrica usata in [CCS, §2.1, eq. (2)](https://arxiv.org/pdf/2001.11004#page=5). In componenti $a_{IJ}=a_{IJK}e^K$, la compatibilità metrica rende $a_{IJK}$ antisimmetrico in $I,J$ e $t=0$ lo rende simmetrico in $J,K$. Le due simmetrie insieme lo annullano. Non si è imposto $D_\omega B=0$ al dato iniziale.

**Bilancio.** Sul grafico considerato si ottiene

$$
\ker\mathcal T_z=\{0\},\qquad
\operatorname{rank}\mathcal T_z=4+16+24=44,\qquad
U_N(z)=0 .
$$

Il punto $z$ era arbitrario. Le scelte di carta e di parametro possono cambiare da punto a punto. Non serve un riferimento in cui $\omega$ sia nulla su un aperto, né un’ipotesi di curvatura nulla. L’invarianza e la tangenza sotto il sollevamento canonico sono coerenti con [GIMMSY I, §4B e proposizione 4.6](https://arxiv.org/pdf/physics/9801019#page=46). Il calcolo a blocchi evita di dover trasportare la matrice normalizzata.

**Controllo indipendente.** Lo [script](napoli-bmr-check.py) confronta nel riferimento normalizzato tutte le 30 contrazioni costruite dalla 5-forma con i coefficienti ottenuti differenziando $K_\lambda$. Ripete il secondo calcolo con una tetrade non diagonale di determinante 6 e una connessione non nulla. In entrambi i casi ottiene rango 20 dai parametri a valore zero, rango 24 sulle direzioni di connessione rimanenti e rango complessivo 44. Si sommano i ranghi solo dopo aver ristretto il secondo blocco al nucleo del primo. In particolare il 28 della tabella precedente si riferisce ai soli parametri costanti nel riferimento normalizzato.

#### Conseguenze e limiti per le osservabili

In grado zero la condizione $U_N=0$ implica $d_N\alpha_N=0$. La restrizione $\alpha_N$ è anche basica. Viceversa ogni 3-forma chiusa basica $\gamma$ su $N$ ammette il rappresentante $(0,r^*\gamma)$ con $r:Z\to N$ la proiezione sul grafico sopra la stessa configurazione. Si ha $r\circ i=\mathrm{id}_N$. La differenza fra $(U,\alpha)$ e $(0,r^*\alpha_N)$ ha generatore nullo lungo $N$ e forma con pullback zero, quindi è nell’ideale della [definizione 3.21 di BMR](https://arxiv.org/pdf/2206.03137#page=16).

In questo modello il quoziente algebrico in grado zero si legge dunque come spazio delle **3-forme chiuse basiche sul grafico**. Non si quozienta ancora per le esatte. I rappresentanti a generatore nullo hanno parentesi binaria e superiori nulle. Resta il differenziale dei gradi negativi. Questa descrizione richiede solo l’annullamento sul grafico. Per studiare separatamente le estensioni di $U$ fuori da $N$ si possono consultare le formule (13)–(14) di [Forger–Salles, teorema 1](https://arxiv.org/pdf/1010.0337#page=5).

**Dove fermarsi.** La conclusione cambia se si lascia libera la coordinata affine di Vey. Su quel luogo più grande la contrazione $K_\lambda$ per il gauge interno non dipende dalla coordinata affine. Il vettore $\partial_p$ è quindi nel nucleo comune del test misto. Questo da solo non lo rende il generatore di una coppia riducibile. Con il solo gruppo di Lorentz costante manca il primo passo con $s=0$ e $b$ libero. Su $\Sigma$ la tetrade ha rango tre, e le mappe di prodotto esterno pertinenti sono diverse. Infine il controllo è fuori dalle equazioni del moto e riguarda il gauge interno. Non implica che le cariche sui dati di Gauss o sullo spazio delle soluzioni abbiano tutte parentesi nulle.

#### I gradi negativi

Per la [definizione 2.8 di BMR](https://arxiv.org/pdf/2206.03137#page=8) in gradi $-1,-2,-3$ ci sono rispettivamente 2-forme, 1-forme e funzioni. Qui si richiede solo che la restrizione sia basica. L’ideale consiste nelle forme con pullback zero, senza condizioni di chiusura.

| Grado | Rappresentante riducibile non banale | Rappresentante banale |
| --- | --- | --- |
| $-1$ | $h\,dx^1\wedge dx^2$ | $c\,dx^1\wedge dx^2$ |
| $-2$ | $h\,dx^1$ | $c\,dx^1$ |
| $-3$ | $h=g_{00}$ | $c=p_{e^0_0}^{\,0}$ |

Localmente, con il primo jet di gauge libero e in una componente fissata, le direzioni di gauge sul grafico comprendono tutte le variazioni di connessione a tetrade fissa e le rotazioni e i boost della tetrade. La mappa $q(x,e,\omega)=(x,e^*\eta)$ dà quindi le variabili naturali per le forme basiche. Ogni pullback di una forma del fibrato delle metriche fornisce un esempio. Questo descrive la riduzione per le sole simmetrie interne al livello considerato. Né la dinamica di Einstein né l’invarianza per diffeomorfismi sono state imposte.

**Per il colloquio.** La prima domanda su una corrente è se appartiene alla sottalgebra riducibile. Solo allora ha senso chiedere se è banale. Sul grafico esteso il test misto con tutti i primi jet di Lorentz forza $U_N=0$. Per ottenere generatori fisici e parentesi non nulle conviene riprendere il confronto sui [dati di Gauss](#3-una-parentesi-in-cui-si-vede-il-quoziente), dove sono cambiati sia il vincolo sia la forma.

### Risposta breve in inglese

> I would first reduce the internal Lorentz symmetry on a closed hypersurface. My ambient space consists of coframes and equivalence classes of connections, after removing the initial connection shifts. The constraint is the Gauss law, and the group is the identity component of the local Lorentz gauge group. A reducible Hamiltonian pair represents zero if its function vanishes on the Gauss surface and its generator is vertical there. In the bracket of two tangential generators, the curvature correction is precisely a Lorentz constraint. It drops out of this first quotient. The next question is whether the same cancellation can be traced back to the local currents.

## Palatini in breve

**A cosa serve?** Si può descrivere la gravità facendo variare indipendentemente il campo che misura le lunghezze e la connessione che definisce il trasporto parallelo. In questo modo le equazioni sono del primo ordine e si vede quali variabili giocano il ruolo di coordinate e momenti prima di scegliere un tempo. Nel settore di vuoto con tetrade invertibile si recupera la dinamica di Einstein. La formulazione rende accessibili anche i vincoli e le simmetrie che interessano il progetto di Napoli.

Il nome **Palatini** copre più scelte di variabili. Nella versione metrico-affine si usano una metrica $g$ e una connessione affine indipendente $\Gamma$ su $TM$. Nella versione **Palatini–Cartan** usata qui i campi sono una tetrade $e$ e una connessione di Lorentz $\omega$. Questa seconda scelta rende esplicita la simmetria interna di Lorentz. La formulazione metrica di [Blohmann](https://arxiv.org/abs/2103.07670) usa direttamente le metriche e i loro jet. Per confrontare i tre formalismi occorre tenere conto delle rispettive libertà di gauge. [CCS, §2.1](https://arxiv.org/pdf/2001.11004#page=4) · [Barbero et al. sul caso metrico-affine](https://arxiv.org/abs/2105.07053).

### Qual è il fibrato di configurazione?

Sia $M$ lo spaziotempo orientato di dimensione quattro. Si fissa un fibrato vettoriale interno orientato $V\to M$ di rango quattro, isomorfo a $TM$ e dotato di una metrica di Minkowski $\eta$ sulle fibre. Sia $P\to M$ il suo fibrato principale dei riferimenti ortonormali orientati, con gruppo $G=SO(1,3)$. Il dato fisso $\eta$ misura vettori interni. Per misurare vettori tangenti serve la tetrade.

$$
\boxed{Y=\mathrm{Iso}^{+}(TM,V)\times_M C(P)\longrightarrow M,\qquad
C(P)=J^1P/G.}
$$

Un punto della fibra $Y_x$ è una coppia $(e_x,\omega_x)$. Una configurazione sull’intero spaziotempo è una sezione $\phi=(e,\omega)\in\Gamma(M,Y)$.

- **Tetrade.** $e_x:T_xM\to V_x$ è un isomorfismo che preserva l’orientazione. La metrica risultante è $g_x(u,v)=\eta_x(e_xu,e_xv)$. Due tetradi collegate da una rotazione locale di Lorentz danno la stessa metrica. In coordinate ci sono 16 componenti $e^I_\mu$.
- **Connessione.** $C(P)$ è il [fibrato affine delle connessioni](https://gmcnet.webs.ull.es/sites/default/files/GMCnotes3.pdf#page=13), modellato su $T^*M\otimes\mathrm{ad}P$. In una trivializzazione $\omega^{IJ}_\mu=-\omega^{JI}_\mu$ ha $4\cdot6=24$ componenti. La differenza fra due connessioni è una 1-forma a valori nel fibrato aggiunto $\mathrm{ad}P$.
- **Conteggio.** La fibra di $Y$ ha dimensione $16+24=40$ prima di imporre equazioni, vincoli e gauge. Il prodotto fibrato accoppia due valori nello stesso punto $x$. I jet $J^1Y$ aggiungono $\partial_\nu e^I_\mu$ e $\partial_\nu\omega^{IJ}_\mu$. [Vey, §2.1](https://arxiv.org/pdf/1404.3546#page=13).

**Perché nel lavoro di Napoli compare anche il solo fibrato delle connessioni?** Il punto di partenza è Yang–Mills, con configurazione la connessione e multimomento indipendente. La [mappa di Palatini (34)–(35)](https://arxiv.org/pdf/2311.15714#page=11) sostituisce a quel momento una funzione della tetrade. L’azione così ristretta dipende da entrambi i campi. Nella presentazione diretta si parte subito da $Y$.

### Tetrade e metrica

**La tetrade converte un vettore tangente in quattro componenti interne.** Nel linguaggio di Palatini–Cartan il campo che qui chiamo tetrade è più precisamente il *coframe* o cotetrade

$$
e\in\Omega^1(M,V)=\Gamma(T^*M\otimes V),\qquad
e_x:T_xM\xrightarrow{\sim} V_x.
$$

Fissato un riferimento ortonormale locale $E_I$ di $V$, scrivo $e=e^I\otimes E_I$ con $e^I=e^I_\mu dx^\mu$. L’invertibilità dice che le quattro 1-forme $e^0,\ldots,e^3$ sono una base di $T_x^*M$ in ogni punto del dominio. I quattro campi vettoriali $E_I^{\rm tan}=e^{-1}(E_I)$ costituiscono il *frame* duale, anch’esso chiamato tetrade. Vale $e^I(E_J^{\rm tan})=\delta^I_J$. La formulazione a valori in $V$ permette di lavorare senza scegliere un riferimento globale.

**Recupero della metrica.** Per $u,v\in T_xM$ si misurano le loro immagini in $V_x$ con la forma bilineare interna $\eta$. Con segnatura $(-,+,+,+)$,

$$
\boxed{g_x(u,v)=\eta_x(e_xu,e_xv)},\qquad
g=\eta_{IJ}\,e^I\otimes e^J,\qquad
[g]=[e]^{\mathsf T}[\eta][e].
$$

Qui si usa il prodotto tensoriale. Il prodotto esterno $e^I\wedge e^J$ servirà invece a costruire il momento della connessione. Se $e_I^\mu$ sono i coefficienti del frame inverso, allora $g^{\mu\nu}=\eta^{IJ}e_I^\mu e_J^\nu$. Questo spiega il passaggio dalle 1-forme di coframe alla tetrade inversa del lavoro di Napoli. Il frame duale è ortonormale per $g$. Viceversa, da $g$ si può scegliere localmente un frame ortonormale e prenderne il duale. Una trasformazione locale $e\mapsto\Lambda e$ con $\Lambda^{\mathsf T}\eta\Lambda=\eta$ lascia invariata $g$. Le sei libertà di Lorentz spiegano la differenza tra le 16 componenti della cotetrade e le 10 della metrica. [Canepa–Cattaneo–Schiavina, §2.1, eq. (1)](https://arxiv.org/pdf/2001.11004#page=4).

**Esempio.** Su una carta $(t,x,y,z)$ poniamo $e^0=dt$ ed $(e^1,e^2,e^3)=a(t)(dx,dy,dz)$, con $a(t)>0$. Ne risulta

$$
g=-dt^2+a(t)^2(dx^2+dy^2+dz^2).
$$

Qui $dx^2$ abbrevia $dx\otimes dx$. Sulla sezione $i:\Sigma=\{t=t_0\}\hookrightarrow M$, $i^*e^0=0$ e le altre tre forme restano indipendenti. Il campo $\bar e=i^*e$ è un’iniezione $T\Sigma\to V|_\Sigma$. La metrica indotta è $h=i^*g=\bar e^*\eta$. Nell’esempio è positiva definita. In generale una sezione può essere nulla e avere $h$ degenere anche se $\bar e$ è iniettivo. L’esempio mostra come costruire la metrica senza assumere che un $a(t)$ arbitrario risolva le equazioni di Einstein.

### Quale struttura geometrica vive su quale spazio?

| Spazio | Forma in quattro dimensioni | Significato |
| --- | --- | --- |
| Fibrato $Y$ | I campi determinano una metrica su $M$ | La struttura canonica di fase si costruisce passando ai multimomenti |
| Multimomenti estesi $Z=\Lambda^4_1 T^*Y$ | 4-forma tautologica $\Theta$ e 5-forma multisimplettica $\Omega=-d\Theta$ | Descrizione covariante prima dei vincoli |
| Jet $J^1Y$ | 5-forma premultisimplettica $\Omega_L=-d\Theta_L$ | L’azione del primo ordine ha una trasformazione di Legendre singolare |
| Dati grezzi su $\Sigma^3$ | 1-forma $\alpha_\Sigma$ e 2-forma presimplettica $\delta\alpha_\Sigma$ | Le direzioni nulle richiedono una riduzione |
| Spazio di fase geometrico di CCS | 2-forma simplettica nel senso del lavoro | Occorre ancora imporre i vincoli e ridurre le loro direzioni caratteristiche |

**Sul lato covariante.** In meccanica la 1-forma tautologica su $T^*Q$ è $p_i\,dq^i$. Qui il ruolo del tempo è svolto da quattro coordinate di spaziotempo. L’indice $1$ in $\Lambda^4_1T^*Y$ indica le 4-forme che si annullano inserendo due vettori verticali rispetto a $Y\to M$. Se $y^A$ raccoglie i componenti di $e$ e $\omega$ e $d^3x_\mu=\iota_{\partial_\mu}d^4x$, si ha

$$
\Theta=p_A^\mu\,dy^A\wedge d^3x_\mu+p\,d^4x,\qquad
\Omega=dy^A\wedge dp_A^\mu\wedge d^3x_\mu-dp\wedge d^4x .
$$

La 5-forma è chiusa e $X\mapsto\iota_X\Omega$ è iniettiva. Nella terminologia delle osservabili è una struttura **4-plettica**. A un campo hamiltoniano corrisponde una 3-forma $\alpha$ con $\iota_X\Omega=-d\alpha$, quindi del grado adatto per l’integrazione su $\Sigma$. [Forme canoniche (15)–(17)](https://arxiv.org/pdf/2606.31070#page=8) · [BMR, §4.4](https://arxiv.org/pdf/2206.03137#page=33).

**Dove entra la singolarità?** Nella densità di Palatini $B_{IJ}(e)\wedge F^{IJ}(\omega)$ mancano le derivate di $e$ e le derivate di $\omega$ compaiono linearmente. Ne seguono $p_e=0$ e $p_\omega$ quadratico in $e$, a indici e densità fissati. La mappa di Legendre estesa $\widetilde{\mathbb F}L:J^1Y\to Z$ dimentica le velocità. Il pullback $\Omega_L=(\widetilde{\mathbb F}L)^*\Omega$ ha quindi nel nucleo le variazioni delle sole coordinate di derivata. La restrizione di $\Omega$ all’immagine della mappa è una questione distinta. Le equazioni covarianti si scrivono $(j^1\phi)^*(\iota_X\Omega_L)=0$ per ogni campo di prova verticale rispetto a $M$. [Vey, (36)–(37)](https://arxiv.org/pdf/1404.3546#page=16) · [Berra-Montiel et al., (70)–(76)](https://arxiv.org/pdf/2606.31070#page=21).

**Sulla sezione.** Nella variazione dell’azione compare la corrente potenziale $B_{IJ}\wedge\delta\omega^{IJ}$. Ha grado tre nello spaziotempo e grado uno nelle variazioni dei campi. Integrando su $\Sigma$ resta una 1-forma sui dati. Con la convenzione di [CCS, §2.2](https://arxiv.org/pdf/2001.11004#page=6),

$$
\alpha_\Sigma=\int_\Sigma B_{IJ}\wedge\delta\omega^{IJ},\qquad
\Omega_\Sigma(\delta_1,\delta_2)=
\int_\Sigma\left(
\delta_1 B_{IJ}\wedge\delta_2\omega^{IJ}
-\delta_2 B_{IJ}\wedge\delta_1\omega^{IJ}
\right).
$$

Qui $\delta$ differenzia rispetto ai campi. In questa formula si vede la coppia canonica **connessione spaziale e bivettore costruito dalla tetrade**. È l’analogo di $\int p\,\delta q$. La restrizione di $e$ a $T\Sigma$ è solo iniettiva. Sui dati grezzi le variazioni $(0,v)$ della connessione con $e\wedge v=0$ sono invisibili a $\Omega_\Sigma$. CCS quozientano queste direzioni prima di imporre i vincoli. L’[algoritmo di Napoli](https://arxiv.org/pdf/2311.15714#page=11) parte invece da dati estesi con variabili ausiliarie e moltiplicatori. I due nuclei iniziali vanno calcolati sui rispettivi spazi.

**Risposta breve in inglese**

> In four-dimensional Palatini–Cartan gravity the configuration bundle pairs an invertible coframe with a Lorentz connection over each spacetime point. The extended multiphase space carries a canonical multisymplectic five-form. The Legendre map is singular because the momentum conjugate to the connection is fixed by the coframe. On a hypersurface, the boundary term in the variation of the action gives a presymplectic two-form on the data. Its kernel and the constraints determine what has to be reduced.

## Trasgressione e calcolo del nucleo

**Sì, è una trasgressione.** Il grado passa da cinque a due perché si integra su una varietà di dimensione tre. Per ottenere la forma specifica di Palatini bisogna inoltre imporre la relazione tra multimomenti e tetrade. Vale la pena calcolare il nucleo due volte, prima sui multimomenti indipendenti e poi sui dati tangenziali $(\bar e,\bar\omega)$ di Palatini. La seconda operazione cambia sia le variabili sia le variazioni ammesse.

### 1. Integrare una 5-forma su una varietà tridimensionale

Fisso l’inclusione di un’ipersuperficie orientata $i:\Sigma^3\hookrightarrow M^4$ e considero per cominciare $\Sigma$ compatta senza bordo. Indico con $\pi:Z\to M$ la proiezione dello spazio dei multimomenti estesi e pongo

$$
\mathcal Z_\Sigma=\{\sigma:\Sigma\to Z\mid\pi\circ\sigma=i\},\qquad
\mathrm{ev}:\mathcal Z_\Sigma\times\Sigma\to Z,\quad
(\sigma,x)\mapsto\sigma(x).
$$

Un vettore tangente $U$ in $\sigma$ è una variazione lungo $\sigma$ verticale rispetto a $M$, perché l’inclusione è fissa. Per una $k$-forma $\beta$ su $Z$ definisco $\tau_\Sigma\beta=\int_\Sigma\mathrm{ev}^*\beta$, mettendo prima le variazioni e poi i vettori tangenti a $\Sigma$. In particolare

$$
\boxed{(\tau_\Sigma\Omega)_\sigma(U,W)
=\int_\Sigma\sigma^*(\iota_W\iota_U\Omega).}
$$

Si inseriscono due variazioni nella 5-forma. Restano tre posti, occupati dalle immagini tramite $T\sigma$ dei tre vettori tangenti a $\Sigma$. L’integrale è un numero bilineare e antisimmetrico in $U,W$. Il solo pullback $\sigma^*\Omega$ sarebbe identicamente nullo per ragioni di grado. [GIMMSY II, §5C, lemma 5.1](https://arxiv.org/pdf/math-ph/0411032#page=7) · [Vizman, proposizione 11](https://arxiv.org/pdf/1111.3889#page=8).

**Segno.** Con $\Omega=-d_Z\Theta$ e $\Sigma$ chiusa si ha $\tau_\Sigma\Omega=-\delta(\tau_\Sigma\Theta)$. Qui $\delta$ è il differenziale esterno sullo spazio delle sezioni. Nel dossier seguiamo CCS e usiamo $+\delta\alpha_\Sigma$ per la 2-forma sui dati di Palatini. Comparirà quindi un segno meno rispetto alla trasgressione di $\Omega$. Il nucleo è lo stesso con entrambi i segni.

### 2. Primo nucleo sui multimomenti indipendenti

In coordinate adattate a $\Sigma=\{x^0=0\}$, con $d^4x=dx^0\wedge d^3x$, il solo $d^3x_\mu$ che sopravvive al pullback è $d^3x_0=d^3x$. Il termine $p\,d^4x$ non contribuisce perché le variazioni sono verticali. Segue

$$
\tau_\Sigma\Theta=\int_\Sigma p_A^0\,\delta y^A\,d^3x,\qquad
\tau_\Sigma\Omega=\int_\Sigma\delta y^A\wedge\delta p_A^0\,d^3x.
$$

Testando contro variazioni arbitrarie di $y^A$ e di $p_A^0$ troviamo

$$
U\in\ker(\tau_\Sigma\Omega)
\quad\Longleftrightarrow\quad
U(y^A)=0,\quad U(p_A^0)=0.
$$

Sono libere le variazioni di $p$ e dei $p_A^i$ con $i=1,2,3$. Geometricamente è il nucleo di $TR_\Sigma$ per la proiezione $R_\Sigma:(y,p_A^\mu,p)\mapsto(y,p_A^0)$ in coordinate adattate. Il quoziente dà il cotangente istantaneo con momenti rappresentati da densità lisce. Qui si vede come una 5-forma multisimplettica possa produrre una 2-forma degenere. [GIMMSY II, (5D.4), proposizione 5.2 e corollario 5.3](https://arxiv.org/pdf/math-ph/0411032#page=8).

### 3. Passare ai dati di Palatini

Una sezione di $Y$ **lungo** $\Sigma$ conserva anche le componenti trasverse dei campi. I dati grezzi di CCS sono invece le forme tirate indietro a $\Sigma$, cioè $\bar e=i^*e$ e la connessione indotta $\bar\omega=i^*\omega$ sul fibrato ristretto. Indico il loro spazio con $\widetilde{\mathcal F}_\Sigma$. La distinzione evita di contare le componenti trasverse nel nucleo di CCS.

Per rendere esplicito il passaggio, considero i jet lungo $\Sigma$ provenienti da campi definiti su un collare. Uso due mappe su questi dati,

$$
\lambda_\Sigma(j^1\phi|_\Sigma)=
\widetilde{\mathbb F}L\circ j^1\phi\circ i,\qquad
r_\Sigma(j^1\phi|_\Sigma)=(\bar e,\bar\omega).
$$

La prima prende valori in $\mathcal Z_\Sigma$ e impone la relazione di Legendre. La seconda conserva i soli dati tangenziali. Il coefficiente di $\delta e$ nel potenziale è nullo e quello di $\delta\bar\omega^{IJ}$ è $\bar B_{IJ}=\tfrac12\epsilon_{IJKL}\bar e^K\wedge\bar e^L$. Con l’orientazione scelta e la normalizzazione dell’azione del dossier,

$$
\lambda_\Sigma^*(\tau_\Sigma\Theta)
=r_\Sigma^*\alpha_\Sigma,\qquad
\alpha_\Sigma=\int_\Sigma\bar B_{IJ}\wedge\delta\bar\omega^{IJ},
\qquad
r_\Sigma^*\Omega_\Sigma=-\lambda_\Sigma^*(\tau_\Sigma\Omega).
$$

L’ultima identità confronta le forme dopo averle riportate sullo stesso spazio. Equivalentemente, nel bicomplesso variazionale si integra la corrente presimplettica $\delta\bar B_{IJ}\wedge\delta\bar\omega^{IJ}$ di grado spaziale tre e grado nelle variazioni due. Per la formula del momento vedi [Vey, (36)–(37)](https://arxiv.org/pdf/1404.3546#page=16) e per il potenziale [CCS, §2.2](https://arxiv.org/pdf/2001.11004#page=6).

### 4. Calcolo del nucleo sui dati di Palatini

Ora ometto le barre. Nel seguito $e:T\Sigma\to V|_\Sigma$ ha rango tre. Tramite $\eta$ identifico $\mathfrak{so}(V,\eta)$ con $\Lambda^2V$. Scrivo $U=(u,v)$ e $W=(a,b)$ per due variazioni di $(e,\omega)$, dove $u,a$ sono 1-forme a valori in $V$ e $v,b$ sono 1-forme a valori in $\Lambda^2 V$. Poiché $\mathrm{D}B(e)[u]_{IJ}=\epsilon_{IJKL}u^K\wedge e^L$,

$$
\Omega_\Sigma(U,W)=\int_\Sigma
\epsilon_{IJKL}\left(
u^K\wedge e^L\wedge b^{IJ}
-a^K\wedge e^L\wedge v^{IJ}\right).
$$

Il calcolo è puntuale perché le variazioni di prova si possono scegliere con supporto arbitrariamente piccolo e la formula non contiene loro derivate. Il prodotto $\wedge$ nelle mappe seguenti è esterno sia sulle forme sia negli indici interni. L’accoppiamento interno tramite $\epsilon$ è non degenere.

1. Porre $a=0$ e lasciare libero $b$. L’annullamento per ogni $b$ richiede $e\wedge u=0$. La mappa $W_e^{(1,1)}:u\mapsto e\wedge u$ è iniettiva, dunque $u=0$.
2. Porre $b=0$ e lasciare libero $a$. L’annullamento per ogni $a$ richiede $e\wedge v=0$, ossia $e^{[I}\wedge v^{JK]}=0$. Viceversa queste condizioni annullano l’accoppiamento con ogni $W$.

$$
\boxed{\ker\Omega_\Sigma=
\{(0,v)\mid v\in\Omega^1(\Sigma,\Lambda^2 V|_\Sigma),\ e\wedge v=0\}.}
$$

In un punto la mappa $W_e^{(1,2)}$ va da $T^*\Sigma\otimes\Lambda^2 V$ a $\Lambda^2 T^*\Sigma\otimes\Lambda^3 V$. È suriettiva, quindi la dimensione del nucleo è $3\cdot6-3\cdot4=6$. Una sezione del nucleo dipende quindi da **sei funzioni locali**. Le proprietà delle due mappe sono il [lemma 9, punti 2 e 3, di CCS](https://arxiv.org/pdf/2001.11004#page=9). Per il calcolo in base adattata vedi anche [Cattaneo–Schiavina, lemma 4.2 e (4.12)–(4.13)](https://arxiv.org/pdf/1707.05351#page=11), tenendo conto del termine di Holst nel loro formalismo.

### 5. Come scrivere le sei direzioni in coordinate

Fissata una base tangente $t_1,t_2,t_3$ con cobase $\theta^a$, scelgo $E_a=e(t_a)$ e completo con un vettore interno $E_\perp$ trasverso. Basta che sia indipendente dagli $E_a$. Pongo $J_1=E_2\wedge E_3$, $J_2=E_3\wedge E_1$, $J_3=E_1\wedge E_2$. Ogni variazione si scrive

$$
v=\sum_{a,b=1}^3\theta^a\otimes
\left(S_{ab}J_b+K_{ab}\,E_\perp\wedge E_b\right).
$$

Nell’equazione $e\wedge v=0$ i termini contenenti $E_\perp$ impongono $K=0$ per l’iniettività di $W_e^{(1,1)}$ applicata alla 1-forma con coefficienti $K_{ab}E_b$. Per i termini restanti si usa $E_c\wedge J_b=\delta_{cb}E_1\wedge E_2\wedge E_3$. Resta $\sum_{a,b} S_{ab}\theta^b\wedge\theta^a=0$, ossia $S=S^{\mathsf T}$. Per esempio $\theta^1\otimes J_1$ è nel nucleo, così come $\theta^1\otimes J_2+\theta^2\otimes J_1$. Le tre componenti diagonali e le tre fuori diagonale danno le sei direzioni.

**Che cosa cambia sui vincoli?** Le traslazioni appena trovate tengono ferma la tetrade. Una rotazione interna di Lorentz agisce in generale anche su $e$. Il primo quoziente identifica $(e,\omega)$ e $(e,\omega+v)$ e dà la forma $\Omega_{\rm geom}$. Sulla superficie dei vincoli $C$ bisogna rifare il test usando solo variazioni in $TC$,

$$
\ker(\Omega_{\rm geom}|_C)_x=
T_xC\cap(T_xC)^{\perp_{\Omega_{\rm geom}}}.
$$

Nel caso coisotropo regolare resta l’ortogonale simplettico di $T_xC$. Per il ruolo dei generatori e le ipotesi sulla metrica indotta vedi [la riduzione in CCS](#che-cosa-viene-ridotto-in-ccs). Sullo spazio delle soluzioni si testano invece variazioni che risolvono le equazioni linearizzate e rispettano il bordo. Il calcolo algebrico sui dati grezzi da solo non identifica le simmetrie di gauge fisiche.

**Se $\partial\Sigma\ne\varnothing$.** La formula generale è $\delta\tau_\Sigma\beta=\tau_\Sigma d\beta+(-1)^{k-3}\tau_{\partial\Sigma}\beta$ con restrizione implicita al bordo. Per la forma tautologica $\Theta$ a inclusione fissa l’ultimo termine si annulla, perché $\Theta$ si annulla su due variazioni verticali. Questo fatto non esclude [cariche di Lorentz al bordo](napoli-zampini-blohmann.md#un-primo-test-in-palatini) quando si integrano per parti le variazioni di gauge o si cambia il potenziale. Per $\Sigma$ non compatta servono supporti o condizioni di decadimento. [Vizman, osservazione 12](https://arxiv.org/pdf/1111.3889#page=8) · [GIMMSY II, §5C, nota 1](https://arxiv.org/pdf/math-ph/0411032#page=8).

## Da Palatini alle equazioni del moto

**Che cosa scelgo come variabili?** Nel formalismo metrico la connessione di Levi-Civita è già determinata dalla metrica. Nel formalismo di Palatini si varia la connessione indipendentemente dal campo che descrive la metrica. Qui interessa la versione **Palatini–Cartan** in quattro dimensioni, nel vuoto, con $\Lambda=0$. La tetrade invertibile $e:TM\to V$ identifica ciascuno spazio tangente con uno spazio interno di Minkowski. La connessione $\omega$ su $V$ è di Lorentz. Così la compatibilità metrica è incorporata nella scelta di $\omega$, mentre la torsione nulla segue dalle equazioni. Una connessione affine generale nel formalismo metrico-affine richiede un’analisi distinta. [Canepa–Cattaneo–Schiavina, §2.1](https://arxiv.org/pdf/2001.11004#page=4)

### Prima via. Variare l’azione

Scrivo $g_{\mu\nu}=\eta_{IJ}e^I_\mu e^J_\nu$, $T^I=D_\omega e^I$ e $F^{IJ}=d\omega^{IJ}+\omega^I{}_K\wedge\omega^{KJ}$. Assorbo la costante gravitazionale nella normalizzazione e pongo

$$
B_{IJ}(e)=\tfrac12\epsilon_{IJKL}e^K\wedge e^L,\qquad
S[e,\omega]=\int_M B_{IJ}(e)\wedge F^{IJ}(\omega).
$$

Per trovare le equazioni interne bastano variazioni a supporto compatto. L’identità di Palatini $\delta F=D_\omega\delta\omega$ permette di integrare per parti. Tenendo anche il termine al bordo si riconosce il potenziale presimplettico nell’ultimo integrale.

$$
\delta S=\int_M\left[\delta B_{IJ}\wedge F^{IJ}
 -(D_\omega B_{IJ})\wedge\delta\omega^{IJ}\right]
 +\int_{\partial M}B_{IJ}\wedge\delta\omega^{IJ}.
$$

| Variabile che si varia | Equazione | Come la uso |
| --- | --- | --- |
| $\omega$ a $e$ fissata | $D_\omega B_{IJ}=0$ | Con tetrade invertibile nel volume equivale a $T^I=0$. Risolvo per $\omega=\omega(e)$, la connessione di Levi-Civita in questa tetrade. |
| $e$ a $\omega$ fissata | $\epsilon_{IJKL}e^J\wedge F^{KL}=0$ | Sostituisco $\omega(e)$ e ottengo $G_{\mu\nu}(g)=0$. Nel vuoto in quattro dimensioni equivale a $\mathrm{Ric}(g)=0$. |

**Dove sono le derivate seconde?** La prima equazione determina la connessione a partire da $e$ e dalle sue derivate prime. La seconda contiene $d\omega$. Sostituendo la connessione compaiono le derivate seconde del campo metrico. È così che un sistema del primo ordine in due campi restituisce la dinamica di Einstein. In particolare la curvatura di Weyl può essere diversa da zero. Se si variasse invece $B$ liberamente nell’azione topologica, risulterebbe $F=0$. In Palatini $B$ varia solo attraverso $e$. [Equazioni (1)–(5) di CCS](https://arxiv.org/pdf/2001.11004#page=5) e [mappa di Palatini, (34)–(35)](https://arxiv.org/pdf/2311.15714#page=11).

### Seconda via. Separare vincoli ed evoluzione su un collare

Vicino a una sezione $\Sigma$ scelgo una coordinata trasversa $s$. Le componenti di una soluzione a $s$ fissato sono dati sulla sezione. Le equazioni senza derivate trasverse impongono condizioni sui dati. Le altre determinano le derivate trasverse nei limiti consentiti dal gauge. Per esempio $F_{sk}=\partial_s\omega_k-D_k\omega_s$ contiene la velocità della connessione spaziale, mentre $F_{jk}$ contiene solo derivate lungo $\Sigma$.

Nel [lavoro di Ciaglia, Di Cosmo, Ibort, Marmo, Schiavone e Zampini, §2.3](https://arxiv.org/pdf/2311.15714#page=11) la connessione è indicata con $a$, la tetrade è inversa e $\varepsilon$ è la densità del lavoro. I passaggi utili per l’orale sono tre.

1. **Quali dati ammettono una velocità?** Si cerca $X$ con $\iota_X\Omega^{\rm ext}_\Sigma=dH^{\rm ext}$. Nelle (38)–(43) si testa $dH^{\rm ext}$ sulle direzioni nulle. Compaiono, fra l’altro, il vincolo di Gauss $\nabla_k p^k_{IJ}=0$ e la relazione che lega $p$ alla tetrade. Si richiede poi la compatibilità con i vincoli. Nel calcolo del paper $M_2=M_1=M_\infty$.
2. **Perché la dinamica non sparisce se l’Hamiltoniana si annulla?** Si annulla la restrizione $i_\infty^*H^{\rm ext}$, perciò il differenziale lungo i vettori tangenti è nullo. Il differenziale ambiente può ancora avere componenti conormali. Per esempio $H(q,p)=p$ si annulla su $p=0$, ma per $\Omega=dq\wedge dp$ il campo $X=\partial_q$ soddisfa $\iota_X\Omega=dp$. Restringere prima l’Hamiltoniana farebbe perdere questa informazione. L’esempio illustra solo questa distinzione.
3. **Che cosa integro?** Nelle convenzioni della [(51)](https://arxiv.org/pdf/2311.15714#page=13), con $\lambda$ moltiplicatore del lavoro, si leggono le componenti di evoluzione.

$$
\frac{d a_k^{IJ}}{ds}=\nabla_k a_0^{IJ}-2\lambda_{k0}^{IJ},
\qquad
\frac{d p^k_{IJ}}{ds}=-\nabla_j(\varepsilon e^j_{[I}e^k_{J]})-[p^k,a_0]_{IJ}.
$$

Si cercano curve che soddisfino insieme queste equazioni e i vincoli (41) per ogni $s$. Gli autori ricompongono in (52) torsione nulla ed Einstein nel vuoto. Le (53)–(56) studiano separatamente le direzioni tangenti nel nucleo della forma ristretta. La sola equazione ristretta $\iota_{X_\infty}\Omega_\infty=0$ non ricostruisce le equazioni ambienti. Per una soluzione globale restano da precisare gauge, condizioni al bordo, regolarità, esistenza e unicità. Un collare può esistere anche in assenza di una superficie globale di Cauchy.

**Risposta orale in inglese**

> I vary the coframe and the Lorentz connection independently. For an invertible coframe the connection equation sets torsion to zero. Substituting the resulting Levi-Civita connection into the coframe equation gives the vacuum Einstein equations. Near a hypersurface, I have to solve the evolution equations together with the constraints. The extended Hamiltonian vanishes on the constraint surface, but its differential in the ambient space still carries information about evolution.

Per passare dalla dinamica alle osservabili, vedi [il confronto fra Bernardy e Blacker–Miti–Ryvkin](napoli-zampini-blohmann.md#dai-campi-alle-osservabili) e [il calcolo delle cariche di Lorentz](napoli-zampini-blohmann.md#un-primo-test-in-palatini).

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

Dal [termine di bordo della variazione](#da-palatini-alle-equazioni-del-moto) si legge il potenziale sui dati, $\alpha_\Sigma=\int_\Sigma B_{IJ}\wedge\delta\omega^{IJ}$. CCS distinguono due passaggi.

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

Per il confronto fra la riduzione dei campi di Bernardy e quella delle osservabili con Casey Blacker e Leonid Ryvkin, vedi [i criteri di riducibilità](napoli-zampini-blohmann.md#dai-campi-alle-osservabili) e [l’esempio di Lorentz](napoli-zampini-blohmann.md#un-primo-test-in-palatini). Il criterio decisivo è distinguere una corrente esatta da una coppia banale nell’algebra ridotta.

Nella riduzione multisimplettica con Leonid Ryvkin controllo quali osservabili e operazioni discendono al quoziente algebrico. In Palatini partirei dalle osservabili invarianti lungo le direzioni nulle effettive e verificherei se la loro parentesi è indipendente dai rappresentanti. È un trasferimento di metodo. [Miti–Ryvkin, lemma 4.5 e corollario 4.15](https://arxiv.org/pdf/2506.00234#page=20)

Per Klein–Gordon reale su uno spazio-tempo globalmente iperbolico senza bordo, scelgo $P=\partial_t^2+A$ nel modello ultrastatico, $E=G_{\rm ret}-G_{\rm adv}$ e dati a supporto spazialmente compatto. Con $n$ normale futura, per $Pu=0$ e $f$ test compatta l'identità di Green dà

$$
\sigma_\Sigma(u,Ef)
=\int_\Sigma (u\nabla_n Ef-Ef\nabla_n u)\,d\Sigma
=\int_M uf\,dV .
$$

Si integra la divergenza della corrente di $u$ e $G_{\rm ret}f$ fino a una superficie futura al supporto della sorgente, dove $Ef=G_{\rm ret}f$, poi si usa la conservazione. Il propagatore realizza così, con questa convenzione, la dualità tra la derivata dell'osservabile lineare e la forma sui dati. Per $F_f(\phi)=\int f\phi$ la parentesi nella convenzione $\{F_f,F_g\}=\sigma_\Sigma(Ef,Eg)$ vale $\int gEf$. L'identificazione usa l'esattezza della sequenza causale e l'unicità di Cauchy. [Bär, esempio 3.3, corollario 3.12 e teorema 3.22](https://arxiv.org/pdf/1310.0738#page=17) · [Khavkine, lemmi 2.4-2.5 e teorema 3.2](https://arxiv.org/pdf/1402.1282#page=47)

Il punto da portare a Napoli è il passaggio da una corrente locale a una dualità globale. Senza iperbolicità globale possono mancare propagatori canonici, estensione unica dei dati o controllo del flusso. Inoltre in gravità il sistema linearizzato ha gauge. Occorre controllare fissaggio, propagazione dei vincoli e indipendenza delle osservabili dalla scelta. Nel teorema 3.2 la parametrizzabilità globale dei vincoli e la riconoscibilità globale del gauge sono ipotesi sostanziali. La corrispondenza scalare è un controllo del metodo, non una soluzione del progetto.
