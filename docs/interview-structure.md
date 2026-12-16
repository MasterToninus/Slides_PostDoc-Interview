# Struttura dei colloqui 2026

La tabella determina l'ordine della [base generica](../2026-15mins-interview.tex). In [Bicocca](../Archive-Interview/Post-AI/2026-Bicocca-interview.tex) e [Napoli](../Archive-Interview/Post-AI/2026-Napoli-interview.tex) l'ordine è quello dei frame nel sorgente. Ogni `\section` attiva il divisore `\checkpoint` del tema.

| ID del blocco | Tempo | Contenuto e obiettivo |
| --- | ---: | --- |
| Profile | | **Academic trajectory** |
| Path | 1:00 | Fisica, dottorato in matematica, postdoc e progetto personale MultiSymORI. |
| Context | | **Research Context** |
| Fields | 0:35 | Dal pendolo ai campi classici attraverso stati, osservabili e simmetrie. |
| Forms | 0:30 | Forma multisimplettica, forme hamiltoniane e parentesi superiori. |
| Questions | 0:40 | Mappa di comomento omotopica, riduzione e quantizzazione. |
| Results | | **Selected research contributions** |
| Reduction | 2:00 | Algebra ridotta, immersione nel caso regolare e triple di vincoli. |
| Courant | 1:45 | Dalla prequantizzazione alle algebre di Courant superiori e alle fibre omotopiche. |
| Fluids | 1:30 | Filamenti vorticosi e trasgressione della mappa di comomento allo spazio dei nodi. |
| Outlook | | **Current research directions** |
| Currents | 0:55 | Con F. Zanello. Jet infiniti, teorie gauge-natural e tensore energia-impulso. |
| Groupoids | 0:45 | Con A. Frabetti, S. Amiel e M. D’Agostino. Dai gruppi di Poincaré e Spin ai gruppoidi. |
| Dirac | 0:45 | Con D. Fiorenza e A. Basu. Coppie hamiltoniane, fibra omotopica e problema del twist. |
| Host | | **Research perspectives** |
| Fit | 2:15 | Due possibili collaborazioni da adattare alla sede. Gli esempi iniziali riguardano integrabilità e fluidodinamica topologica. |

**Tempi di prova** La base segue la presentazione Bicocca approvata il 15 dicembre 2026. La stima di 12:40 lascia 2:20 per apertura, transizioni e chiusura. Verificare la durata a voce. A Napoli la durata non è indicata.

## Varianti e anteprima

La base e Bicocca condividono le prime quattro sezioni. Napoli omette il profilo, lascia i dati di Cauchy in appendice e dedica tre slide al progetto nella quarta sezione. Nella base generica, modifica `\date`, `\interviewlocation` e, se necessario, `\HostName`, `\HostContactA` e `\HostContactB`. Lasciando vuoti gli ultimi tre campi, la versione generica non indica interlocutori. Personalizza i due blocchi e le note di `\TalkFit` in base alle ricerche della sede.

| Versione | Divisori numerati | Risultati | Sede | Appendix | Disclosure |
| --- | --- | --- | --- | --- | --- |
| Generica e Bicocca, 48 pagine | 2, 4, 8, 12, 16 | 9-11 | 17 | 18, sintesi a p. 19, sette frame del Corpus con overlay 20-47 | 48 |
| Napoli, 57 pagine | 2, 6, 9, 13 | 7–8 | 14–16 | 17, sintesi a p. 18, otto frame del Corpus con overlay 19–47, tetradi e mappa di comomento 48–55, algoritmo presimplettico 56 | 57 |

Per Bicocca, i 5:15 della sezione 3 sono distribuiti su tre slide. La slide 6 (2:00) confronta riduzione geometrica e triple di vincoli, la 7 (1:45) parte dalla prequantizzazione per motivare i due risultati sugli algebroidi di Courant superiori e la 8 (1:30) presenta i nodi come filamenti vorticosi. La [scaletta di Bicocca](guidelines/2026-Bicocca.md#appendice) riporta la corrispondenza fra numeri del Corpus e pagine dell'appendice. La base generica conserva una sola pagina per la sede.

- **[Milano-Bicocca](guidelines/2026-Bicocca.md)**. Presentazione approvata. Nella slide 12 compaiono Falqui e Lorenzoni per la geometria di Poisson e Ricca per la fluidodinamica topologica. Cristadoro resta nelle note orali. [Interazioni e fonti](ai-science/2026-Bicocca.md).
- **[Napoli Federico II](guidelines/2026-Napoli.md)**. La sezione 4 dura circa 4:15. La slide 10 introduce lo spazio-tempo e presenta la struttura premultisimplettica e la mappa di comomento omotopica di Blohmann sui getti delle metriche. La 11 passa al fibrato delle tetradi, allo spazio multisimplettico dei multimomenti e alla libertà di gauge nella scelta della tetrade. La 12 parte dall’azione locale di Lorentz e dalla sua mappa di comomento omotopica stretta. Si chiede se la riduzione delle osservabili dia le stesse parentesi della riduzione dei dati su un’ipersuperficie. [Bando e contributo personale](ai-science/2026-Napoli.md#dal-bando-al-mio-contributo). Le pp. 4–7 della riserva sviluppano il [collegamento con la riduzione delle osservabili](ai-science/2026-Napoli.md#zampini-e-blohmann). Per un colloquio senza presentazione usare le pp. 7 e 14–16 come traccia orale. Il diagramma GIMMSY (Corpus 28) è a p. 47. Seguono le [slide 29–36](guidelines/2026-Napoli.md#appendice-su-tetradi-e-mappa-di-comomento) con la formulazione di Palatini–Cartan, la trasgressione e il confronto con Blohmann. La slide 37 (p. 56) presenta un esempio di algoritmo presimplettico. Maxwell e Stokes sono a p. 3 della riserva.

Per riordinare una delle due presentazioni, sposta il blocco da `\begin{frame}` a `\end{frame}` insieme al commento sulla fonte. Le note sono già nel frame. Per spostare una sezione, includi `\section{...}` e i frame che la seguono. Dopo `\else % Q&A slides only` trovi le slide di riserva, nove per Bicocca e sedici per Napoli.

Per compilare dalla root in PowerShell, scegli la sede e ripeti i comandi se LaTeX chiede un secondo passaggio.

```powershell
$sede = 'Bicocca'  # oppure 'Napoli'
$nome = "2026-$sede-interview"
$file = "Archive-Interview/Post-AI/$nome.tex"
New-Item -ItemType Directory -Force -Path build | Out-Null
pdflatex -output-directory=build $file
pdflatex -output-directory=build "-jobname=$nome-notes" "\def\InterviewNotes{}\input{$file}"
pdflatex -output-directory=build "-jobname=$nome-extras" "\def\InterviewExtras{}\input{$file}"
```

## Riserva per le domande

La base generica comprende le nove slide di riserva di Bicocca, adattate per l’uso in altre sedi. Si compilano a parte. Restano disponibili, fuori dalla scaletta, i blocchi della versione precedente `States` per i dati di Cauchy, `Constraint` per il vincolo sul momento e i quattro esempi seguenti. Per usarli, inserisci l’ID nella tabella e ridistribuisci i minuti.

- `Covariant` distingue jet, soluzioni e dati di Cauchy. Riprende la figura di *Open questions on covariant observables*.
- `Comomentum` sviluppa l’esempio con M. Spera e confronta curva chiusa e cammino aperto ([teorema 2.1, eq. 2.11](https://arxiv.org/pdf/1805.01696#page=8)).
- `Descent` esplicita proiettabilità, forme basiche e nucleo della mappa di riduzione ([teorema 3.40](https://arxiv.org/pdf/2206.03137#page=21)).
- `Linking` usa il disegno del link di Hopf per introdurre il confronto con gli anelli borromei.

Per compilare presentazione, note e riserva dalla root, con la cartella `build` presente, esegui due volte ciascun comando.

```powershell
pdflatex -output-directory=build 2026-15mins-interview.tex
pdflatex -output-directory=build -jobname=2026-15mins-interview-notes '\def\InterviewNotes{}\input{2026-15mins-interview.tex}'
pdflatex -output-directory=build -jobname=2026-15mins-interview-extras '\def\InterviewExtras{}\input{2026-15mins-interview.tex}'
```

Per Courant, il quadro storico del Corpus è aggiornato con [A. M. Miti e M. Zambon, teorema 4.20](https://arxiv.org/pdf/2209.05836#page=22) e [D. Fiorenza e A. M. Miti, teoremi A e B](https://arxiv.org/pdf/2602.14702#page=2). Il testo esteso si trova nelle note. I tre progetti di ricerca restano lavori in corso.

## Come modificare la base generica

- Sposta una riga per cambiare l'ordine. Per spostare una sezione, includi la sua riga iniziale e tutte le righe fino alla sezione seguente esclusa. Rimuovi l'intero gruppo se elimini una sezione.
- Per sospendere una slide, anteponi `%` alla riga. Per ripristinarla, togli il prefisso. Dopo ogni modifica ricontrolla i tempi. La durata e la descrizione sono annotazioni editoriali.
- La prima colonna contiene un identificatore di sole lettere. Per esempio `Reduction` richiama `\TalkReduction` nel sorgente. Per aggiungere una slide definisci una nuova macro con prefisso `Talk` e inserisci la sua riga. Le formule, i titoli proiettati e le note si modificano nel TeX.
- Per una selezione specifica, copia i frame in ordine nel file d'archivio, con le note al loro interno. Aggiorna sede, data, luogo, contributo personale, obiettivi comuni e disclosure. Controlla bando, convocazione e tempo disponibile.
- Il rosso segnala formulazioni proposte dall'AI, l'arancione ipotesi o campi da personalizzare. La modalità di revisione è attiva nella base per le nuove formulazioni. Il testo già approvato resta in nero. Disattivala nella copia destinata alla presentazione dopo la revisione dell'autore.

[Linee guida](guidelines/README.md) · [Interazioni scientifiche](README.md#interazioni-scientifiche) · [Schede delle selezioni](selection-guidelines/README.md) · [Corpus e stile](../Corpus-interview.tex)
