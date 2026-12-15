# Struttura dei colloqui 2026

La tabella determina l'ordine della [base generica](../2026-15mins-interview.tex). In [Bicocca](../Archive-Interview/Post-AI/2026-Bicocca-interview.tex) e [Napoli](../Archive-Interview/Post-AI/2026-Napoli-interview.tex) l'ordine è quello dei frame nel sorgente. Ogni `\section` attiva il divisore `\checkpoint` del tema.

| ID del blocco | Tempo | Contenuto e obiettivo |
| --- | ---: | --- |
| Profile | | **Profile** |
| Path | 1:00 | Fisica, dottorato in matematica, postdoc e progetto personale MultiSymORI. |
| Context | | **Research context** |
| Fields | 0:35 | **Mathematics inspired by classical field theory.** Dal pendolo ai campi classici. Quale geometria sostituisce il fibrato cotangente? |
| States | 0:45 | **States and multisymplectic geometry.** Distinguere dati di Cauchy e variabili locali. Forma canonica sullo spazio delle multifasi esteso. |
| Forms | 0:50 | **Observables and $L_\infty$-algebras.** Forme hamiltoniane, jacobiatore esatto e parentesi ternaria nell'esempio di volume. |
| Questions | 0:40 | **Conservation, reduction and quantization.** Momento conservato, confronto fra due riduzioni, compatibilità con la prequantizzazione come domanda aperta. |
| Results | | **Key results** |
| Courant | 1:15 | Con M. Zambon, immersione delle osservabili. Con D. Fiorenza, morfismo fra algebre di Courant tramite fibre omotopiche. |
| Constraint | 0:45 | Il vincolo $p_2=0$ e le traslazioni in $q_2$ mostrano perché occorre restringere le osservabili. |
| Reduction | 1:25 | C. Blacker, A. M. Miti e L. Ryvkin, teorema 3.40. Spiegare la discesa delle forme basiche e perché si ottiene un'inclusione. |
| Fluids | 1:05 | Con M. Spera. Integrare la correzione esatta su un nodo chiuso. Linking nelle note e nella riserva di Milano. |
| Outlook | | **What next?** |
| Currents | 0:55 | Con F. Zanello. Confrontare correnti e cariche del tensore energia-impulso, esplicitando il termine al bordo. |
| Groupoids | 0:45 | Con A. Frabetti, S. Amiel e M. D'Agostino. Bisezioni, trasformazioni di osservatori e compatibilità con i jet di sezioni. |
| Dirac | 0:45 | Con D. Fiorenza e A. Basu. Dal grafico di una forma chiusa alla scelta del generatore in una struttura di Dirac superiore. |
| Host | | **Why [host]?** |
| Fit | 2:15 | Domanda comune, competenze complementari, proposta didattica e primo calcolo nelle due selezioni. |

**Tempi di prova** La base generica prevede 13 minuti di contenuto. Per Bicocca la stima è di 12:40. Restano 2:20 per apertura, transizioni e chiusura. La sintesi sui dati di Cauchy, i momenti locali e le osservabili apre l'appendice, seguita dalle sette slide del Corpus per le domande. A Napoli la durata non è indicata.

## Varianti e anteprima

I titoli delle due presentazioni sono **Academic trajectory**, **Research Context**, **Selected research contributions**, **Current research directions** e **Research perspectives at Milano-Bicocca** oppure **Research perspectives at Federico II**. Gli identificatori della tabella si riferiscono alla base generica.

| Versione | Divisori numerati | Risultati | Sede | Appendix | Disclosure |
| --- | --- | --- | --- | --- | --- |
| Bicocca, 49 pagine | 2, 4, 8, 12, 16 | 9-11 | 17-18 | 19, sintesi a p. 20, sette frame del Corpus con overlay 21-48 | 49 |
| Napoli, 22 pagine | 2, 4, 9, 14, 18 | 10-13 | 19-20 | 21 | 22 |

Per Bicocca, i 5:15 della sezione 3 sono distribuiti su tre slide. La slide 6 (2:00) confronta riduzione geometrica e triple di vincoli, la 7 (1:45) parte dalla prequantizzazione per motivare i due risultati sugli algebroidi di Courant superiori e la 8 (1:30) presenta i nodi come filamenti vorticosi. La [scheda di Bicocca](selection-guidelines/2026-Bicocca.md) riporta la corrispondenza fra numeri del Corpus e pagine dell'appendice. La base generica conserva una sola pagina per la sede.

- **[Milano-Bicocca](selection-guidelines/2026-Bicocca.md)**. Riduzione di fasci di Poisson, allacciamento triplo dei vortici, tempi di primo passaggio e confronto fra discretizzazione e restrizione a campi pari. Il risultato con L. Ryvkin compare nella parte principale. La riserva separata contiene la formulazione completa, gli anelli borromei e il controllo dello stencil.
- **[Napoli Federico II](selection-guidelines/2026-Napoli.md)**. Palatini, esercitazione su Stokes e calcolo di bordo per Maxwell. In riserva il confronto fra Peierls e dati di Cauchy per Klein-Gordon. Per un colloquio senza presentazione usare le pp. 11-12 e 19-20 come traccia orale.

Per riordinare una delle due presentazioni, sposta il blocco da `\begin{frame}` a `\end{frame}` insieme al commento sulla fonte. Le note sono già nel frame. Per spostare una sezione, includi `\section{...}` e i frame che la seguono. Dopo `\else % Q&A slides only` trovi le slide di riserva, nove per Bicocca e quattro per Napoli.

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

Le quattro slide seguenti riguardano la base generica. Le riserve specifiche sono separate dal PDF principale. Per inserire un blocco nella tabella controlla che la macro esista nei sorgenti da compilare e ridistribuisci i minuti.

- `Covariant` distingue jet, soluzioni e dati di Cauchy. Riprende la figura di *Open questions on covariant observables*.
- `Comomentum` sviluppa l’esempio con M. Spera e confronta curva chiusa e cammino aperto ([teorema 2.1, eq. 2.11](https://arxiv.org/pdf/1805.01696#page=8)).
- `Descent` esplicita proiettabilità, forme basiche e nucleo della mappa di riduzione ([teorema 3.40](https://arxiv.org/pdf/2206.03137#page=21)).
- `Linking` usa il disegno del link di Hopf per introdurre il confronto con gli anelli borromei.

Per ottenere solo la riserva dalla root, con la cartella `build` presente, esegui due volte il comando seguente.

```powershell
pdflatex -output-directory=build -jobname=interview-extras '\def\InterviewExtras{}\input{2026-15mins-interview.tex}'
```

Per Courant, il quadro storico del Corpus è aggiornato con [A. M. Miti e M. Zambon, teorema 4.20](https://arxiv.org/pdf/2209.05836#page=22) e [D. Fiorenza e A. M. Miti, teoremi A e B](https://arxiv.org/pdf/2602.14702#page=2). Il testo esteso si trova nelle note. I tre progetti di ricerca restano lavori in corso.

## Come modificare la base generica

- Sposta una riga per cambiare l'ordine. Per spostare una sezione, includi la sua riga iniziale e tutte le righe fino alla sezione seguente esclusa. Rimuovi l'intero gruppo se elimini una sezione.
- Per sospendere una slide, anteponi `%` alla riga. Per ripristinarla, togli il prefisso. Dopo ogni modifica ricontrolla i tempi. La durata e la descrizione sono annotazioni editoriali.
- La prima colonna contiene un identificatore di sole lettere. Per esempio `Reduction` richiama `\TalkReduction` nel sorgente. Per aggiungere una slide definisci una nuova macro con prefisso `Talk` e inserisci la sua riga. Le formule, i titoli proiettati e le note si modificano nel TeX.
- Per una selezione specifica, copia i frame in ordine nel file d'archivio, con le note al loro interno. Aggiorna sede, data, luogo, contributo personale, obiettivi comuni e disclosure. Controlla bando, convocazione e tempo disponibile.
- Il rosso segnala formulazioni proposte dall'AI, l'arancione ipotesi o campi da personalizzare. La modalità di revisione è attiva nella base. Disattivala nella copia destinata alla presentazione dopo la revisione dell'autore.

[Linee guida](guidelines/README.md) · [Schede delle selezioni](selection-guidelines/README.md) · [Corpus e stile](../Corpus-interview.tex)
