# Napoli · Alessandro Zampini e la mappa momento di Christian Blohmann

[Colloquio del 17 dicembre](../selection-guidelines/2026-Napoli-info.md) · [Obiettivi del bando e contributo](napoli-palatini.md#dal-bando-al-mio-contributo) · [Dinamica di Palatini](napoli-palatini.md#da-palatini-alle-equazioni-del-moto) · [Esempio BMR in Palatini](napoli-palatini.md#riduzione-bmr-di-palatini) · [Bernardy e BMR](#dai-campi-alle-osservabili) · [Cariche di Lorentz](#un-primo-test-in-palatini) · [Slide 10–12 e riserva 4–7](../../Archive-Interview/Post-AI/2026-Napoli-interview.tex)

**Quali correnti definiscono osservabili sui dati gravitazionali modulo gauge?** È il punto in cui il programma di Napoli incontra il lavoro di Antonio sulla riduzione. Per rispondere occorre distinguere tre operazioni. Si costruisce una corrente locale, la si integra su un’ipersuperficie e si verifica se la funzione ottenuta è costante lungo le direzioni di gauge. Il bordo può cambiare l’ultimo passaggio.

### Risposta breve in inglese

> I see a direct link between the second and third aims of the project. Once we know the null directions on the final constraint manifold, we can ask which charges distinguish gauge orbits. In my work with Casey Blacker and Leonid Ryvkin, we reduced observables by identifying the changes that leave their brackets well defined. I would start here with a Lorentz transformation and compute its pairing with admissible variations. A surface term can survive even though the transformation leaves the metric unchanged. That calculation would tell us which directions we can remove for the boundary conditions we chose.

## Dalla serie di Napoli al progetto

F. M. Ciaglia, F. Di Cosmo, A. Ibort, G. Marmo, L. Schiavone e A. Zampini studiano la geometria dello spazio delle soluzioni. Nella serie cambia la risposta alla domanda **su quale spazio è definita la parentesi?**

| Esempio | Costruzione | Punto da discutere |
| --- | --- | --- |
| [I, elettrodinamica libera, §6.3](https://arxiv.org/pdf/2208.14136#page=47) | Una connessione piatta sceglie un complemento integrabile del nucleo. Il gauge di Coulomb realizza questa scelta nel modello. | Quali condizioni sui dati rendono possibile la scelta globale? |
| [II, Yang–Mills non abeliana, §§1.2.1–3](https://arxiv.org/pdf/2208.14155) | L’immersione coisotropa mette a disposizione una parentesi su un ampliamento simplettico. | In presenza dell’ostruzione di Gribov, come si controlla la dipendenza dal prolungamento di una funzione? |
| [III, Palatini, §§2.3–2.4](https://arxiv.org/pdf/2311.15714#page=13) | L’algoritmo individua una varietà finale dei vincoli con una forma presimplettica. Gli autori congetturano l’esistenza di una connessione piatta adatta alla proiezione della parentesi e discutono la condizione di DeWitt. | La proiezione sullo spazio presimplettico e la regolarità del quoziente per le foglie caratteristiche sono due problemi distinti. |

Il lavoro sulle [simmetrie e le parentesi covarianti](https://arxiv.org/abs/2111.13066) fornisce un esempio più vicino alle osservabili. Per Klein–Gordon e Maxwell si possono seguire i generatori delle simmetrie fino alle cariche energia-impulso. Per introdurre le parentesi superiori, chiedere quali termini esatti si perdono passando dalle forme alle funzioni integrate.

### Tre passaggi da saper localizzare in III

1. **Il vincolo precede la variazione.** Nelle [eq. (34)–(35)](https://arxiv.org/pdf/2311.15714#page=11) la mappa $\mathcal P$ esprime i momenti tramite la tetrade inversa e una densità. L’azione è $S_{\rm P}=\mathcal P^*S_{\rm YM}^0$. Variare liberamente il momento nell’azione topologica imporrebbe $F=0$. Dopo il pullback le variazioni di quel momento sono indotte da quelle della tetrade. Nella descrizione locale di [D. Vey, eq. (36)–(37)](https://arxiv.org/pdf/1404.3546#page=16) il momento del coframe si annulla e quello della connessione è quadratico nel coframe. Confrontare prima orientazione, densità e convenzione sugli indici.
2. **Il problema analitico resta aperto.** Subito prima di (34) gli autori rinviano l’analisi funzionale dello spazio delle tetradi. Per il [primo obiettivo del bando](https://www.unina.it/documents/d/guest/IR_MA_IPD_2026_07_bando#page=2) chiedere quali completamenti rendano regolari le restrizioni a $\Sigma$ e quali immagini siano chiuse e ammettano un complemento. Su uno spazio di Hilbert una forma debolmente simplettica può dare una mappa iniettiva verso il duale senza essere suriettiva.
3. **La simmetria va specificata.** Il [§2.3, eq. (52) e (57)–(60)](https://arxiv.org/pdf/2311.15714#page=13) distingue trasformazioni interne di Lorentz e trasformazioni sulla sezione. La (59) concerne generatori a divergenza nulla su $\Sigma$. Per confrontarli con i campi vettoriali di spaziotempo di Blohmann bisogna scegliere un’estensione, verificarne l’ammissibilità e fissare il sollevamento alle tetradi. Una rotazione interna di Lorentz lascia invariata la metrica.

## Che cosa dà Blohmann

Il riferimento è C. Blohmann, [*The Homotopy Momentum Map of General Relativity*](https://academic.oup.com/imrn/article/2023/10/8212/6571511), IMRN 2023, 8212–8250. Nel bicomplesso variazionale su $J^\infty\mathrm{Lor}(M)$, $d$ è il differenziale orizzontale e $\delta$ quello verticale. Le convenzioni sono

$$
\delta L=E_L-d\gamma,\qquad (d+\delta)(L+\gamma)=E_L+\delta\gamma.
$$

Per un campo vettoriale $v$ sullo spaziotempo, il sollevamento $\rho(v)=\xi_v+\widehat v$ ha una parte evolutiva e una orizzontale. I [teoremi 4.1 e 4.2](https://arxiv.org/pdf/2103.07670#page=25) danno l’invarianza della forma di Lepage e la mappa

$$
\mu_k(v_1,\ldots,v_k)=\iota_{\rho(v_1)}\cdots\iota_{\rho(v_k)}(L+\gamma).
$$

**Il segno conta.** Nelle eq. (8)–(9), $j_v=-\iota_{\widehat v}L-\iota_{\xi_v}\gamma$ e $\mu_1(v)=-j_v+\iota_{\widehat v}\gamma$. Il pullback lungo $j^\infty g$ annulla il termine di contatto. Nel vuoto, sulle soluzioni, nella formula dopo il teorema 4.2 si annulla il termine col tensore di Einstein e rimane un differenziale orizzontale di tipo Komar.

### Un confronto concreto, da discutere

- Fissare una tetrade invertibile $e$, la connessione di Lorentz compatibile senza torsione $\omega(e)$ e $g=e^*\eta$. Scegliere una simmetria comune, i potenziali presimplettici e le condizioni al bordo.
- Confrontare la corrente di Palatini così ristretta con $j_v$ metrico. **Se** la differenza sulle soluzioni è $dB_v$ con $B_v$ globale, la differenza degli integrali su una sezione compatta orientata vale $\int_{\partial\Sigma} B_v$. Su una sezione chiusa il contributo scompare. In presenza di bordo occorre includere i termini di bordo delle due formulazioni.
- Verificare su tutte le variazioni ammesse se il generatore è nel nucleo presimplettico. Per una carica hamiltoniana controllare anche che la contrazione della forma presimplettica sia la variazione di un funzionale. Solo allora ha senso chiedere quali parentesi passino al quoziente.

**Quanto è già noto?** Barbero, Margalef-Bentabol, Varo e Villaseñor confrontano [metrica, tetradi e cariche in presenza di bordo](https://arxiv.org/abs/2103.06362) e dimostrano un’equivalenza di spazi delle fasi covarianti per [Palatini con torsione e non metricità](https://arxiv.org/abs/2105.07053). Il confronto va calibrato su questi risultati. Per l’intervista il punto ulteriore è seguire le componenti superiori e la riduzione delle osservabili. L’equivalenza delle cariche nei casi trattati lascia da verificare la compatibilità delle mappe momento omotopiche.

## Dai campi alle osservabili

**La domanda di Bernardy.** Nel [§4, p. 18](https://arxiv.org/pdf/2505.09492#page=18) J. Bernardy cita esplicitamente Blacker–Miti–Ryvkin (BMR). Chiede come associare alla sua riduzione dei campi un’algebra ridotta di forme hamiltoniane compatibile con quella di BMR. La difficoltà è che il luogo dei campi selezionati potrebbe non essere descritto da un’equazione differenziale regolare sui jet. Anche quando il quoziente dei campi ha senso, quale struttura multisimplettica si dovrebbe usare per definirne le osservabili?

Per il colloquio distinguerei quattro spazi. Indico con $M$ lo spaziotempo, con $F\to M$ il fibrato dei campi e con $P$ la varietà ambiente di BMR.

| Oggetto | Che cosa contiene | Che cosa bisogna verificare |
| --- | --- | --- |
| $\mathrm{Sol}_{\rm PC}$ | Coppie $(e,\omega)$ che risolvono le [equazioni di Palatini–Cartan](napoli-palatini.md#da-palatini-alle-equazioni-del-moto) | Equazioni del moto e condizioni al bordo |
| $Z_\mu\subset\Gamma(M,F)$ | Campi che soddisfano la condizione omotopica di Bernardy per una data azione e una data $\mu$ | Quali soluzioni soddisfano entrambe le condizioni del teorema 3.4? |
| $M_\infty$ | Dati finali dell’algoritmo presimplettico di Napoli | Quali dati provengono da soluzioni e quali trasformazioni inducono le stesse classi? |
| $N\subset P$ | Sottoinsieme che si sceglie per ridurre le osservabili nel senso di BMR | Tangenza dell’azione, proprietà della forma e riducibilità di ogni coppia candidata |

### 1. Bernardy seleziona campi

Posto $s_\phi=j^\infty\phi$, un campo appartiene a $Z_\mu$ quando $s_\phi^*\mu$ è esatto nel complesso totale di Chevalley–Eilenberg e de Rham. La condizione riguarda l’intera famiglia $\mu_k$. Per il [teorema 3.4](https://arxiv.org/pdf/2505.09492#page=15), con azione hamiltoniana locale delle sezioni di un algebroide di Lie, decomposizione (3.4) e mappa momento omotopica locale, equivale a richiedere per ogni $a,b$

$$
d_M(s_\phi^*\mu_1(a))=0,\qquad
s_\phi^*(\iota_{\xi_a}\iota_{\xi_b}\delta\gamma)=0 .
$$

La prima condizione esprime conservazione. La seconda valuta la corrente presimplettica **su due variazioni di simmetria**, usando le parti evolutive $\xi$. È un’uguaglianza locale di forme. Per provare che una trasformazione è nulla per la forma integrata sui dati bisogna invece accoppiarla con **ogni variazione ammessa** e controllare il bordo. Viceversa un integrale nullo su una sezione può nascondere una densità esatta ma diversa da zero.

La [proposizione 3.5 e il teorema 3.6](https://arxiv.org/pdf/2505.09492#page=15) riguardano la preservazione di $Z_\mu$. Per il gruppo diffeologico il testo enuncia l’invarianza per la componente connessa per archi dell’identità e rinvia la prova al lavoro con Blohmann. Il [seminario di Blohmann](https://www.mpim-bonn.mpg.de/node/13319) discute la relatività generale metrica. Il settore interno di Lorentz in Palatini richiede una verifica propria.

### 2. BMR seleziona quali coppie passano al quoziente

Per l’[applicazione a Palatini](napoli-palatini.md#riduzione-bmr-di-palatini) il primo modello usa la legge di Gauss di Lorentz sui dati di una sezione chiusa. Il dossier esplicita ambiente, gruppo, ideale e parentesi dei generatori tangenziali. In quella sezione la lettera $M$ indica l’ambiente di BMR, qui indicato con $P$.

Consideriamo una varietà pre-$n$-plettica $(P,\Omega)$ e un’azione infinitesimale tangente a $N$, con $\Omega$ invariante lungo $N$. Per leggere i criteri geometricamente supponiamo qui che $i:N\hookrightarrow P$ sia l’inclusione di una sottovarietà regolare chiusa. Scrivo $\mathcal D$ per il modulo delle direzioni fondamentali lungo $N$. In grado zero si parte da una coppia $(X,\alpha)$ con $\iota_X\Omega=-d_P\alpha$.

| Controllo sulla coppia | Condizione nel caso regolare |
| --- | --- |
| Il flusso infinitesimo preserva il vincolo e si proietta | $X\vert_N$ è tangente e $[X,\xi_P]\vert_N\in\mathcal D$ per ogni generatore $\xi$ |
| La forma è basica lungo il vincolo | $i^*(\iota_{\xi_P}\alpha)=0$ e $i^*(\mathcal L_{\xi_P}\alpha)=0$ |
| La coppia riducibile rappresenta zero | $X\vert_N\in\mathcal D$ e $i^*\alpha=0$ |

Le prime due righe sono condizioni indipendenti, come mostra l’[esempio 3.19](https://arxiv.org/pdf/2206.03137#page=15). L’ultima definisce in grado zero l’ideale delle osservabili banali. Poiché questo è un ideale $L_\infty$, cambiare un rappresentante per un suo elemento lascia invariata la classe delle parentesi. Le [definizioni 3.12, 3.14, 3.18 e 3.21–23](https://arxiv.org/pdf/2206.03137#page=14) usano ideali di annullamento anche per $N$ singolare.

**Il risultato utilizzabile.** Per il [§3.5 e il teorema 3.40](https://arxiv.org/pdf/2206.03137#page=21), se $G$ è connesso, $N$ è una sottovarietà regolare chiusa e invariante, l’azione su $N$ è libera e propria e $\Omega$ è riducibile, si ottiene un morfismo stretto iniettivo

$$
\frac{\mathrm{Ham}_\infty(P,\Omega)_{[N]}}{I_{\mathrm{Ham}_\infty}(N)}
\hookrightarrow \mathrm{Ham}_\infty(N/G,\Omega_N).
$$

Questo identifica le osservabili che discendono dall’ambiente. La suriettività e l’applicazione a spazi diffeologici di campi richiedono argomenti ulteriori. In particolare, **esattezza e annullamento lungo il vincolo sono proprietà diverse**. Una forma esatta può avere restrizione diversa da zero. L’eventuale passaggio alla coomologia del complesso è un’altra operazione.

### 3. Dove interviene davvero la componente superiore

Nella convenzione di [Bernardy, eq. (2.6)](https://arxiv.org/pdf/2505.09492#page=7), per generatori fissati,

$$
\ell_2(\mu_1(a),\mu_1(b))-\mu_1([a,b])=-d_{\rm tot}\mu_2(a,b).
$$

Qui $d_{\rm tot}$ è il differenziale esterno sullo spazio dei jet, somma delle parti orizzontale e verticale. Dopo pullback lungo una sezione olonoma e integrazione su una sezione compatta orientata $\Sigma$, Stokes dà

$$
\int_\Sigma s_\phi^*\!\left(\ell_2(\mu_1(a),\mu_1(b))-\mu_1([a,b])\right)
=-\int_{\partial\Sigma}s_\phi^*\mu_2(a,b).
$$

In quattro dimensioni si integrano 3-forme su $\Sigma$ e una 2-forma sul suo bordo. Se $\Sigma$ è chiusa, il difetto integrato sparisce. Per leggere il membro sinistro come una parentesi fra **cariche hamiltoniane** bisogna ancora provare che la trasgressione rispetti le parentesi, fissare il comportamento della sezione sotto le simmetrie e controllare l’integrabilità. L’identità dà un test preciso per la componente binaria. Non dimostra la compatibilità a tutti gli ordini.

## Un primo test in Palatini

**Inizierei dalle rotazioni interne di Lorentz.** Lasciano invariata $g=e^*\eta$ e permettono di testare cosa accade alle variabili in più nella formulazione tetradica. Qui si usa la convenzione di Oliveri e Speziale per $j$, tenendo separato il segno della componente orizzontale di $\mu_1$ in Blohmann. Per una trasformazione con parametro $\lambda$ indipendente dai campi uso $\delta_\lambda e=\lambda e$, $\delta_\lambda\omega=-D_\omega\lambda$. Con $B_{IJ}=\tfrac12\epsilon_{IJKL}e^K\wedge e^L$ e potenziale tetradico $\theta=B_{IJ}\wedge\delta\omega^{IJ}$, sulle soluzioni e per una variazione linearizzata ammessa, [Oliveri–Speziale, (VI.20) e (VI.23)–(VI.28)](https://arxiv.org/pdf/1912.01016#page=28) ottengono le seguenti formule. Il simbolo $\simeq$ indica la restrizione alle soluzioni.

$$
j_\lambda\simeq-d_M(B_{IJ}\lambda^{IJ}),\qquad
\Omega_\Sigma(\delta,\delta_\lambda)\simeq
-\int_{\partial\Sigma}\lambda^{IJ}\delta B_{IJ}.
$$

- **Sezione chiusa o parametro nullo al bordo.** L’accoppiamento si annulla. Resta da controllare la tangenza ai vincoli e alle condizioni al contorno. L’esattezza di $j_\lambda$ lascia aperta la condizione locale di Bernardy sulla doppia contrazione.
- **Parametro libero al bordo.** Se la variazione di carica è diversa da zero per qualche variazione ammessa, la trasformazione non è nel nucleo di questa forma. Con il potenziale corretto di (VI.19), gli autori mostrano invece la cancellazione delle cariche interne di Lorentz. Bisogna dichiarare quale problema al bordo si sta riducendo.
- **Due termini di bordo da tenere distinti.** $B_{IJ}\lambda^{IJ}$ è il potenziale della corrente di un solo generatore. $\mu_2(a,b)$ misura il difetto di compatibilità con la parentesi per due generatori. Per studiare il secondo sceglierei anche una simmetria che muova la base. Nella costruzione per contrazioni con $L+\gamma$, se $\gamma$ ha grado verticale uno, due contrazioni puramente verticali danno zero. Questo controllo di grado riguarda quella specifica costruzione, senza presumere che sia applicabile a Palatini.

### Come impostare il confronto senza identificare gli spazi

1. **Sul fibrato dei multimomenti.** Per il fibrato $E$ delle configurazioni $(e,\omega)$ su $M$, partire da $P=\Lambda^4_1T^*E$ con forma tautologica $\Theta$. Il [§4.4 di BMR, lemmi 4.19–20 e teorema 4.21](https://arxiv.org/pdf/2206.03137#page=33) fornisce candidati espliciti $(\widetilde v,-\iota_{\widetilde v}\Theta)$ nella convenzione $\Omega=-d\Theta$ del dossier (in BMR $\Omega=d\theta$, dunque $\theta=-\Theta$) per $v$ proiettabile che preserva il modulo fondamentale. La riducibilità dimostrata lì riguarda il livello zero della mappa momento canonica dell’azione sollevata. Il vincolo primario di [Vey, (36)–(37)](https://arxiv.org/pdf/1404.3546#page=16) fissa invece $p_e=0$ e $p_\omega$ in funzione di $e$. Per il sollevamento canonico di Lorentz il [test sul grafico primario](napoli-palatini.md#test-di-orizzontalità-della-5-forma) dà invarianza e fallimento dell’orizzontalità della 5-forma. Il [controllo sulle singole coppie](napoli-palatini.md#6-osservabili-riducibili-e-banali-per-la-5-forma) distingue le correnti escluse, le coppie banali e le classi non nulle. Il [controllo analitico del rango](napoli-palatini.md#il-rango-su-tutto-il-grafico-di-legendre) usa la libertà del primo jet locale di Lorentz e l’invertibilità della tetrade. L’annullamento di $U_N$ riguarda il grafico esteso, prima della trasgressione e delle equazioni del moto.
2. **Sui jet.** Per le correnti esplicite confrontare [Berra-Montiel, Cortes-Cruz e Molgado, (84)](https://arxiv.org/pdf/2606.31070#page=24), che lavorano senza bordo. Per applicare Bernardy serve una mappa momento omotopica locale per l’azione scelta su $(e,\omega)$. Verificare l’invarianza di una forma di Lepage appropriata o costruire le componenti mancanti. La mappa covariante e la costruzione metrica di Blohmann danno due riferimenti distinti. Testare le due condizioni del teorema 3.4 prima di postulare che una soluzione appartenga a $Z_\mu$.
3. **Sulla sezione.** Per i campi che superano questi test, confrontare la corrente ottenuta tramite la trasformazione di Legendre con la sua rappresentante sui jet. Integrare inizialmente su $\Sigma$ chiusa. Verificare se il risultato dipende solo dai dati in $M_\infty$ e se è costante lungo il nucleo scelto. Ripetere con bordo tenendo i termini di superficie. Sullo spazio dei dati con una 2-forma si studiano funzioni e una parentesi binaria. Le componenti superiori restano da seguire a livello delle correnti locali.

**Primo obiettivo circoscritto.** Per una coppia di generatori ammessi che preservano la sezione, confrontare la classe della parentesi delle correnti con la parentesi delle cariche ridotte, specificando in quale passaggio si usa un termine esatto, un elemento dell’ideale BMR o una condizione al bordo. Poiché per Lorentz fallisce l’orizzontalità della 5-forma sul solo vincolo primario, partirei dalla legge di Gauss sui dati della sezione e confronterei le correnti ammissibili con le cariche così ridotte. È una domanda per il progetto, distinta dall’esistenza della connessione piatta congetturata nel §2.4 del lavoro di Napoli.

### Risposta alla domanda sul contributo personale

> The Naples construction gives a constrained space of data and identifies candidate gauge directions. I would start from one step earlier, with local Hamiltonian currents. Bernardy explicitly asks how her reduction of fields compares with our reduction of observables. The distinction I would test in Palatini gravity is between an exact current and a trivial observable. A Lorentz current can be exact on shell and still carry a surface charge. In our construction I must also check that the Hamiltonian vector field projects and that the form is basic along the constraint. My first goal would be to compare the two brackets for a fixed pair of admissible symmetries, first on a closed slice and then with a boundary.

## Rassegna ragionata di Alessandro Zampini

Ricognizione del 16 dicembre 2026 su [arXiv](https://arxiv.org/search/?query=Zampini%2C+Alessandro&searchtype=author), [INSPIRE](https://inspirehep.net/literature?q=a%20Zampini%2C%20Alessandro), OpenAlex, Crossref e schede editoriali, con controllo dell’identità tramite coautori e [ORCID](https://orcid.org/0000-0003-0980-6003). La lista comprende 35 testi con identificativo arXiv e cinque altre fonti. I titoli brevi in italiano descrivono il contenuto. L’anno indica il primo deposito arXiv, quando disponibile. Le versioni editoriali e i capitoli del manuale sono accorpati. Il [deposito SSRN di II](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6800404) è associato alla stessa voce.

Per i lavori centrali sono stati esaminati i passaggi citati sopra. Le altre schede si basano principalmente su abstract e dati bibliografici. Il censimento può omettere testi privi di indicizzazione o con attribuzione incerta.

### Campi, simmetrie e riduzione

- **01 · 2023** [Spazio delle soluzioni III. Palatini](https://arxiv.org/abs/2311.15714). La mappa di Palatini vincola il momento. Il calcolo formale del nucleo è il riferimento per la slide 11. La slide 12 propone un test sulle osservabili ridotte. La proiezione della parentesi in §2.4 è un problema distinto.
- **02 · 2022** [Spazio delle soluzioni I. Dalla particella a Maxwell](https://arxiv.org/abs/2208.14136). Il §6.3 illustra il ruolo della connessione piatta in gauge di Coulomb. È il caso di controllo per capire dove vive la parentesi.
- **03 · 2022** [Spazio delle soluzioni II. Gauge non abeliano](https://arxiv.org/abs/2208.14155). I §§1.2.1–3 spiegano come l’immersione coisotropa permetta di lavorare sullo spazio esteso anche quando il problema di Gribov ostacola una scelta globale di gauge.
- **04 · 2021** [Simmetrie e parentesi covarianti su varietà presimplettiche](https://arxiv.org/abs/2111.13066). Per Klein–Gordon e Maxwell, mappa momento, correnti energia-impulso e cariche permettono di confrontare una parentesi fra funzioni con le parentesi superiori fra correnti.
- **05 · 2020** [Simmetrie e riduzione I. Poisson e simplettica](https://arxiv.org/abs/2006.03380). I §§4–5 separano la ricerca di integrali primi dalla costruzione della dinamica ridotta e trattano anche il caso presimplettico.
- **06 · 2021** [Simmetrie e riduzione II. Lagrange e Hamilton–Jacobi](https://arxiv.org/abs/2108.05600). I §§3–4 discutono simmetrie newtonoidi e Noether. Nel caso singolare bisogna precisare come si rappresentano le equazioni implicite.
- **07 · 2020** [Sistemi dinamici astratti](https://arxiv.org/abs/2008.11692). Marmo e Zampini leggono l’evoluzione come derivazione. Nei §§3–4 si può seguire la riduzione direttamente sulle algebre, utile per motivare la scelta delle osservabili riducibili.
- **08 · 2018** [Geometria di Kähler degli spazi proiettivi](https://arxiv.org/abs/1809.09993). La fibratura principale e la mappa momento nei §§2.1–2.2 offrono un esempio finito-dimensionale in cui il quoziente è esplicito.
- **09 · 2016** [Topologia degli stati dell’elettrone in campo di monopolo](https://arxiv.org/abs/1609.06468). La riduzione e la rappresentazione degli stati tramite forme differenziali mostrano dove entra la topologia del fibrato.

### Calcolo di Cartan, fibrati quantistici e operatori geometrici

- **10 · 2010** [Algebra di Cartan quantistica](https://arxiv.org/abs/1003.1202). Cirio, Pagani e Zampini organizzano differenziale, contrazioni e derivate di Lie in un’algebra di Hopf. Confrontare le relazioni tra operatori prima di proporre un legame con il calcolo superiore.
- **11 · 2008** [Laplaciani covarianti sui fibrati di Hopf quantistici](https://arxiv.org/abs/0801.3376). La coazione permette di diagonalizzare il laplaciano. Gli spettri distinguono le cariche di monopolo opposte.
- **12 · 2010** [Laplaciani e connessioni sul fibrato di Hopf quantistico](https://arxiv.org/abs/1003.5598). Il calcolo tridimensionale di Woronowicz mette in relazione dualità di Hodge, connessioni e laplaciani sulla base e sullo spazio totale.
- **13 · 2010** [Calcoli e operatori di Hodge sulla fibrazione quantistica](https://arxiv.org/abs/1009.3738). Il calcolo bicovariante quadridimensionale induce un calcolo tridimensionale sulla sfera quantistica. La dimensione del calcolo entra nella costruzione sui fibrati in rette.
- **14 · 2011** [Dualità di Hodge su SU quantistico](https://arxiv.org/abs/1104.0425). Una famiglia di contrazioni sesquilineari seleziona operatori di dualità sul calcolo quadridimensionale.
- **15 · 2011** [Esempi di laplaciani di Hodge](https://arxiv.org/abs/1109.1529). Il confronto tra calcoli tridimensionali rende esplicito il ruolo della scelta dell’intreccio nella costruzione del laplaciano.
- **16 · 2011** [Dualità su sfere quantistiche in due e tre dimensioni](https://arxiv.org/abs/1112.6383). Studia quali operatori sui calcoli covarianti a sinistra inducono una dualità sulla sfera di Podleś.
- **17 · 2014** [Prodotti deformati ed equazioni di Yang–Mills](https://arxiv.org/abs/1403.5498). Costruisce soluzioni di tipo merone in geometria non commutativa. Il tema comune con il progetto è la curvatura di una connessione.
- **18 · 2016** [Operatori di Dirac sulle sfere classiche](https://arxiv.org/abs/1609.05868). Confronta operatore spinoriale e operatore di Hodge–de Rham sulle sfere di dimensione due e tre, anche mediante autospinori globali.
- **19 · 2016** [Operatore di Hodge–de Rham su SU quantistico](https://arxiv.org/abs/1609.06276). Il calcolo covariante e la decomposizione in rappresentazioni consentono un’analisi spettrale. Qui Dirac indica un operatore differenziale.

### Quantizzazione, algebre non commutative e bordo

- **20 · 2001** [Algebra di gauge in Yang–Mills non commutativa](https://arxiv.org/abs/hep-th/0107115). Studia l’azione degli automorfismi interni e il rapporto con i diffeomorfismi simplettici nel limite classico.
- **21 · 2002** [Sistemi di Weyl generalizzati](https://arxiv.org/abs/hep-th/0209174). Lo spazio κ-Minkowski ammette diverse realizzazioni del prodotto deformato associate alle scelte di quantizzazione.
- **22 · 2003** [Il disco fuzzy](https://arxiv.org/abs/hep-th/0306247). L’approssimazione matriciale delle funzioni sul disco permette di studiare il passaggio dal piano al dominio limitato.
- **23 · 2003** [Correnti di bordo e Chern–Simons](https://arxiv.org/abs/hep-th/0309128). Nell’approssimazione del disco emergono gradi di libertà al bordo. È un secondo esempio per discutere cosa resta di una simmetria di gauge in presenza di bordo.
- **24 · 2004** [Calcolo differenziale per sottoalgebre di Moyal](https://arxiv.org/abs/hep-th/0411223). Usa derivazioni e basi duali di forme per costruire un calcolo compatibile con le sottoalgebre.
- **25 · 2005** [Spettro del tamburo fuzzy](https://arxiv.org/abs/hep-th/0506008). Le autofunzioni matriciali del laplaciano approssimano i modi di Bessel sul disco.
- **26 · 2005** [Applicazioni del formalismo di Weyl–Wigner](https://arxiv.org/abs/hep-th/0505271). La tesi di dottorato riunisce il metodo di quantizzazione e gli esempi di spazi non commutativi. È utile come introduzione ai lavori sul disco.
- **27 · 2006** [Il disco fuzzy, rassegna](https://inspirehep.net/files/45a244144b341d0e404bc2a4f0b6f780). Ripercorre la costruzione del disco e il limite spettrale del laplaciano con condizioni di Dirichlet.
- **28 · 2018** [Calcoli basati sulle derivazioni](https://arxiv.org/abs/1805.06300). Per algebre che deformano spazi tridimensionali, combina riduzione del calcolo di Moyal in quattro dimensioni e studio delle derivazioni interne ed esterne.

### Meccanica quantistica, gruppi e gruppoidi

- **29 · 2000–01** [Il limite classico della meccanica quantistica](https://people.na.infn.it/~lizzi/tesi/zampinilaurea.pdf). La tesi di laurea introduce la corrispondenza di Weyl–Wigner e il passaggio al limite classico.
- **30 · 2004** [Corrispondenza di Wigner–Weyl sui gruppi di Lie](https://arxiv.org/abs/quant-ph/0407257). Costruisce simboli per sistemi con spazio delle configurazioni un gruppo compatto semplice, tenendo conto delle rappresentazioni.
- **31 · 2005** [Rappresentazione di Schwinger di un gruppo](https://arxiv.org/abs/quant-ph/0505012). La somma delle rappresentazioni irriducibili unitarie con molteplicità uno collega teoria delle rappresentazioni e quantizzazione.
- **32 · 2020** [Equazioni di Heisenberg e di Landau–von Neumann](https://arxiv.org/abs/2005.01876). Cerca principi variazionali per l’evoluzione degli operatori e per le orbite isospettrali degli stati.
- **33 · 2021** [Dalla teoria quantistica al formalismo lagrangiano](https://arxiv.org/abs/2106.00998). Le storie in un gruppoide e gli stati associati a una lagrangiana quantistica forniscono dati infinitesimali per il sistema classico.
- **34 · 2021** [Propagatore di Feynman nella descrizione di Schwinger](https://arxiv.org/abs/2109.05756). La somma sulle storie passa attraverso stati di Dirac–Feynman–Schwinger e la loro rappresentazione GNS. Distinguere il gruppoide delle transizioni dal gruppoide di gauge dei campi.
- **35 · 2022** [Causalità nella descrizione di Schwinger](https://www.mdpi.com/1099-4300/24/1/75). Le sottocategorie causali si riflettono in sottoalgebre triangolari. La questione riguarda la composizione delle transizioni, su un piano diverso dall’iperbolicità globale dello spaziotempo.
- **36 · 2023** [Dequantizzazione geometrica](https://ithaca.unisalento.it/archivio/Ithaca_XXII_2023.pdf#page=115). Marmo e Zampini presentano il passaggio alla descrizione classica in un testo divulgativo, utile per il lessico del colloquio.

### Geometria dell’informazione e didattica

- **37 · 2025** [Biforme e funzioni potenziali](https://arxiv.org/abs/2511.05975). Il contributo GSI introduce le biforme nello studio dei potenziali e discute un esempio con connessione teleparallela e torsione.
- **38 · 2026** [Funzioni potenziali tramite biforme](https://arxiv.org/abs/2606.17990). Distingue contrasto e precontrasto e ne studia le condizioni coomologiche, includendo strutture con torsione.
- **39 · 2026** [Problema inverso a due punti](https://arxiv.org/abs/2608.16714). Usa il trasporto parallelo locale per ricostruire dati metrico-affini. Il ruolo della connessione è pertinente per analogia, mentre l’obiettivo è la ricostruzione di potenziali.
- **40 · 2018** [Algebra lineare e geometria analitica per le scienze fisiche](https://link.springer.com/book/10.1007/978-3-319-78361-1). Il manuale di Landi e Zampini offre materiale didattico su spazi vettoriali, forme e geometria. Si può usare il nucleo di una forma alternante per introdurre la degenerazione presimplettica.
