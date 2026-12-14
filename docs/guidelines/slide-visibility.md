# Leggibilità delle slide per il colloquio

## Prima della condivisione

1. Visualizza il PDF nella finestra che vedrà la commissione. Riduci la finestra e verifica se restano riconoscibili segni meno, indici, frecce e ipotesi. Prova anche la condivisione effettiva da un secondo dispositivo.
2. Metti la domanda o il risultato nel titolo. Lascia sullo schermo le formule di cui parli. Trasferisci nelle note i passaggi intermedi e nella riserva le varianti.
3. Usa date a sinistra e attività a destra per l'intero profilo. Separa lauree, dottorato e postdoc con due righe orizzontali sottili (`\ToninusTimelineRule`). Per le voci su due righe, metti l'istituzione sotto il titolo o l'incarico.
4. Descrivi a voce il contenuto matematico delle figure. Per gli anelli indica quali componenti si separano e perché. Per il test numerico leggi il significato della differenza fra gli operatori.
5. Controlla il PDF anche in scala di grigi. Accompagna le distinzioni scientifiche con etichette come “Theorem” e “Proposed diagnostic”. I colori editoriali servono durante la revisione.

## Tema della base annuale e dei colloqui derivati

Con `\usetheme[interview]{toninus}`, la copertina contiene titolo, autore, illustrazione MultiPlexus, data e luogo. Il cambio di sezione richiama `\checkpoint` senza pagina vuota. Il divisore contiene solo numero e titolo. Prima della disclosure, `\section*{Appendix}` usa un asterisco al posto del numero. La variante C, «Linee di campo», usa una cornice verde a 3,2 mm dal bordo. Le curve negli angoli in basso a sinistra e in alto a destra richiamano MultiPlexus. Il riquadro del titolo riprende la curvatura negli stessi due angoli. Controlla che il riquadro resti separato dalle curve anche quando il titolo va su due righe. Nei divisori, il numero o l'asterisco e il titolo condividono il riquadro. Per i titoli lunghi, usa gli spazi unificatori di LaTeX per mantenere insieme le parole di uno stesso sintagma.

Lo sfondo `ToninusMist` delle due pagine è `#EDFBF6`. La tinta è una scelta grafica locale ottenuta miscelando in parti uguali il [mint-5 di USWDS](https://designsystem.digital.gov/design-tokens/color/system-tokens/) (`#DBF6ED`) e il bianco, con arrotondamento dei canali sRGB. Contrasto nominale di 8,43:1 con il verde `#00543F` e 19,73:1 con il nero. Le slide di contenuto rimangono bianche. Il W3C raccomanda di controllare il contrasto senza prescrivere una tinta specifica.

Il tema usa il corpo Beamer 11 pt nei tre sorgenti, titoli in grassetto e riferimenti in corpo maggiore rispetto alla bozza iniziale. I punti di un PDF Beamer e quelli di una presentazione PowerPoint hanno dimensioni relative diverse. Controllare il risultato proiettato.

| Testo su bianco | Colore | Contrasto sRGB |
| --- | --- | ---: |
| Titoli e date del profilo | `#00543F` | 8,97:1 |
| Formulazione AI da rivedere | `#821731` | 9,92:1 |
| Proposta esplorativa | `#8A3B00` | 7,76:1 |
| Collegamenti | `#2A1B81` | 13,36:1 |

Il calcolo usa la luminanza relativa dei colori nominali. Non misura compressione video, figure o qualità di un proiettore. Come riferimento volontario si adottano i rapporti minimi WCAG di 4,5:1 per testo ordinario e 3:1 per testo grande. Non implica certificazione di accessibilità del PDF.

## Blocchi matematici e collaborazioni

La convenzione segue il Corpus e le presentazioni su riduzione, vincoli e algebre di Courant. Il colore accompagna l'etichetta matematica.

| Contenuto | Ambiente | Colore |
| --- | --- | --- |
| Definizione | `defblock` | Rosso |
| Esempio | `exblock` | Grigio |
| Teorema o proposizione | `thmblock`, `propblock` | Blu |
| Conseguenza da ricordare | `upshotblocktitle` | Viola |
| Osservazione | `remblock` | Arancio scuro |
| Sviluppo proposto | `outlookblock` | Arancio |
| Motivazione, passaggio esplicativo, sede | `block` | Titolo verde senza cornice |

Distribuisci lo spazio libero con `\vfill` fra unità concettuali, anche nella riserva. Tieni insieme il credito della collaborazione e il risultato, le formule e le rispettive spiegazioni, le colonne dello stesso esempio. Nel profilo il tema bilancia lo spazio sopra e sotto ciascuna linea. Conserva la centratura di copertina e divisori.

Inserisci una riga autonoma sopra il risultato, con icona e nomi a sinistra e riferimento o stato a destra. Il tema antepone *With* ai nomi. Indica ogni collaboratore con iniziale e cognome, uniti in LaTeX da uno spazio non separabile, come in `D.~Fiorenza` e `A.~Basu`. Mantieni questo formato nelle note e nella riserva. In copertina usa il nome completo del relatore. Nei titoli dei riquadri matematici lascia solo il contenuto del risultato. Se la stessa slide presenta due lavori, ripeti la riga prima di ciascun riquadro. Il libro aperto indica un articolo in rivista (`\JournalWork`), il foglio un preprint (`\PreprintWork`), il foglio con firma un lavoro in corso (`\OngoingWork`). Mantieni il link arXiv o la dicitura *Work in progress*. Per i riferimenti esterni, incluso il lavoro del gruppo ospite, usa il semplice `\paperlink`.

## Riferimenti

- [W3C WAI, Making Events Accessible](https://www.w3.org/WAI/teach-advocate/accessible-presentations/). Ridurre il testo, usare caratteri leggibili e descrivere le informazioni visive.
- [W3C, Understanding Contrast Minimum](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum). Soglie e metodo per il contrasto.
- [UCLA, Accessible Slides and Presentations](https://teaching.ucla.edu/making-your-course-accessible/accessible-slides-and-presentations/). Verifiche per il materiale proiettato.
