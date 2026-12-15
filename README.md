# Download Center CrazyBit e Fenora

Sito con tutti i cataloghi, le brochure e i documenti commerciali conclusi di CrazyBit e Fenora, divisi per brand e per argomento. Si pubblica su GitHub Pages (account GitHub di Fenora) e si linka dai siti crazybit.net e fenora.it.

## Cosa c'è nella cartella
* `index.html`: la pagina. In fondo c'è l'elenco dei documenti (blocco "catalogo").
* `pdf/`: i PDF web dei documenti (nome = id del documento).
* `cover/`: la copertina di ogni documento in JPG (stesso nome del PDF), ricavata dalla pagina 1 del PDF web.
* `assets/`: loghi e font.

## Indirizzi
* download.fenora.it e download.crazybit.net aprono la stessa pagina, uguale per tutti, con tutti i documenti insieme.
* Un solo repository GitHub ("download" sull'account fenora-it), pubblicato con Firebase Hosting, che accetta entrambi gli indirizzi.

## Link utili da mettere sui siti
* Tutto: `.../index.html`
* Solo CrazyBit: `...?brand=crazybit`
* Solo Fenora: `...?brand=fenora`
* Un argomento: `...?argomento=allestimenti` (azienda, led, immersive, allestimenti)

## Aggiungere o aggiornare un documento
1. Copiare il PDF web in `pdf/<id>.pdf` (se esiste già, sostituirlo: il link resta lo stesso).
2. Creare la copertina `cover/<id>.jpg` dalla pagina 1 (larghezza circa 900 px).
3. Aggiungere o aggiornare la riga del documento nel blocco "catalogo" di `index.html` (titolo, brand, argomento, descrizione, pagine reali, formato, mese).
4. Se serve un argomento nuovo, aggiungerlo all'elenco "argomenti".
5. Pubblicare su GitHub.

Lo fa Claude a fine lavoro con Fenora Print Creator, quando il team risponde sì alla domanda "Lo carico nel Download Center?".
