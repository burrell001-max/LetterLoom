/* Home-page copy for the seven languages not defined in lang.js.
 * Loaded before lang.js on index.html only; lang.js merges it into T. */
window.__llHomeT = {
  fr: {
    title: 'Débloqueur de mots et solveur d\'anagrammes gratuit | LetterLoom',
    desc: 'Débloqueur de mots et solveur d\'anagrammes gratuit : saisissez vos lettres, utilisez ? pour les jokers et voyez tous les mots jouables avec les points Scrabble et Wordfeud.',
    h1: 'Débloqueur de mots et solveur d\'anagrammes',
    sub: 'Utilisez <b>?</b> ou <b>*</b> pour les jokers. Les résultats s\'actualisent pendant la saisie.',
    notice: 'Cette page n\'est disponible qu\'en anglais.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">Comment utiliser le débloqueur de mots</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>Saisissez les lettres de votre chevalet ou de votre grille. Utilisez <b>?</b> ou <b>*</b> pour les jokers.</li><li>Choisissez un onglet de jeu : Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies ou Anagrammes.</li><li>Affinez la liste avec un filtre de longueur ou les champs Commence par, Se termine par et Contient.</li><li>Touchez un mot pour voir la valeur de ses lettres et une courte définition.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Comment fonctionne le solveur</h2>' +
      '<p class="mt-2">Vos lettres sont comparées dans votre navigateur à une liste d\'environ 168 000 mots : vos lettres ne sont jamais envoyées à un serveur et les résultats arrivent en quelques millisecondes. Chaque joker peut remplacer n\'importe quelle lettre et vaut zéro point. Les modes Scrabble et Words With Friends trient par valeur de lettre, Wordscapes affiche les mots de trois lettres ou plus et le mode Anagrammes ne montre que les mots qui utilisent toutes vos lettres.</p>' +
      '<p class="mt-2">La liste de mots est ENABLE, un dictionnaire libre. Elle ressemble beaucoup aux listes officielles de Scrabble sans être identique : vérifiez les mots contestés dans le dictionnaire de votre jeu.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Astuces pour marquer plus de points</h2>' +
      '<p class="mt-2">Cherchez les lettres de forte valeur (J, Q, X, Z) sur les cases bonus et gardez un chevalet équilibré entre voyelles et consonnes. Les petits mots avec un Q sans U, ou les mots de deux lettres posés à côté de lettres déjà sur la grille, rapportent souvent plus que les mots longs. Utiliser ses sept lettres au Scrabble rapporte 50 points de bonus : jetez un œil à l\'onglet Anagrammes quand votre chevalet est prometteur.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Stratégie Scrabble et Words With Friends en bref</h2>' +
      '<p class="mt-2">Équilibrez votre chevalet, gardez des lettres souples comme S, E, R et T, et évitez les doublons ou un Q sans U. Placez les lettres lourdes (J, X, Z, Q) sur les cases de lettre où elles forment deux mots, et apprenez les mots de deux lettres pour jouer en parallèle des lettres du plateau. Cherchez les scrabbles de sept lettres quand le chevalet le permet : 50 points de bonus au Scrabble, moins à Words With Friends. Lisez le <a href="scrabble-strategy-guide.html" style="text-decoration:underline">guide de stratégie Scrabble</a> ou découvrez <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">les différences entre les deux jeux</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Crédits de la liste de mots</h2><p class="mt-2">Listes de mots : ENABLE (domaine public) et SCOWL, copyright 2000-2016 Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">Tous les crédits et licences</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">À propos de notre liste de mots</h2>' +
      '<p class="mt-2">Le solveur utilise ENABLE, une liste d\'environ 168 500 mots de deux à quinze lettres, complétée par quelques ajouts modernes comme QI, ZA et OK. Elle est vaste et rapide, mais n\'est pas identique aux dictionnaires officiels de Scrabble, qui contiennent des mots plus récents. Le menu Liste de mots propose aussi une liste de mots courants et une liste d\'orthographes britanniques, toutes deux issues des listes libres SCOWL. <a href="word-list-explained.html" style="text-decoration:underline">Découvrez comment notre liste se compare</a> aux listes officielles.</p>',
    toolsTitle: 'Autres outils de mots gratuits',
    guidesTitle: 'Guides et listes de mots',
    faqTitle: 'Questions fréquentes',
    tools: [
      ['spelling-bee-solver.html', 'Solveur Spelling Bee', 'Tous les mots et le pangramme des sept lettres, avec les scores.'],
      ['quordle-solver.html', 'Solveur Quordle', 'Suivez quatre grilles à la fois et trouvez le meilleur mot commun.'],
      ['wordle-solver.html', 'Solveur Wordle et aide aux mots croisés', 'Entrez les lettres vertes, jaunes et grises et obtenez des mots classés.'],
      ['word-checker.html', 'Vérificateur de mots Scrabble', 'Validité, points dans les deux jeux, définition, crochets et anagrammes.'],
      ['bingo-finder.html', 'Chercheur de bingos', 'Trouvez les mots de sept et huit lettres et la lettre qui les complète.'],
      ['daily-rack.html', 'Puzzle quotidien de chevalet', 'Chaque jour un nouveau chevalet de sept lettres, avec toujours un bingo.']
    ],
    guides: [
      ['two-letter-words.html', 'Mots de deux lettres au Scrabble', 'Tous les mots de deux lettres valides, par première lettre et avec les points.'],
      ['words-with-q-without-u.html', 'Mots avec Q sans U', 'Tous les mots en Q sans U de notre dictionnaire, pour ne jamais garder un Q bloqué.'],
      ['high-scoring-j-x-z-words.html', 'Mots J, X et Z à fort score', 'Des mots courts avec les lettres à 8 et 10 points.'],
      ['scrabble-strategy-guide.html', 'Guide de stratégie Scrabble', 'Équilibre du chevalet, scrabbles, crochets, cases bonus et fin de partie.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble contre Words With Friends', 'Valeurs des lettres, plateaux, bonus et dictionnaires comparés.'],
      ['how-to-solve-anagrams.html', 'Résoudre les anagrammes plus vite', 'Des techniques éprouvées pour débloquer des lettres, avec des exemples.'],
      ['wordscapes-tips.html', 'Astuces pour Wordscapes', 'Des façons concrètes de passer les niveaux plus vite et de trouver les mots bonus.'],
      ['word-list-explained.html', 'Notre liste de mots expliquée', 'D\'où vient notre dictionnaire et en quoi il diffère des listes officielles.'],
      ['wordfeud-tile-values.html', 'Valeurs des lettres à Wordfeud', 'Les valeurs officielles de Wordfeud face à Scrabble et Words With Friends.'],
      ['word-cookies-guide.html', 'Astuces pour Word Cookies', 'Des habitudes pour passer les niveaux plus vite et vérifier vos lettres.']
    ],
    faq: [
      ['Comment débloquer des lettres pour former des mots ?', 'Saisissez vos lettres dans le champ en haut de la page. Le solveur les compare à environ 168 000 mots et affiche tous ceux que vous pouvez former, les plus longs et les plus payants en premier. La liste s\'actualise pendant la saisie.'],
      ['Comment fonctionnent les jokers ?', 'Saisissez ? ou * pour chaque joker. Un joker peut remplacer n\'importe quelle lettre : ?A? trouve donc des mots comme CAT, BAD ou EAR. Au Scrabble et à Words With Friends, un joker vaut zéro point, et le solveur fait de même.'],
      ['Quelle est la différence entre les modes Scrabble et Words With Friends ?', 'Les deux jeux n\'attribuent pas les mêmes valeurs. Le Q vaut 10 dans les deux, mais le H vaut 4 au Scrabble et 3 à Words With Friends, et le U vaut 1 au Scrabble contre 2 à Words With Friends. Choisissez votre jeu et les points affichés changent.'],
      ['Puis-je chercher des mots qui commencent ou finissent par une lettre ?', 'Oui. Utilisez les champs Commence par, Se termine par et Contient sous les onglets de jeu. Vous pouvez aussi cocher Utiliser toutes les lettres pour ne voir que de vrais anagrammes, et filtrer par longueur.'],
      ['Quel dictionnaire utilise le solveur ?', 'Par défaut, ENABLE, une liste libre d\'environ 168 000 mots. Le menu Liste de mots propose aussi une liste de mots courants et une liste d\'orthographes britanniques. Aucune n\'est un dictionnaire officiel de Scrabble : vérifiez toujours les mots contestés.'],
      ['L\'outil fonctionne-t-il pour Wordfeud et Word Cookies ?', 'Oui. Choisissez l\'onglet Wordfeud pour les valeurs officielles anglaises et le bonus de 40 points, ou Word Cookies pour les mots de trois lettres ou plus. Chaque jeu a son propre dictionnaire : un mot rare peut être valable dans l\'un et pas dans l\'autre.'],
      ['Qu\'est-ce que la liste de mots courants ?', 'C\'est une liste plus courte de mots anglais usuels, construite à partir des listes libres SCOWL et limitée aux mots présents dans ENABLE. Pratique pour les puzzles occasionnels. Revenez à la liste complète pour le Scrabble, où les mots obscurs sont autorisés.'],
      ['Qu\'apporte la liste d\'orthographes britanniques ?', 'Elle ajoute des graphies britanniques comme colour, centre et realise à la liste ENABLE complète, grâce aux listes libres SCOWL. Utile pour les puzzles en anglais britannique. Ce n\'est pas la liste officielle Collins : vérifiez les mots contestés.'],
      ['Mes données sont-elles envoyées à un serveur ?', 'Les lettres saisies ne sont pas envoyées : tout le calcul se fait dans votre navigateur. Le site envoie seulement un comptage anonyme des pages vues à GoatCounter, qui ne dépose aucun cookie et ne collecte aucune donnée personnelle. Lorsque vous touchez un mot, sa définition peut être demandée à un service de dictionnaire gratuit tiers. Consultez la politique de confidentialité pour plus de détails.'],
      ['Qu\'est-ce que le mode Wordscapes ?', 'Wordscapes accepte les mots de trois lettres ou plus : ce mode masque donc les mots de deux lettres et trie par longueur. Le mode Anagrammes n\'affiche que les mots qui utilisent toutes vos lettres.']
    ],
    foot: 'Sans affiliation avec Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies ou Wordscapes ; toutes les marques appartiennent à leurs propriétaires.',
    ui: {
      'Word list': 'Liste de mots',
      'Full list (ENABLE, about 168,000 words)': 'Liste complète (ENABLE, environ 168 000 mots)',
      'Everyday words (common words only, smaller list)': 'Mots courants (mots usuels uniquement)',
      'UK spellings added (ENABLE plus British spellings)': 'Orthographes britanniques ajoutées (ENABLE et britannique)',
      'Starts with': 'Commence par',
      'Ends with': 'Se termine par',
      'Contains': 'Contient',
      'Use all letters': 'Utiliser toutes les lettres',
      'LETTERS': 'LETTRES'
    },
    switchLabel: 'Langue',
    points: 'Points',
    length: 'Longueur',
    az: 'A–Z'
  },

  de: {
    title: 'Kostenloser Wortentschlüssler & Anagrammlöser | LetterLoom',
    desc: 'Kostenloser Wortentschlüssler und Anagrammlöser: Buchstaben eingeben, ? für Joker nutzen und alle spielbaren Wörter mit Scrabble- und Wordfeud-Punkten sehen.',
    h1: 'Wortentschlüssler & Anagrammlöser',
    sub: 'Nutze <b>?</b> oder <b>*</b> für Joker. Die Ergebnisse aktualisieren sich beim Tippen.',
    notice: 'Diese Seite ist derzeit nur auf Englisch verfügbar.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">So nutzt du den Wortentschlüssler</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>Gib die Buchstaben deines Bänkchens oder Rätsels ein. Nutze <b>?</b> oder <b>*</b> für Joker.</li><li>Wähle einen Spiel-Tab: Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies oder Anagramme.</li><li>Grenze die Liste mit einem Längenfilter oder den Feldern Beginnt mit, Endet auf und Enthält ein.</li><li>Tippe ein Wort an, um Buchstabenwerte und eine kurze Bedeutung zu sehen.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">So funktioniert der Löser</h2>' +
      '<p class="mt-2">Deine Buchstaben werden im Browser mit einer Liste von rund 168.000 Wörtern verglichen. Deine Buchstaben werden nie an einen Server gesendet, und die Ergebnisse erscheinen in Millisekunden. Jeder Joker darf für einen beliebigen Buchstaben stehen und zählt null Punkte. Die Modi Scrabble und Words With Friends sortieren nach Buchstabenwert, Wordscapes zeigt Wörter mit drei oder mehr Buchstaben, und der Anagramm-Modus listet nur Wörter, die alle Buchstaben verwenden.</p>' +
      '<p class="mt-2">Die Wortliste ist ENABLE, ein offenes Wörterbuch. Sie ähnelt den offiziellen Scrabble-Listen stark, ist aber nicht identisch. Prüfe strittige Wörter deshalb im Wörterbuch deines Spiels.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Tipps für mehr Punkte</h2>' +
      '<p class="mt-2">Achte auf Buchstaben mit hohem Wert (J, Q, X, Z) auf Bonusfeldern und halte dein Bänkchen mit Vokalen und Konsonanten ausgewogen. Kurze Wörter mit einem Q ohne U oder Zweibuchstabenwörter neben bereits gelegten Steinen bringen oft mehr als lange Wörter. Wer in Scrabble alle sieben Steine nutzt, bekommt 50 Bonuspunkte – schau also im Anagramm-Tab nach, wenn dein Bänkchen vielversprechend ist.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Scrabble- und Words-With-Friends-Strategie kurz gefasst</h2>' +
      '<p class="mt-2">Halte dein Bänkchen ausgewogen, behalte flexible Buchstaben wie S, E, R und T und vermeide Doppelbuchstaben oder ein Q ohne U. Lege schwere Steine (J, X, Z, Q) auf Buchstabenbonusfelder, wo sie zwei Wörter bilden, und lerne die Zweibuchstabenwörter, um parallel zu legen. Suche nach Sieben-Buchstaben-Bingos, wenn es das Bänkchen zulässt: 50 Bonuspunkte in Scrabble, weniger in Words With Friends. Lies den <a href="scrabble-strategy-guide.html" style="text-decoration:underline">Scrabble-Strategieratgeber</a> oder sieh dir <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">die Unterschiede der beiden Spiele</a> an.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Nachweise zur Wortliste</h2><p class="mt-2">Wortlisten: ENABLE (gemeinfrei) und SCOWL, Copyright 2000-2016 Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">Alle Nachweise und Lizenzen</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Über unsere Wortliste</h2>' +
      '<p class="mt-2">Der Löser nutzt ENABLE, eine Liste mit rund 168.500 Wörtern von zwei bis fünfzehn Buchstaben, ergänzt um einige moderne Einträge wie QI, ZA und OK. Sie ist groß und schnell, aber nicht identisch mit offiziellen Scrabble-Wörterbüchern, die neuere Wörter enthalten. Das Menü Wortliste bietet außerdem eine Liste alltäglicher Wörter und eine Liste britischer Schreibweisen, beide auf Basis der freien SCOWL-Listen. <a href="word-list-explained.html" style="text-decoration:underline">Lies, wie unsere Liste im Vergleich abschneidet</a>.</p>',
    toolsTitle: 'Weitere kostenlose Worttools',
    guidesTitle: 'Ratgeber und Wortlisten',
    faqTitle: 'Häufige Fragen',
    tools: [
      ['spelling-bee-solver.html', 'Spelling-Bee-Löser', 'Alle Wörter und das Pangramm zu den sieben Buchstaben, mit Punkten.'],
      ['quordle-solver.html', 'Quordle-Löser', 'Verfolge vier Felder gleichzeitig und finde den besten gemeinsamen Tipp.'],
      ['wordle-solver.html', 'Wordle-Löser und Kreuzwortrhilfe', 'Grüne, gelbe und graue Buchstaben eingeben und passende Wörter erhalten.'],
      ['word-checker.html', 'Scrabble-Wortprüfer', 'Gültigkeit, Punkte in beiden Spielen, Bedeutung, Haken und Anagramme.'],
      ['bingo-finder.html', 'Bingo-Finder', 'Finde Wörter mit sieben und acht Buchstaben und den Stein, der sie vervollständigt.'],
      ['daily-rack.html', 'Tägliches Bänkchen-Rätsel', 'Jeden Tag ein neues Bänkchen mit sieben Steinen, immer mit einem Bingo.']
    ],
    guides: [
      ['two-letter-words.html', 'Zweibuchstabenwörter für Scrabble', 'Alle gültigen Zweibuchstabenwörter, nach Anfangsbuchstaben mit Punkten.'],
      ['words-with-q-without-u.html', 'Wörter mit Q ohne U', 'Alle Q-Wörter ohne U aus unserem Wörterbuch, damit kein Q liegen bleibt.'],
      ['high-scoring-j-x-z-words.html', 'Punktstarke J-, X- und Z-Wörter', 'Kurze Wörter mit den 8- und 10-Punkte-Steinen.'],
      ['scrabble-strategy-guide.html', 'Scrabble-Strategieratgeber', 'Bänkchenbalance, Bingos, Haken, Bonusfelder und Endspiel.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble gegen Words With Friends', 'Buchstabenwerte, Spielfelder, Boni und Wörterbücher im Vergleich.'],
      ['how-to-solve-anagrams.html', 'Anagramme schneller lösen', 'Bewährte Techniken zum Entschlüsseln von Buchstaben, mit Beispielen.'],
      ['wordscapes-tips.html', 'Tipps für Wordscapes', 'Praktische Wege, Level schneller zu schaffen und Bonuswörter zu finden.'],
      ['word-list-explained.html', 'Unsere Wortliste erklärt', 'Woher unser Wörterbuch stammt und wie es sich von offiziellen Listen unterscheidet.'],
      ['wordfeud-tile-values.html', 'Wordfeud-Buchstabenwerte', 'Die offiziellen Wordfeud-Werte neben Scrabble und Words With Friends.'],
      ['word-cookies-guide.html', 'Tipps für Word Cookies', 'Gewohnheiten, um Level schneller zu schaffen und Buchstaben zu prüfen.']
    ],
    faq: [
      ['Wie entschlüssele ich Buchstaben zu Wörtern?', 'Gib deine Buchstaben in das Feld oben auf der Seite ein. Der Löser vergleicht sie mit rund 168.000 Wörtern und zeigt jedes mögliche Wort, das längste und punktreichste zuerst. Die Liste aktualisiert sich beim Tippen.'],
      ['Wie funktionieren Joker?', 'Gib ? oder * für jeden Joker ein. Ein Joker steht für jeden beliebigen Buchstaben, daher findet ?A? Wörter wie CAT, BAD und EAR. In Scrabble und Words With Friends zählt ein Joker null Punkte, und der Löser macht es genauso.'],
      ['Worin unterscheiden sich die Modi Scrabble und Words With Friends?', 'Die Spiele vergeben unterschiedliche Buchstabenwerte. Das Q zählt in beiden 10, das H jedoch 4 in Scrabble und 3 in Words With Friends, das U 1 in Scrabble und 2 in Words With Friends. Wähle dein Spiel, und die Punkte neben jedem Wort ändern sich.'],
      ['Kann ich Wörter finden, die mit einem bestimmten Buchstaben beginnen oder enden?', 'Ja. Nutze die Felder Beginnt mit, Endet auf und Enthält unter den Spiel-Tabs. Du kannst außerdem Alle Buchstaben verwenden anhaken, um nur echte Anagramme zu sehen, und nach Länge filtern.'],
      ['Welches Wörterbuch nutzt der Löser?', 'Standardmäßig ENABLE, eine offene Liste mit rund 168.000 Wörtern. Das Menü Wortliste bietet zusätzlich eine Liste alltäglicher Wörter und eine Liste britischer Schreibweisen. Keine davon ist ein offizielles Scrabble-Wörterbuch – prüfe strittige Wörter immer selbst.'],
      ['Funktioniert der Löser für Wordfeud und Word Cookies?', 'Ja. Wähle den Wordfeud-Tab für die offiziellen englischen Werte und den 40-Punkte-Bonus oder Word Cookies für Wörter mit drei oder mehr Buchstaben. Jedes Spiel hat sein eigenes Wörterbuch, ein seltenes Wort kann also im einen gelten und im anderen nicht.'],
      ['Was ist die Liste alltäglicher Wörter?', 'Eine kürzere Liste gebräuchlicher englischer Wörter, erstellt aus den freien SCOWL-Listen und begrenzt auf Wörter, die auch in ENABLE stehen. Praktisch für Gelegenheitsrätsel. Für Scrabble mit obskuren Wörtern schalte wieder auf die vollständige Liste um.'],
      ['Was bringt die Liste britischer Schreibweisen?', 'Sie ergänzt britische Schreibweisen wie colour, centre und realise zur vollständigen ENABLE-Liste, mithilfe der freien SCOWL-Listen. Hilfreich bei Rätseln in britischem Englisch. Es ist nicht die offizielle Collins-Liste, prüfe strittige Wörter also selbst.'],
      ['Werden meine Daten an einen Server gesendet?', 'Die eingegebenen Buchstaben werden nicht hochgeladen: Die Suche läuft vollständig im Browser. Die Website sendet nur eine anonyme Zählung der Seitenaufrufe an GoatCounter, das keine Cookies setzt und keine personenbezogenen Daten erhebt. Beim Antippen eines Wortes kann die Bedeutung bei einem kostenlosen Wörterbuchdienst von Drittanbietern abgerufen werden. Details stehen in der Datenschutzerklärung.'],
      ['Was ist der Wordscapes-Modus?', 'Wordscapes akzeptiert Wörter mit drei oder mehr Buchstaben, daher blendet dieser Modus Zweibuchstabenwörter aus und sortiert nach Länge. Der Anagramm-Modus zeigt nur Wörter, die alle deine Buchstaben verwenden.']
    ],
    foot: 'Nicht mit Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies oder Wordscapes verbunden; alle Marken gehören ihren Inhabern.',
    ui: {
      'Word list': 'Wortliste',
      'Full list (ENABLE, about 168,000 words)': 'Vollständige Liste (ENABLE, ca. 168.000 Wörter)',
      'Everyday words (common words only, smaller list)': 'Alltagswörter (nur gebräuchliche Wörter)',
      'UK spellings added (ENABLE plus British spellings)': 'Britische Schreibweisen ergänzt (ENABLE plus Britisch)',
      'Starts with': 'Beginnt mit',
      'Ends with': 'Endet auf',
      'Contains': 'Enthält',
      'Use all letters': 'Alle Buchstaben verwenden',
      'LETTERS': 'BUCHSTABEN'
    },
    switchLabel: 'Sprache',
    points: 'Punkte',
    length: 'Länge',
    az: 'A–Z'
  },

  pt: {
    title: 'Desembaralhador de palavras e solucionador de anagramas | LetterLoom',
    desc: 'Desembaralhador de palavras e anagramas grátis: escreva as suas letras, use ? para curingas e veja todas as palavras jogáveis com pontos de Scrabble e Wordfeud.',
    h1: 'Desembaralhador de palavras e anagramas',
    sub: 'Use <b>?</b> ou <b>*</b> para curingas. Os resultados atualizam-se enquanto escreve.',
    notice: 'Esta página está disponível apenas em inglês por enquanto.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">Como usar o desembaralhador</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>Escreva as letras do seu suporte ou do puzzle. Use <b>?</b> ou <b>*</b> para curingas.</li><li>Escolha um separador de jogo: Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies ou Anagramas.</li><li>Reduza a lista com um filtro de comprimento ou com os campos Começa por, Termina em e Contém.</li><li>Toque numa palavra para ver os valores das letras e uma definição curta.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Como funciona o solucionador</h2>' +
      '<p class="mt-2">As suas letras são comparadas no navegador com uma lista de cerca de 168 000 palavras: as suas letras nunca são enviadas para um servidor e os resultados aparecem em milissegundos. Cada curinga pode valer por qualquer letra e vale zero pontos. Os modos Scrabble e Words With Friends ordenam por valor das letras, o Wordscapes mostra palavras de três letras ou mais e o modo Anagramas lista apenas palavras que usam todas as letras.</p>' +
      '<p class="mt-2">A lista de palavras é a ENABLE, um dicionário aberto. É muito parecida com as listas oficiais de Scrabble, mas não é idêntica, por isso confirme as palavras duvidosas no dicionário do seu jogo.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Dicas para pontuar mais</h2>' +
      '<p class="mt-2">Procure letras de alto valor (J, Q, X, Z) em casas especiais e mantenha um suporte equilibrado de vogais e consoantes. Palavras curtas com Q sem U, ou palavras de duas letras junto a peças já no tabuleiro, costumam valer mais do que palavras longas. Usar as sete peças no Scrabble dá 50 pontos de bónus, por isso veja o separador Anagramas quando o suporte parecer promissor.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Estratégia de Scrabble e Words With Friends em resumo</h2>' +
      '<p class="mt-2">Equilibre o suporte, guarde letras flexíveis como S, E, R e T e evite letras repetidas ou um Q sem U. Coloque as letras pesadas (J, X, Z, Q) em casas de letra onde formem duas palavras e aprenda as palavras de duas letras para jogar em paralelo com as peças do tabuleiro. Procure palavras de sete letras quando o suporte permitir: 50 pontos de bónus no Scrabble e menos no Words With Friends. Leia o <a href="scrabble-strategy-guide.html" style="text-decoration:underline">guia de estratégia de Scrabble</a> ou veja <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">as diferenças entre os dois jogos</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Créditos da lista de palavras</h2><p class="mt-2">Listas de palavras: ENABLE (domínio público) e SCOWL, copyright 2000-2016 Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">Todos os créditos e licenças</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Sobre a nossa lista de palavras</h2>' +
      '<p class="mt-2">O solucionador usa a ENABLE, uma lista de cerca de 168 500 palavras de duas a quinze letras, com alguns acrescentos modernos como QI, ZA e OK. É ampla e rápida, mas não é idêntica aos dicionários oficiais de Scrabble, que incluem palavras mais recentes. O menu Lista de palavras também oferece uma lista de palavras do dia a dia e uma lista de grafias britânicas, ambas baseadas nas listas gratuitas SCOWL. <a href="word-list-explained.html" style="text-decoration:underline">Leia como a nossa lista se compara</a> às oficiais.</p>',
    toolsTitle: 'Mais ferramentas de palavras grátis',
    guidesTitle: 'Guias e listas de palavras',
    faqTitle: 'Perguntas frequentes',
    tools: [
      ['spelling-bee-solver.html', 'Solucionador Spelling Bee', 'Todas as palavras e o pangrama das sete letras, com pontos.'],
      ['quordle-solver.html', 'Solucionador Quordle', 'Acompanhe quatro tabuleiros ao mesmo tempo e encontre o melhor palpite comum.'],
      ['wordle-solver.html', 'Solucionador Wordle e ajuda para palavras cruzadas', 'Introduza letras verdes, amarelas e cinzentas e receba palavras ordenadas.'],
      ['word-checker.html', 'Verificador de palavras Scrabble', 'Validade, pontos nos dois jogos, definição, ganchos e anagramas.'],
      ['bingo-finder.html', 'Localizador de bingos', 'Encontre palavras de sete e oito letras e a peça que as completa.'],
      ['daily-rack.html', 'Puzzle diário de suporte', 'Todos os dias um novo suporte de sete peças, sempre com um bingo.']
    ],
    guides: [
      ['two-letter-words.html', 'Palavras de duas letras para Scrabble', 'Todas as palavras válidas de duas letras, por letra inicial e com pontos.'],
      ['words-with-q-without-u.html', 'Palavras com Q sem U', 'Todas as palavras com Q e sem U do dicionário, para a Q nunca ficar parada.'],
      ['high-scoring-j-x-z-words.html', 'Palavras J, X e Z de pontuação alta', 'Palavras curtas com as peças de 8 e 10 pontos.'],
      ['scrabble-strategy-guide.html', 'Guia de estratégia de Scrabble', 'Equilíbrio do suporte, bingos, ganchos, casas especiais e fim de jogo.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble contra Words With Friends', 'Valores das letras, tabuleiros, bónus e dicionários comparados.'],
      ['how-to-solve-anagrams.html', 'Resolver anagramas mais depressa', 'Técnicas comprovadas para desembaralhar letras, com exemplos.'],
      ['wordscapes-tips.html', 'Dicas para Wordscapes', 'Formas práticas de passar níveis mais depressa e encontrar palavras bónus.'],
      ['word-list-explained.html', 'A nossa lista de palavras explicada', 'De onde vem o nosso dicionário e em que difere das listas oficiais.'],
      ['wordfeud-tile-values.html', 'Valores das peças no Wordfeud', 'Os valores oficiais do Wordfeud ao lado de Scrabble e Words With Friends.'],
      ['word-cookies-guide.html', 'Dicas para Word Cookies', 'Hábitos para passar níveis mais depressa e verificar as suas letras.']
    ],
    faq: [
      ['Como desembaralho letras para formar palavras?', 'Escreva as suas letras na caixa no topo da página. O solucionador compara-as com cerca de 168 000 palavras e mostra todas as que pode formar, primeiro as mais longas e as de maior pontuação. A lista atualiza-se enquanto escreve.'],
      ['Como funcionam os curingas?', 'Escreva ? ou * por cada curinga. Um curinga pode valer por qualquer letra, por isso ?A? encontra palavras como CAT, BAD e EAR. No Scrabble e no Words With Friends um curinga vale zero pontos, e o solucionador reflete isso.'],
      ['Qual é a diferença entre os modos Scrabble e Words With Friends?', 'Os jogos usam valores diferentes. O Q vale 10 nos dois, mas o H vale 4 no Scrabble e 3 no Words With Friends, e o U vale 1 no Scrabble e 2 no Words With Friends. Escolha o seu jogo e os pontos ao lado de cada palavra mudam.'],
      ['Posso encontrar palavras que começam ou terminam por uma letra?', 'Sim. Use os campos Começa por, Termina em e Contém por baixo dos separadores de jogo. Também pode marcar Usar todas as letras para ver apenas anagramas reais e tocar num filtro de comprimento.'],
      ['Que dicionário usa o solucionador?', 'Por omissão, a ENABLE, uma lista aberta de cerca de 168 000 palavras. O menu Lista de palavras também oferece uma lista de palavras do dia a dia e uma de grafias britânicas. Nenhuma é um dicionário oficial de Scrabble, por isso confirme sempre as palavras duvidosas.'],
      ['Funciona para Wordfeud e Word Cookies?', 'Sim. Escolha o separador Wordfeud para os valores oficiais ingleses e o bónus de 40 pontos, ou Word Cookies para palavras de três letras ou mais. Cada jogo tem o seu dicionário, por isso uma palavra rara pode valer num e não no outro.'],
      ['O que é a lista de palavras do dia a dia?', 'É uma lista mais curta de palavras inglesas comuns, criada a partir das listas gratuitas SCOWL e limitada a palavras que também estão na ENABLE. Útil para puzzles casuais. Volte à lista completa para o Scrabble, onde palavras obscuras são permitidas.'],
      ['O que acrescenta a lista de grafias britânicas?', 'Acrescenta grafias britânicas como colour, centre e realise à lista ENABLE completa, usando as listas gratuitas SCOWL. Ajuda em puzzles de inglês britânico. Não é a lista oficial Collins, por isso confirme as palavras duvidosas.'],
      ['Os meus dados são enviados para um servidor?', 'As letras escritas não são enviadas: todo o cálculo acontece no navegador. O site envia apenas uma contagem anónima de visualizações de páginas ao GoatCounter, que não define cookies e não recolhe dados pessoais. Ao tocar numa palavra, a definição pode ser pedida a um serviço de dicionário gratuito de terceiros. Consulte a Política de Privacidade para mais detalhes.'],
      ['O que é o modo Wordscapes?', 'O Wordscapes aceita palavras de três letras ou mais, por isso este modo esconde as de duas letras e ordena por comprimento. O modo Anagramas mostra apenas palavras que usam todas as suas letras.']
    ],
    foot: 'Sem afiliação com Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies ou Wordscapes; todas as marcas pertencem aos respetivos proprietários.',
    ui: {
      'Word list': 'Lista de palavras',
      'Full list (ENABLE, about 168,000 words)': 'Lista completa (ENABLE, cerca de 168 000 palavras)',
      'Everyday words (common words only, smaller list)': 'Palavras do dia a dia (apenas comuns)',
      'UK spellings added (ENABLE plus British spellings)': 'Grafias britânicas acrescentadas (ENABLE e britânico)',
      'Starts with': 'Começa por',
      'Ends with': 'Termina em',
      'Contains': 'Contém',
      'Use all letters': 'Usar todas as letras',
      'LETTERS': 'LETRAS'
    },
    switchLabel: 'Idioma',
    points: 'Pontos',
    length: 'Comprimento',
    az: 'A–Z'
  },

  it: {
    title: 'Risolvi parole e anagrammi gratis | LetterLoom',
    desc: 'Risolvi parole e anagrammi gratis: inserisci le tue lettere, usa ? per i jolly e vedi subito tutte le parole giocabili con i punti di Scrabble e Wordfeud.',
    h1: 'Risolvi parole e anagrammi',
    sub: 'Usa <b>?</b> o <b>*</b> per i jolly. I risultati si aggiornano mentre digiti.',
    notice: 'Questa pagina per ora è disponibile solo in inglese.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">Come usare il risolutore di parole</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>Inserisci le lettere del tuo rastrello o del puzzle. Usa <b>?</b> o <b>*</b> per i jolly.</li><li>Scegli una scheda di gioco: Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies o Anagrammi.</li><li>Restringi la lista con un filtro di lunghezza o con i campi Inizia con, Finisce con e Contiene.</li><li>Tocca una parola per vedere i valori delle lettere e una breve definizione.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Come funziona il risolutore</h2>' +
      '<p class="mt-2">Le tue lettere vengono confrontate nel browser con una lista di circa 168.000 parole: le tue lettere non vengono mai inviate a un server e i risultati arrivano in pochi millisecondi. Ogni jolly può valere per qualsiasi lettera e vale zero punti. Le modalità Scrabble e Words With Friends ordinano per valore delle lettere, Wordscapes mostra parole di tre lettere o più e la modalità Anagrammi elenca solo parole che usano tutte le lettere.</p>' +
      '<p class="mt-2">La lista di parole è ENABLE, un dizionario aperto. È molto simile alle liste ufficiali di Scrabble ma non identica, quindi controlla le parole contestate nel dizionario del tuo gioco.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Consigli per segnare di più</h2>' +
      '<p class="mt-2">Cerca le lettere di alto valore (J, Q, X, Z) sulle caselle bonus e mantieni un rastrello equilibrato tra vocali e consonanti. Le parole corte con una Q senza U, o le parole di due lettere accanto a lettere già sul tabellone, spesso valgono più delle parole lunghe. Usare tutte e sette le lettere a Scrabble dà 50 punti bonus: dai un\'occhiata alla scheda Anagrammi quando il rastrello è promettente.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Strategia Scrabble e Words With Friends in breve</h2>' +
      '<p class="mt-2">Equilibra il rastrello, conserva lettere flessibili come S, E, R e T ed evita doppioni o una Q senza U. Metti le lettere pesanti (J, X, Z, Q) sulle caselle lettera dove formano due parole e impara le parole di due lettere per giocare in parallelo alle lettere sul tabellone. Cerca parole da sette lettere quando il rastrello lo permette: 50 punti bonus a Scrabble, meno a Words With Friends. Leggi la <a href="scrabble-strategy-guide.html" style="text-decoration:underline">guida strategica di Scrabble</a> o scopri <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">le differenze tra i due giochi</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Crediti della lista di parole</h2><p class="mt-2">Liste di parole: ENABLE (pubblico dominio) e SCOWL, copyright 2000-2016 Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">Tutti i crediti e le licenze</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">La nostra lista di parole</h2>' +
      '<p class="mt-2">Il risolutore usa ENABLE, una lista di circa 168.500 parole da due a quindici lettere, con alcune aggiunte moderne come QI, ZA e OK. È ampia e veloce, ma non identica ai dizionari ufficiali di Scrabble, che contengono parole più recenti. Il menu Lista di parole offre anche una lista di parole comuni e una di grafie britanniche, entrambe basate sulle liste gratuite SCOWL. <a href="word-list-explained.html" style="text-decoration:underline">Scopri come si confronta la nostra lista</a> con quelle ufficiali.</p>',
    toolsTitle: 'Altri strumenti gratuiti per le parole',
    guidesTitle: 'Guide e liste di parole',
    faqTitle: 'Domande frequenti',
    tools: [
      ['spelling-bee-solver.html', 'Risolutore Spelling Bee', 'Tutte le parole e il pangramma delle sette lettere, con i punti.'],
      ['quordle-solver.html', 'Risolutore Quordle', 'Segui quattro tabelloni insieme e trova il miglior tentativo comune.'],
      ['wordle-solver.html', 'Risolutore Wordle e aiuto per cruciverba', 'Inserisci lettere verdi, gialle e grigie e ottieni parole ordinate.'],
      ['word-checker.html', 'Verificatore di parole Scrabble', 'Validità, punti nei due giochi, definizione, agganci e anagrammi.'],
      ['bingo-finder.html', 'Cercatore di bingo', 'Trova parole di sette e otto lettere e la lettera che le completa.'],
      ['daily-rack.html', 'Puzzle giornaliero del rastrello', 'Ogni giorno un nuovo rastrello di sette lettere, sempre con un bingo.']
    ],
    guides: [
      ['two-letter-words.html', 'Parole di due lettere per Scrabble', 'Tutte le parole valide di due lettere, per lettera iniziale e con i punti.'],
      ['words-with-q-without-u.html', 'Parole con Q senza U', 'Tutte le parole con Q e senza U del dizionario, per non lasciare mai ferma una Q.'],
      ['high-scoring-j-x-z-words.html', 'Parole J, X e Z di alto punteggio', 'Parole corte con le lettere da 8 e 10 punti.'],
      ['scrabble-strategy-guide.html', 'Guida strategica di Scrabble', 'Equilibrio del rastrello, bingo, agganci, caselle bonus e finale.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble contro Words With Friends', 'Valori delle lettere, tabelloni, bonus e dizionari a confronto.'],
      ['how-to-solve-anagrams.html', 'Risolvere gli anagrammi più in fretta', 'Tecniche collaudate per scomporre le lettere, con esempi.'],
      ['wordscapes-tips.html', 'Consigli per Wordscapes', 'Modi pratici per superare i livelli più in fretta e trovare parole bonus.'],
      ['word-list-explained.html', 'La nostra lista di parole spiegata', 'Da dove viene il nostro dizionario e in cosa differisce dalle liste ufficiali.'],
      ['wordfeud-tile-values.html', 'Valori delle lettere in Wordfeud', 'I valori ufficiali di Wordfeud accanto a Scrabble e Words With Friends.'],
      ['word-cookies-guide.html', 'Consigli per Word Cookies', 'Abitudini per superare i livelli più in fretta e controllare le lettere.']
    ],
    faq: [
      ['Come scompongo le lettere in parole?', 'Inserisci le lettere nella casella in alto. Il risolutore le confronta con circa 168.000 parole e mostra tutte quelle che puoi formare, prima le più lunghe e quelle che valgono di più. La lista si aggiorna mentre digiti.'],
      ['Come funzionano i jolly?', 'Inserisci ? o * per ogni jolly. Un jolly può valere per qualsiasi lettera, quindi ?A? trova parole come CAT, BAD ed EAR. A Scrabble e Words With Friends un jolly vale zero punti, e il risolutore lo rispecchia.'],
      ['Qual è la differenza tra le modalità Scrabble e Words With Friends?', 'I due giochi usano valori diversi. La Q vale 10 in entrambi, ma la H vale 4 a Scrabble e 3 a Words With Friends, e la U vale 1 a Scrabble e 2 a Words With Friends. Scegli il tuo gioco e i punti accanto a ogni parola cambiano.'],
      ['Posso trovare parole che iniziano o finiscono con una certa lettera?', 'Sì. Usa i campi Inizia con, Finisce con e Contiene sotto le schede di gioco. Puoi anche selezionare Usa tutte le lettere per vedere solo anagrammi veri e toccare un filtro di lunghezza.'],
      ['Quale dizionario usa il risolutore?', 'Per impostazione predefinita ENABLE, una lista aperta di circa 168.000 parole. Il menu Lista di parole offre anche una lista di parole comuni e una di grafie britanniche. Nessuna è un dizionario ufficiale di Scrabble, quindi controlla sempre le parole contestate.'],
      ['Funziona per Wordfeud e Word Cookies?', 'Sì. Scegli la scheda Wordfeud per i valori ufficiali inglesi e il bonus di 40 punti, oppure Word Cookies per parole di tre lettere o più. Ogni gioco ha il proprio dizionario, quindi una parola rara può valere in uno e non nell\'altro.'],
      ['Che cos\'è la lista di parole comuni?', 'È una lista più breve di parole inglesi comuni, creata dalle liste gratuite SCOWL e limitata alle parole presenti anche in ENABLE. Utile per i puzzle occasionali. Torna alla lista completa per lo Scrabble, dove sono ammesse parole oscure.'],
      ['Che cosa aggiunge la lista di grafie britanniche?', 'Aggiunge grafie britanniche come colour, centre e realise alla lista ENABLE completa, usando le liste gratuite SCOWL. Utile per i puzzle in inglese britannico. Non è la lista ufficiale Collins, quindi controlla le parole contestate.'],
      ['I miei dati vengono inviati a un server?', 'Le lettere digitate non vengono caricate: tutto il calcolo avviene nel browser. Il sito invia solo un conteggio anonimo delle visualizzazioni delle pagine a GoatCounter, che non imposta cookie e non raccoglie dati personali. Toccando una parola, la definizione può essere richiesta a un servizio di dizionario gratuito di terze parti. Vedi l\'Informativa sulla privacy per i dettagli.'],
      ['Che cos\'è la modalità Wordscapes?', 'Wordscapes accetta parole di tre lettere o più, quindi questa modalità nasconde le parole di due lettere e ordina per lunghezza. La modalità Anagrammi mostra solo parole che usano tutte le tue lettere.']
    ],
    foot: 'Non affiliato a Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies o Wordscapes; tutti i marchi appartengono ai rispettivi proprietari.',
    ui: {
      'Word list': 'Lista di parole',
      'Full list (ENABLE, about 168,000 words)': 'Lista completa (ENABLE, circa 168.000 parole)',
      'Everyday words (common words only, smaller list)': 'Parole comuni (solo parole usuali)',
      'UK spellings added (ENABLE plus British spellings)': 'Grafie britanniche aggiunte (ENABLE e britannico)',
      'Starts with': 'Inizia con',
      'Ends with': 'Finisce con',
      'Contains': 'Contiene',
      'Use all letters': 'Usa tutte le lettere',
      'LETTERS': 'LETTERE'
    },
    switchLabel: 'Lingua',
    points: 'Punti',
    length: 'Lunghezza',
    az: 'A–Z'
  },

  ja: {
    title: '無料の単語並べ替え＆アナグラム解決ツール | LetterLoom',
    desc: '無料の単語並べ替え・アナグラム解決ツール。手持ちの文字を入力し、空白タイルには ? を使うと、Scrabble や Wordfeud の得点付きですべての単語がすぐに表示されます。',
    h1: '単語並べ替え＆アナグラム解決',
    sub: '空白タイルには <b>?</b> または <b>*</b> を使います。入力するたびに結果が更新されます。',
    notice: 'このページは現在英語のみで提供されています。',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">単語並べ替えツールの使い方</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>手持ちのラックやパズルの文字を入力します。空白タイルには <b>?</b> または <b>*</b> を使います。</li><li>ゲームタブ（Scrabble、Words With Friends、Wordfeud、Wordscapes、Word Cookies、アナグラム）を選びます。</li><li>文字数フィルターや「〜で始まる」「〜で終わる」「〜を含む」で絞り込みます。</li><li>単語をタップすると、文字の得点と簡単な意味が表示されます。</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">解決ツールの仕組み</h2>' +
      '<p class="mt-2">入力した文字はブラウザ内で約168,000語のリストと照合されます。入力した文字がサーバーに送信されることはなく、結果は数ミリ秒で表示されます。空白タイルはどの文字にもなり得て、0点として扱われます。Scrabble と Words With Friends モードでは文字の得点順、Wordscapes では3文字以上の単語、アナグラムモードではすべての文字を使う単語だけを表示します。</p>' +
      '<p class="mt-2">単語リストはオープンな辞書 ENABLE を使用しています。公式の Scrabble リストに近いものの同一ではないため、疑わしい単語はお使いのゲームの辞書で確認してください。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">高得点のコツ</h2>' +
      '<p class="mt-2">J、Q、X、Z などの高得点文字をボーナスマスに置き、母音と子音のバランスを保ちましょう。U のない Q を使う短い単語や、すでに置かれたタイルの横に置く2文字単語は、長い単語より高得点になることがよくあります。Scrabble で7文字すべてを使うと50点のボーナスが付くので、ラックが良さそうならアナグラムタブを確認してください。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Scrabble と Words With Friends の戦略（要点）</h2>' +
      '<p class="mt-2">ラックのバランスを保ち、S、E、R、T のような柔軟な文字を残し、同じ文字の重複や U のない Q を避けます。重い文字（J、X、Z、Q）は2つの単語を作れる文字ボーナスマスに置き、2文字単語を覚えてボード上のタイルと並行して置けるようにしましょう。ラックが許せば7文字のビンゴを狙います（Scrabble は50点、Words With Friends はより少なめ）。詳しくは<a href="scrabble-strategy-guide.html" style="text-decoration:underline">Scrabble 戦略ガイド</a>や<a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">2つのゲームの違い</a>をご覧ください。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">単語リストのクレジット</h2><p class="mt-2">単語リスト：ENABLE（パブリックドメイン）および SCOWL、Copyright 2000-2016 Kevin Atkinson。<a href="credits.html" style="text-decoration:underline">クレジットとライセンスの全文</a>。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">単語リストについて</h2>' +
      '<p class="mt-2">解決ツールは、2〜15文字の約168,500語を収録した ENABLE に、QI、ZA、OK などの現代的な語を少し加えたリストを使っています。大規模で高速ですが、より新しい語を含む公式の Scrabble 辞書とは同一ではありません。単語リストメニューには、無料の SCOWL リストをもとにした日常語リストとイギリス綴りリストもあります。<a href="word-list-explained.html" style="text-decoration:underline">公式リストとの違い</a>もご覧ください。</p>',
    toolsTitle: 'その他の無料単語ツール',
    guidesTitle: 'ガイドと単語リスト',
    faqTitle: 'よくある質問',
    tools: [
      ['spelling-bee-solver.html', 'Spelling Bee 解決ツール', '7文字で作れる全単語とパングラムを、得点付きで表示します。'],
      ['quordle-solver.html', 'Quordle 解決ツール', '4つのボードを同時に追い、最適な共通の推測を提示します。'],
      ['wordle-solver.html', 'Wordle 解決ツールとクロスワード補助', '緑・黄・灰色の文字を入力すると、候補の単語を順に表示します。'],
      ['word-checker.html', 'Scrabble 単語チェッカー', '有効性、両ゲームの得点、意味、フック、アナグラムを確認できます。'],
      ['bingo-finder.html', 'ビンゴ検索', '7文字・8文字の単語と、それを完成させるタイルを探します。'],
      ['daily-rack.html', '毎日のラックパズル', '毎日新しい7枚のラック。必ずビンゴが1つ隠れています。']
    ],
    guides: [
      ['two-letter-words.html', 'Scrabble の2文字単語', '有効な2文字単語をすべて、最初の文字別に得点付きで掲載。'],
      ['words-with-q-without-u.html', 'U のない Q の単語', '辞書にある U なしの Q 単語をすべて掲載。Q を持て余しません。'],
      ['high-scoring-j-x-z-words.html', '高得点の J・X・Z 単語', '8点・10点タイルを使った短い単語。'],
      ['scrabble-strategy-guide.html', 'Scrabble 戦略ガイド', 'ラックのバランス、ビンゴ、フック、ボーナスマス、終盤の戦い方。'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble と Words With Friends の比較', '文字の得点、ボード、ボーナス、辞書の違いを比較。'],
      ['how-to-solve-anagrams.html', 'アナグラムを速く解く', '文字を並べ替える実証済みのコツを例つきで紹介。'],
      ['wordscapes-tips.html', 'Wordscapes のコツ', 'レベルを早く進め、ボーナス単語を見つける実践的な方法。'],
      ['word-list-explained.html', '単語リストの説明', '辞書の出典と、公式リストとの違いを解説。'],
      ['wordfeud-tile-values.html', 'Wordfeud の文字得点', 'Wordfeud の公式得点を Scrabble と Words With Friends と比較。'],
      ['word-cookies-guide.html', 'Word Cookies のコツ', 'レベルを早く進め、手持ちの文字を確認する習慣。']
    ],
    faq: [
      ['文字を並べ替えて単語にするには？', 'ページ上部の入力欄に文字を入力してください。約168,000語と照合し、作れる単語をすべて、長い順・高得点順に表示します。入力中もリストが更新されます。'],
      ['空白タイルやワイルドカードはどう使いますか？', '空白タイル1枚につき ? または * を入力します。空白はどの文字にもなれるので、?A? で CAT、BAD、EAR などが見つかります。Scrabble と Words With Friends では空白は0点で、ツールも同じように計算します。'],
      ['Scrabble モードと Words With Friends モードの違いは？', '2つのゲームは文字の得点が異なります。Q はどちらも10点ですが、H は Scrabble で4点、Words With Friends で3点、U は Scrabble で1点、Words With Friends で2点です。ゲームを選ぶと各単語の得点が切り替わります。'],
      ['特定の文字で始まる・終わる単語を探せますか？', 'はい。ゲームタブの下にある「〜で始まる」「〜で終わる」「〜を含む」を使います。「すべての文字を使う」にチェックすると本当のアナグラムだけを表示でき、文字数でも絞り込めます。'],
      ['どの辞書を使っていますか？', '標準では約168,000語のオープンなリスト ENABLE を使用します。単語リストメニューには日常語リストとイギリス綴りリストもあります。いずれも公式の Scrabble 辞書ではないため、疑わしい単語は必ずご自身で確認してください。'],
      ['Wordfeud や Word Cookies でも使えますか？', 'はい。Wordfeud タブでは英語版の公式得点と40点ボーナス、Word Cookies では3文字以上の単語を扱います。ゲームごとに辞書が異なるため、片方だけに存在する珍しい単語もあります。'],
      ['日常語リストとは何ですか？', '無料の SCOWL リストから作り、ENABLE にも含まれる語だけに絞った、短めの英単語リストです。カジュアルなパズル向けです。珍しい語も使える Scrabble では、完全なリストに戻してください。'],
      ['イギリス綴りリストは何を追加しますか？', 'colour、centre、realise のようなイギリス綴りを、無料の SCOWL リストを使って ENABLE の完全なリストに追加します。イギリス英語のパズルに便利です。公式の Collins リストではないため、疑わしい単語は確認してください。'],
      ['入力したデータはサーバーに送られますか？', '入力した文字はアップロードされません。処理はすべてブラウザ内で行われます。サイトはページ表示回数の匿名の集計だけを GoatCounter に送ります。GoatCounter は Cookie を設定せず、個人データも収集しません。単語をタップした際に、無料の外部辞書サービスへ意味を問い合わせることがあります。詳細はプライバシーポリシーをご覧ください。'],
      ['Wordscapes モードとは？', 'Wordscapes は3文字以上の単語を受け付けるため、このモードでは2文字単語を隠し、文字数順に並べます。アナグラムモードでは、すべての文字を使う単語だけを表示します。']
    ],
    foot: 'Scrabble、Hasbro、Mattel、Words With Friends、Wordfeud、Word Cookies、Wordscapes とは提携していません。各商標はそれぞれの所有者に帰属します。',
    ui: {
      'Word list': '単語リスト',
      'Full list (ENABLE, about 168,000 words)': '完全なリスト（ENABLE、約168,000語）',
      'Everyday words (common words only, smaller list)': '日常語（一般的な語のみ）',
      'UK spellings added (ENABLE plus British spellings)': 'イギリス綴りを追加（ENABLE＋英国式）',
      'Starts with': '〜で始まる',
      'Ends with': '〜で終わる',
      'Contains': '〜を含む',
      'Use all letters': 'すべての文字を使う',
      'LETTERS': '文字'
    },
    switchLabel: '言語',
    points: '得点',
    length: '文字数',
    az: 'A–Z'
  },

  ko: {
    title: '무료 단어 재배열 및 애너그램 해결 도구 | LetterLoom',
    desc: '무료 단어 재배열·애너그램 해결 도구입니다. 글자를 입력하고 빈 타일에는 ?를 쓰면 Scrabble과 Wordfeud 점수와 함께 모든 단어가 바로 표시됩니다.',
    h1: '단어 재배열 및 애너그램 해결',
    sub: '빈 타일에는 <b>?</b> 또는 <b>*</b>를 사용하세요. 입력하는 동안 결과가 갱신됩니다.',
    notice: '이 페이지는 현재 영어로만 제공됩니다.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">단어 재배열 도구 사용법</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>랙이나 퍼즐의 글자를 입력합니다. 빈 타일에는 <b>?</b> 또는 <b>*</b>를 사용하세요.</li><li>게임 탭(Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies, 애너그램)을 선택합니다.</li><li>글자 수 필터나 시작 글자, 끝 글자, 포함 글자 입력란으로 목록을 좁힙니다.</li><li>단어를 탭하면 글자 점수와 짧은 뜻이 표시됩니다.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">해결 도구의 원리</h2>' +
      '<p class="mt-2">입력한 글자는 브라우저 안에서 약 168,000개 단어 목록과 비교됩니다. 입력한 글자가 서버로 전송되는 일은 없으며 결과는 몇 밀리초 만에 표시됩니다. 빈 타일은 어떤 글자든 될 수 있고 0점으로 계산됩니다. Scrabble과 Words With Friends 모드는 글자 점수순, Wordscapes는 세 글자 이상, 애너그램 모드는 모든 글자를 사용하는 단어만 보여 줍니다.</p>' +
      '<p class="mt-2">단어 목록은 공개 사전인 ENABLE입니다. 공식 Scrabble 목록과 비슷하지만 완전히 같지는 않으므로 논란이 되는 단어는 사용 중인 게임의 사전에서 확인하세요.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">점수를 높이는 요령</h2>' +
      '<p class="mt-2">J, Q, X, Z처럼 점수가 높은 글자를 보너스 칸에 놓고 모음과 자음의 균형을 유지하세요. U 없이 쓰는 Q가 들어간 짧은 단어나 이미 놓인 타일 옆에 붙이는 두 글자 단어가 긴 단어보다 높은 점수를 내는 경우가 많습니다. Scrabble에서 일곱 글자를 모두 쓰면 50점 보너스가 있으니 랙이 좋아 보이면 애너그램 탭을 확인하세요.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Scrabble과 Words With Friends 전략 요약</h2>' +
      '<p class="mt-2">랙의 균형을 유지하고 S, E, R, T처럼 유연한 글자를 남기며 같은 글자가 겹치거나 U 없는 Q를 들고 있지 않도록 하세요. 무거운 글자(J, X, Z, Q)는 두 개의 단어를 만들 수 있는 글자 보너스 칸에 놓고, 두 글자 단어를 익혀 보드의 타일과 나란히 놓을 수 있게 하세요. 랙이 허락하면 일곱 글자 빙고를 노리세요(Scrabble 50점, Words With Friends는 더 적음). 자세한 내용은 <a href="scrabble-strategy-guide.html" style="text-decoration:underline">Scrabble 전략 가이드</a>와 <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">두 게임의 차이</a>를 참고하세요.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">단어 목록 출처</h2><p class="mt-2">단어 목록: ENABLE(퍼블릭 도메인) 및 SCOWL, Copyright 2000-2016 Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">전체 출처와 라이선스</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">단어 목록 안내</h2>' +
      '<p class="mt-2">해결 도구는 두 글자에서 열다섯 글자까지 약 168,500개 단어를 담은 ENABLE에 QI, ZA, OK 같은 현대어를 조금 더한 목록을 사용합니다. 규모가 크고 빠르지만 더 최근 단어를 담은 공식 Scrabble 사전과 완전히 같지는 않습니다. 단어 목록 메뉴에서는 무료 SCOWL 목록으로 만든 일상어 목록과 영국식 철자 목록도 제공합니다. <a href="word-list-explained.html" style="text-decoration:underline">공식 목록과의 차이</a>도 확인해 보세요.</p>',
    toolsTitle: '더 많은 무료 단어 도구',
    guidesTitle: '가이드와 단어 목록',
    faqTitle: '자주 묻는 질문',
    tools: [
      ['spelling-bee-solver.html', 'Spelling Bee 해결 도구', '일곱 글자로 만들 수 있는 모든 단어와 팬그램을 점수와 함께 보여 줍니다.'],
      ['quordle-solver.html', 'Quordle 해결 도구', '네 개의 보드를 동시에 추적하고 가장 좋은 공통 추측을 제시합니다.'],
      ['wordle-solver.html', 'Wordle 해결 도구 및 십자말풀이 도움', '초록, 노랑, 회색 글자를 입력하면 가능한 단어를 순위대로 보여 줍니다.'],
      ['word-checker.html', 'Scrabble 단어 검사기', '유효성, 두 게임의 점수, 뜻, 연결 글자, 애너그램을 확인합니다.'],
      ['bingo-finder.html', '빙고 찾기', '일곱 글자와 여덟 글자 단어, 그리고 이를 완성하는 타일을 찾습니다.'],
      ['daily-rack.html', '매일의 랙 퍼즐', '매일 새로운 일곱 타일 랙을 제공하며 언제나 빙고가 하나 숨어 있습니다.']
    ],
    guides: [
      ['two-letter-words.html', 'Scrabble 두 글자 단어', '유효한 두 글자 단어를 첫 글자별로 점수와 함께 정리했습니다.'],
      ['words-with-q-without-u.html', 'U 없는 Q 단어', '사전에 있는 U 없는 Q 단어를 모두 모아 Q를 남기지 않게 합니다.'],
      ['high-scoring-j-x-z-words.html', '고득점 J·X·Z 단어', '8점과 10점 타일을 쓴 짧은 단어들입니다.'],
      ['scrabble-strategy-guide.html', 'Scrabble 전략 가이드', '랙 균형, 빙고, 연결, 보너스 칸, 종반 운영을 다룹니다.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble와 Words With Friends 비교', '글자 점수, 보드, 보너스, 사전을 비교합니다.'],
      ['how-to-solve-anagrams.html', '애너그램을 더 빨리 풀기', '글자를 풀어내는 검증된 요령을 예시와 함께 소개합니다.'],
      ['wordscapes-tips.html', 'Wordscapes 요령', '레벨을 빨리 넘기고 보너스 단어를 찾는 실용적인 방법입니다.'],
      ['word-list-explained.html', '단어 목록 설명', '사전의 출처와 공식 목록과의 차이를 설명합니다.'],
      ['wordfeud-tile-values.html', 'Wordfeud 글자 점수', 'Wordfeud 공식 점수를 Scrabble, Words With Friends와 비교합니다.'],
      ['word-cookies-guide.html', 'Word Cookies 요령', '레벨을 빨리 넘기고 글자를 확인하는 습관을 소개합니다.']
    ],
    faq: [
      ['글자를 단어로 어떻게 재배열하나요?', '페이지 위쪽 입력란에 글자를 입력하세요. 약 168,000개 단어와 비교해 만들 수 있는 모든 단어를 긴 단어와 높은 점수 순으로 보여 줍니다. 입력하는 동안 목록이 갱신됩니다.'],
      ['빈 타일과 와일드카드는 어떻게 작동하나요?', '빈 타일마다 ? 또는 *를 입력하세요. 빈 타일은 어떤 글자도 될 수 있어 ?A?로 CAT, BAD, EAR 같은 단어를 찾습니다. Scrabble과 Words With Friends에서 빈 타일은 0점이며 도구도 같게 계산합니다.'],
      ['Scrabble 모드와 Words With Friends 모드의 차이는?', '두 게임은 글자 점수가 다릅니다. Q는 둘 다 10점이지만 H는 Scrabble 4점, Words With Friends 3점이고 U는 Scrabble 1점, Words With Friends 2점입니다. 게임을 고르면 각 단어의 점수가 바뀝니다.'],
      ['특정 글자로 시작하거나 끝나는 단어를 찾을 수 있나요?', '네. 게임 탭 아래의 시작 글자, 끝 글자, 포함 글자 입력란을 사용하세요. 모든 글자 사용에 체크하면 진짜 애너그램만 볼 수 있고 글자 수로도 걸러낼 수 있습니다.'],
      ['어떤 사전을 사용하나요?', '기본값은 약 168,000개 단어의 공개 목록 ENABLE입니다. 단어 목록 메뉴에는 일상어 목록과 영국식 철자 목록도 있습니다. 어느 것도 공식 Scrabble 사전이 아니므로 논란이 되는 단어는 직접 확인하세요.'],
      ['Wordfeud와 Word Cookies에서도 되나요?', '네. Wordfeud 탭은 영어 공식 점수와 40점 보너스를, Word Cookies는 세 글자 이상 단어를 다룹니다. 게임마다 사전이 달라 희귀 단어가 한쪽에서만 인정될 수 있습니다.'],
      ['일상어 목록은 무엇인가요?', '무료 SCOWL 목록으로 만들고 ENABLE에도 있는 단어로 제한한 짧은 영어 단어 목록입니다. 가벼운 퍼즐에 유용합니다. 희귀 단어도 허용되는 Scrabble에는 전체 목록으로 돌아가세요.'],
      ['영국식 철자 목록은 무엇을 더하나요?', 'colour, centre, realise 같은 영국식 철자를 무료 SCOWL 목록으로 ENABLE 전체 목록에 더합니다. 영국식 영어 퍼즐에 도움이 됩니다. 공식 Collins 목록이 아니므로 논란이 되는 단어는 확인하세요.'],
      ['입력한 데이터가 서버로 전송되나요?', '입력한 글자는 업로드되지 않습니다. 모든 계산은 브라우저에서 이루어집니다. 사이트는 페이지 조회수의 익명 합계만 GoatCounter로 보냅니다. GoatCounter는 쿠키를 설정하지 않고 개인정보도 수집하지 않습니다. 단어를 탭하면 무료 외부 사전 서비스에서 뜻을 가져올 수 있습니다. 자세한 내용은 개인정보 처리방침을 참고하세요.'],
      ['Wordscapes 모드는 무엇인가요?', 'Wordscapes는 세 글자 이상 단어를 허용하므로 이 모드는 두 글자 단어를 숨기고 길이순으로 정렬합니다. 애너그램 모드는 모든 글자를 사용하는 단어만 보여 줍니다.']
    ],
    foot: 'Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies, Wordscapes와 제휴 관계가 없으며 모든 상표는 각 소유자에게 있습니다.',
    ui: {
      'Word list': '단어 목록',
      'Full list (ENABLE, about 168,000 words)': '전체 목록(ENABLE, 약 168,000단어)',
      'Everyday words (common words only, smaller list)': '일상어(흔한 단어만)',
      'UK spellings added (ENABLE plus British spellings)': '영국식 철자 추가(ENABLE+영국식)',
      'Starts with': '시작 글자',
      'Ends with': '끝 글자',
      'Contains': '포함 글자',
      'Use all letters': '모든 글자 사용',
      'LETTERS': '글자'
    },
    switchLabel: '언어',
    points: '점수',
    length: '길이',
    az: 'A–Z'
  },

  ar: {
    title: 'فكّك الكلمات وحلّل الجناس مجانًا | LetterLoom',
    desc: 'أداة مجانية لفكّ الكلمات وحلّ الجناس: اكتب حروفك، واستخدم ? للقطع الفارغة، وشاهد كل الكلمات القابلة للعب مع نقاط Scrabble وWordfeud.',
    h1: 'فكّك الكلمات وحلّل الجناس',
    sub: 'استخدم <b>?</b> أو <b>*</b> للقطع الفارغة. تتحدّث النتائج أثناء الكتابة.',
    notice: 'هذه الصفحة متاحة بالإنجليزية فقط في الوقت الحالي.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">كيف تستخدم أداة فكّ الكلمات</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>اكتب حروف رفّك أو أحجيةك. استخدم <b>?</b> أو <b>*</b> للقطع الفارغة.</li><li>اختر تبويب اللعبة: Scrabble أو Words With Friends أو Wordfeud أو Wordscapes أو Word Cookies أو الجناس.</li><li>ضيّق القائمة بمرشّح عدد الحروف أو بحقول يبدأ بـ وينتهي بـ ويحتوي على.</li><li>اضغط على أي كلمة لترى قيم حروفها وتعريفًا قصيرًا.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">كيف تعمل الأداة</h2>' +
      '<p class="mt-2">تُقارن حروفك داخل متصفحك بقائمة من نحو 168,000 كلمة، فلا تُرسل حروفك إلى أي خادم وتظهر النتائج في أجزاء من الثانية. يمكن للقطعة الفارغة أن تحلّ محل أي حرف وتُحتسب صفرًا. ترتّب أوضاع Scrabble وWords With Friends الكلمات حسب قيمة الحرف، ويعرض Wordscapes الكلمات من ثلاثة أحرف فأكثر، ويعرض وضع الجناس الكلمات التي تستخدم كل حروفك فقط.</p>' +
      '<p class="mt-2">قائمة الكلمات هي ENABLE، وهو قاموس مفتوح. تشبه قوائم Scrabble الرسمية كثيرًا لكنها ليست مطابقة، لذا تحقّق من الكلمات المتنازع عليها في قاموس لعبتك.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">نصائح لتحصيل نقاط أعلى</h2>' +
      '<p class="mt-2">ابحث عن الحروف عالية القيمة (J وQ وX وZ) على المربّعات الإضافية وحافظ على توازن الرفّ بين الحروف المتحركة والساكنة. غالبًا ما تتجاوز الكلمات القصيرة التي تستخدم Q بلا U، أو الكلمات ذات الحرفين بجوار قطع موجودة، الكلمات الطويلة في النقاط. استخدام القطع السبع كلها في Scrabble يمنح 50 نقطة إضافية، لذا راجع تبويب الجناس عندما يبدو رفّك واعدًا.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">استراتيجية Scrabble وWords With Friends باختصار</h2>' +
      '<p class="mt-2">وازن رفّك، واحتفظ بحروف مرنة مثل S وE وR وT، وتجنّب تكرار الحروف أو الاحتفاظ بـ Q بلا U. ضع الحروف الثقيلة (J وX وZ وQ) على مربّعات الحروف حيث تكوّن كلمتين، وتعلّم كلمات الحرفين للعب بالتوازي مع قطع اللوح. اسعَ إلى كلمات من سبعة حروف عندما يسمح الرفّ: 50 نقطة إضافية في Scrabble وأقل في Words With Friends. اقرأ <a href="scrabble-strategy-guide.html" style="text-decoration:underline">دليل استراتيجية Scrabble</a> أو اطّلع على <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">الفروق بين اللعبتين</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">مصادر قائمة الكلمات</h2><p class="mt-2">قوائم الكلمات: ENABLE (ملكية عامة) وSCOWL، حقوق النشر 2000-2016 لـ Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">جميع المصادر والتراخيص</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">عن قائمة كلماتنا</h2>' +
      '<p class="mt-2">تستخدم الأداة ENABLE، وهي قائمة تضم نحو 168,500 كلمة من حرفين إلى خمسة عشر حرفًا، مع إضافات حديثة قليلة مثل QI وZA وOK. هي واسعة وسريعة، لكنها ليست مطابقة لقواميس Scrabble الرسمية التي تضم كلمات أحدث. تقدّم قائمة الكلمات أيضًا قائمة بالكلمات اليومية وقائمة بالإملاء البريطاني، وكلتاهما مبنية على قوائم SCOWL المجانية. <a href="word-list-explained.html" style="text-decoration:underline">اقرأ كيف تُقارن قائمتنا</a> بالقوائم الرسمية.</p>',
    toolsTitle: 'مزيد من أدوات الكلمات المجانية',
    guidesTitle: 'أدلة وقوائم كلمات',
    faqTitle: 'الأسئلة الشائعة',
    tools: [
      ['spelling-bee-solver.html', 'حلّال Spelling Bee', 'كل الكلمات والجملة الشاملة للأحرف السبعة، مع النقاط.'],
      ['quordle-solver.html', 'حلّال Quordle', 'تابع أربعة لوحات في آنٍ واحد واحصل على أفضل تخمين مشترك.'],
      ['wordle-solver.html', 'حلّال Wordle ومساعد الكلمات المتقاطعة', 'أدخل الحروف الخضراء والصفراء والرمادية واحصل على كلمات مرتّبة.'],
      ['word-checker.html', 'مدقّق كلمات Scrabble', 'الصحة والنقاط في اللعبتين والتعريف والوصلات والجناس.'],
      ['bingo-finder.html', 'باحث البينغو', 'اعثر على كلمات من سبعة وثمانية أحرف والقطعة التي تكملها.'],
      ['daily-rack.html', 'أحجية الرفّ اليومية', 'رفّ جديد من سبع قطع كل يوم، مع بينغو مخفي دائمًا.']
    ],
    guides: [
      ['two-letter-words.html', 'كلمات الحرفين في Scrabble', 'كل كلمات الحرفين الصحيحة، مرتبة بالحرف الأول ومع النقاط.'],
      ['words-with-q-without-u.html', 'كلمات Q بلا U', 'كل كلمات Q التي لا تحتوي U من قاموسنا، كي لا تبقى Q عاطلة.'],
      ['high-scoring-j-x-z-words.html', 'كلمات J وX وZ عالية النقاط', 'كلمات قصيرة بالقطع ذات 8 و10 نقاط.'],
      ['scrabble-strategy-guide.html', 'دليل استراتيجية Scrabble', 'توازن الرفّ والبينغو والوصلات والمربّعات الإضافية ونهاية اللعب.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble مقابل Words With Friends', 'مقارنة قيم الحروف واللوحات والمكافآت والقواميس.'],
      ['how-to-solve-anagrams.html', 'حلّ الجناس بسرعة أكبر', 'تقنيات مجرّبة لفكّ الحروف، مع أمثلة.'],
      ['wordscapes-tips.html', 'نصائح Wordscapes', 'طرق عملية لتجاوز المستويات بسرعة وإيجاد الكلمات الإضافية.'],
      ['word-list-explained.html', 'شرح قائمة كلماتنا', 'من أين يأتي قاموسنا وكيف يختلف عن القوائم الرسمية.'],
      ['wordfeud-tile-values.html', 'قيم حروف Wordfeud', 'قيم Wordfeud الرسمية إلى جانب Scrabble وWords With Friends.'],
      ['word-cookies-guide.html', 'نصائح Word Cookies', 'عادات لتجاوز المستويات بسرعة والتحقّق من حروفك.']
    ],
    faq: [
      ['كيف أفكّ الحروف إلى كلمات؟', 'اكتب حروفك في الحقل أعلى الصفحة. تقارنها الأداة بنحو 168,000 كلمة وتعرض كل كلمة يمكنك تكوينها، الأطول والأعلى نقاطًا أولًا. تتحدّث القائمة أثناء الكتابة.'],
      ['كيف تعمل القطع الفارغة والرموز البديلة؟', 'اكتب ? أو * لكل قطعة فارغة. يمكن للقطعة الفارغة أن تحلّ محل أي حرف، لذا يجد ?A? كلمات مثل CAT وBAD وEAR. في Scrabble وWords With Friends تُحتسب القطعة الفارغة صفرًا، وتتبع الأداة القاعدة نفسها.'],
      ['ما الفرق بين وضعي Scrabble وWords With Friends؟', 'تستخدم اللعبتان قيم حروف مختلفة. Q تساوي 10 في كلتيهما، لكن H تساوي 4 في Scrabble و3 في Words With Friends، وU تساوي 1 في Scrabble و2 في Words With Friends. اختر لعبتك فتتغيّر النقاط بجانب كل كلمة.'],
      ['هل يمكنني إيجاد كلمات تبدأ أو تنتهي بحرف معيّن؟', 'نعم. استخدم حقول يبدأ بـ وينتهي بـ ويحتوي على أسفل تبويبات اللعب. يمكنك أيضًا تحديد استخدام كل الحروف لرؤية الجناس الحقيقي فقط، والتصفية بعدد الحروف.'],
      ['أي قاموس تستخدمه الأداة؟', 'افتراضيًا ENABLE، وهي قائمة مفتوحة من نحو 168,000 كلمة. تقدّم قائمة الكلمات أيضًا قائمة بالكلمات اليومية وقائمة بالإملاء البريطاني. لا شيء منها قاموس Scrabble رسمي، لذا تحقّق دائمًا من الكلمات المتنازع عليها.'],
      ['هل تعمل مع Wordfeud وWord Cookies؟', 'نعم. اختر تبويب Wordfeud لقيم Wordfeud الإنجليزية الرسمية ومكافأة 40 نقطة، أو Word Cookies للكلمات من ثلاثة أحرف فأكثر. لكل لعبة قاموسها، لذا قد تُقبل كلمة نادرة في واحدة وترفض في الأخرى.'],
      ['ما قائمة الكلمات اليومية؟', 'قائمة أقصر بالكلمات الإنجليزية الشائعة، مبنية على قوائم SCOWL المجانية ومحدودة بالكلمات الموجودة في ENABLE أيضًا. مفيدة للأحاجي العابرة. عُد إلى القائمة الكاملة لـ Scrabble حيث تُقبل الكلمات الغامضة.'],
      ['ماذا تضيف قائمة الإملاء البريطاني؟', 'تضيف إملاءات بريطانية مثل colour وcentre وrealise إلى قائمة ENABLE الكاملة باستخدام قوائم SCOWL المجانية. مفيدة لأحاجي الإنجليزية البريطانية. ليست قائمة Collins الرسمية، لذا تحقّق من الكلمات المتنازع عليها.'],
      ['هل تُرسل بياناتي إلى خادم؟', 'لا تُرفع الحروف التي تكتبها، ويتم الحساب بالكامل في متصفحك. ويرسل الموقع فقط عددًا مجهولًا لمشاهدات الصفحات إلى GoatCounter، الذي لا يضع ملفات تعريف ارتباط ولا يجمع أي بيانات شخصية. عند الضغط على كلمة قد يُطلب تعريفها من خدمة قاموس مجانية تابعة لطرف ثالث. راجع سياسة الخصوصية للتفاصيل.'],
      ['ما وضع Wordscapes؟', 'يقبل Wordscapes الكلمات من ثلاثة أحرف فأكثر، لذا يخفي هذا الوضع كلمات الحرفين ويرتّب حسب الطول. ويعرض وضع الجناس الكلمات التي تستخدم كل حروفك فقط.']
    ],
    foot: 'غير مرتبط بـ Scrabble أو Hasbro أو Mattel أو Words With Friends أو Wordfeud أو Word Cookies أو Wordscapes؛ جميع العلامات التجارية مملوكة لأصحابها.',
    ui: {
      'Word list': 'قائمة الكلمات',
      'Full list (ENABLE, about 168,000 words)': 'القائمة الكاملة (ENABLE، نحو 168,000 كلمة)',
      'Everyday words (common words only, smaller list)': 'الكلمات اليومية (الشائعة فقط)',
      'UK spellings added (ENABLE plus British spellings)': 'إملاء بريطاني مضاف (ENABLE والبريطاني)',
      'Starts with': 'يبدأ بـ',
      'Ends with': 'ينتهي بـ',
      'Contains': 'يحتوي على',
      'Use all letters': 'استخدام كل الحروف',
      'LETTERS': 'الحروف'
    },
    switchLabel: 'اللغة',
    points: 'النقاط',
    length: 'الطول',
    az: 'أ–ي'
  },
  zh: {
    title: '免费单词重组与字谜求解器 | LetterLoom',
    desc: '免费单词重组与字谜求解器：输入你的字母，用 ? 代表百搭牌，立即查看所有可拼的单词以及 Scrabble 与 Wordfeud 分值。',
    h1: '单词重组与字谜求解器',
    sub: '用 <b>?</b> 或 <b>*</b> 代表百搭牌，结果随输入实时更新。',
    notice: '此页面目前仅提供英文版本。',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">如何使用本单词重组工具</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>输入你牌架或谜题中的字母。百搭牌用 <b>?</b> 或 <b>*</b> 表示。</li><li>选择游戏标签：Scrabble、Words With Friends、Wordfeud、Wordscapes、Word Cookies 或字谜。</li><li>用长度筛选，或使用开头为、结尾为、包含三个输入框缩小范围。</li><li>点按任意单词即可查看字母分值和简短释义。</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">求解器如何工作</h2>' +
      '<p class="mt-2">你的字母会在浏览器中与约 168,000 个单词的列表比对，因此你的字母不会发送到服务器，结果几毫秒内就能出现。每张百搭牌可以代表任意字母，且记 0 分。Scrabble 和 Words With Friends 模式按字母分值排序，Wordscapes 只显示三个字母及以上的单词，字谜模式只列出用上你全部字母的单词。</p>' +
      '<p class="mt-2">单词列表是开放词典 ENABLE。它与官方 Scrabble 词表非常接近但并不完全相同，遇到有争议的单词请以你所玩游戏自带的词典为准。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">拿高分的技巧</h2>' +
      '<p class="mt-2">把高分字母（J、Q、X、Z）放在奖励格上，并让牌架上的元音和辅音保持平衡。含 Q 而无 U 的短词，或能与场上字母并排打出的两字母单词，往往比长词得分更高。在 Scrabble 中一次用完七张字母可获 50 分奖励，所以牌架看起来很顺时，不妨看看字谜标签。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Scrabble 与 Words With Friends 策略速览</h2>' +
      '<p class="mt-2">让牌架保持平衡，留住 S、E、R、T 这类灵活的字母，避免持有重复字母或含 Q 而无 U 的牌。把重分字母（J、X、Z、Q）放在字母奖励格上，让它们同时组成两个单词，并记住两字母单词，以便与场上的字母平行出牌。牌架允许时争取七字母的 bingo：Scrabble 有 50 分奖励，Words With Friends 少一些。可阅读完整的<a href="scrabble-strategy-guide.html" style="text-decoration:underline">Scrabble 策略指南</a>，或了解<a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">两款游戏的差异</a>。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">单词列表来源</h2><p class="mt-2">单词列表：ENABLE（公有领域）与 SCOWL，版权所有 2000-2016 Kevin Atkinson。<a href="credits.html" style="text-decoration:underline">完整致谢与许可</a>。</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">关于我们的单词列表</h2>' +
      '<p class="mt-2">求解器使用 ENABLE，一份约 168,500 个两到十五字母单词的列表，另加 QI、ZA、OK 等少量现代新词。它容量大、速度快，但与官方 Scrabble 词典并不完全相同，后者收录了更多近年出现的单词。单词列表菜单还提供常用词列表和英式拼写列表，都基于免费的 SCOWL 词表。<a href="word-list-explained.html" style="text-decoration:underline">了解我们的列表</a>与官方列表有何不同。</p>',
    toolsTitle: '更多免费单词工具',
    guidesTitle: '指南与单词列表',
    faqTitle: '常见问题',
    tools: [
      ['spelling-bee-solver.html', 'Spelling Bee 求解器', '七个字母能组成的全部单词和全字母句，附分值。'],
      ['quordle-solver.html', 'Quordle 求解器', '同时跟踪四个棋盘，找出最佳的共用猜测。'],
      ['wordle-solver.html', 'Wordle 求解器与填字助手', '输入绿色、黄色和灰色字母，获得按优劣排序的候选单词。'],
      ['word-checker.html', 'Scrabble 单词校验器', '任意单词的有效性、两种游戏的分值、释义、可接字母和字谜。'],
      ['bingo-finder.html', 'Bingo 查找器', '找出七字母和八字母单词，以及能补齐的那个字母。'],
      ['daily-rack.html', '每日牌架谜题', '每天一组新的七字母牌架，其中必定藏着一个 bingo。']
    ],
    guides: [
      ['two-letter-words.html', 'Scrabble 两字母单词', '所有有效的两字母单词，按首字母分类并附分值。'],
      ['words-with-q-without-u.html', '不含 U 的 Q 单词', '词典中所有不含 U 的 Q 单词，让 Q 不再卡在手里。'],
      ['high-scoring-j-x-z-words.html', '高分 J、X、Z 单词', '用 8 分和 10 分的字母组成的短单词。'],
      ['scrabble-strategy-guide.html', 'Scrabble 策略指南', '牌架平衡、bingo、接词、奖励格和收官。'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble 与 Words With Friends 对比', '字母分值、棋盘、奖励和词典的逐项比较。'],
      ['how-to-solve-anagrams.html', '更快解出字谜', '拆解字母的实用技巧，附示例。'],
      ['wordscapes-tips.html', 'Wordscapes 技巧', '更快通关并找出奖励单词的实用方法。'],
      ['word-list-explained.html', '我们的单词列表说明', '词典的来源，以及它与官方列表的差异。'],
      ['wordfeud-tile-values.html', 'Wordfeud 字母分值', 'Wordfeud 的官方分值，并与 Scrabble、Words With Friends 对照。'],
      ['word-cookies-guide.html', 'Word Cookies 技巧', '加快通关并核对你手中字母的习惯。']
    ],
    faq: [
      ['如何把字母重组成单词？', '在页面顶部的输入框里输入你的字母。求解器会把它们与约 168,000 个单词比对，列出所有可以组成的单词，最长的和分值最高的排在前面。列表会随着输入实时更新。'],
      ['百搭牌和通配符怎么用？', '每张百搭牌输入 ? 或 *。百搭牌可以代表任意字母，所以 ?A? 能找到 CAT、BAD、EAR 等单词。在 Scrabble 和 Words With Friends 中百搭牌记 0 分，求解器也照此计算。'],
      ['Scrabble 和 Words With Friends 模式有什么区别？', '两款游戏的字母分值不同。例如 Q 在两者中都是 10 分，但 H 在 Scrabble 中是 4 分、在 Words With Friends 中是 3 分，U 在 Scrabble 中是 1 分、在 Words With Friends 中是 2 分。选定游戏后，每个单词旁的分值会随之变化。'],
      ['可以只找以某个字母开头或结尾的单词吗？', '可以。使用游戏标签下方的开头为、结尾为和包含输入框。也可以勾选使用全部字母只看真正的字谜结果，再配合长度筛选。'],
      ['求解器使用哪本词典？', '默认使用 ENABLE，一份约 168,000 个单词的开放词表。单词列表菜单还提供常用词列表和英式拼写列表。它们都不是官方 Scrabble 词典，所以遇到有争议的单词请自行核对。'],
      ['支持 Wordfeud 和 Word Cookies 吗？', '支持。选择 Wordfeud 标签可使用官方英文分值和 40 分奖励，选择 Word Cookies 则可查找三个字母及以上的单词。两款游戏各有自己的词典，因此某个生僻词可能在其中一个有效、在另一个无效。'],
      ['什么是常用词列表？', '这是一份较短的常见英文词表，基于免费的 SCOWL 词表整理，且只保留 ENABLE 中也有的单词，适合休闲解谜。玩 Scrabble 时请切回完整列表，因为那里允许生僻词。'],
      ['英式拼写列表增加了什么？', '它借助免费的 SCOWL 词表，在完整的 ENABLE 列表上补充 colour、centre、realise 等英式拼写，适合英式英语谜题。它不是官方 Collins 词表，遇到有争议的单词请自行核对。'],
      ['我的数据会被发送到服务器吗？', '输入的字母不会上传。所有计算都在你的浏览器中完成。本站只把页面浏览量的匿名统计发送给 GoatCounter，它不设置 Cookie，也不收集个人数据。点按单词时，释义可能会向第三方免费词典服务查询。详情请参阅隐私政策。'],
      ['Wordscapes 模式是什么？', 'Wordscapes 只接受三个字母及以上的单词，因此该模式会隐藏两字母单词并按长度排序。字谜模式只显示用上你全部字母的单词。']
    ],
    foot: '与 Scrabble、Hasbro、Mattel、Words With Friends、Wordfeud、Word Cookies 及 Wordscapes 均无关联；所有商标归其所有者所有。',
    ui: {
      'Word list': '单词列表',
      'Full list (ENABLE, about 168,000 words)': '完整列表（ENABLE，约 168,000 个单词）',
      'Everyday words (common words only, smaller list)': '常用词（仅常见单词，列表较小）',
      'UK spellings added (ENABLE plus British spellings)': '加入英式拼写（ENABLE 加英式拼写）',
      'Starts with': '开头为',
      'Ends with': '结尾为',
      'Contains': '包含',
      'Use all letters': '使用全部字母',
      'LETTERS': '字母'
    },
    switchLabel: '语言',
    points: '分值',
    length: '长度',
    az: 'A–Z'
  },
  hi: {
    title: 'मुफ़्त वर्ड अनस्क्रैम्बलर और एनाग्राम सॉल्वर | LetterLoom',
    desc: 'मुफ़्त वर्ड अनस्क्रैम्बलर और एनाग्राम सॉल्वर: अपने अक्षर लिखें, ब्लैंक टाइल के लिए ? लगाएँ और Scrabble व Wordfeud अंकों के साथ हर खेलने योग्य शब्द देखें।',
    h1: 'वर्ड अनस्क्रैम्बलर और एनाग्राम सॉल्वर',
    sub: 'ब्लैंक टाइल के लिए <b>?</b> या <b>*</b> लिखें। परिणाम टाइप करते ही अपडेट होते हैं।',
    notice: 'यह पृष्ठ फ़िलहाल केवल अंग्रेज़ी में उपलब्ध है।',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">इस वर्ड अनस्क्रैम्बलर का इस्तेमाल कैसे करें</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>अपने रैक या पहेली के अक्षर लिखें। ब्लैंक टाइल के लिए <b>?</b> या <b>*</b> का इस्तेमाल करें।</li><li>कोई गेम टैब चुनें: Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies या एनाग्राम।</li><li>शब्द की लंबाई वाले फ़िल्टर से, या शुरू होता है, समाप्त होता है और इसमें है वाले बॉक्स से सूची छोटी करें।</li><li>किसी भी शब्द पर टैप करके उसके अक्षरों के अंक और छोटी परिभाषा देखें।</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">सॉल्वर कैसे काम करता है</h2>' +
      '<p class="mt-2">आपके अक्षर आपके ब्राउज़र में लगभग 168,000 शब्दों की सूची से मिलाए जाते हैं, इसलिए आपके अक्षर सर्वर पर नहीं भेजे जाते और परिणाम मिलीसेकंड में आ जाते हैं। हर ब्लैंक टाइल किसी भी अक्षर की जगह ले सकती है और शून्य अंक देती है। Scrabble और Words With Friends मोड शब्दों को अक्षर के अंक के अनुसार क्रमबद्ध करते हैं, Wordscapes तीन या अधिक अक्षरों वाले शब्द दिखाता है, और एनाग्राम मोड सिर्फ़ वे शब्द दिखाता है जिनमें आपके सभी अक्षर इस्तेमाल होते हैं।</p>' +
      '<p class="mt-2">शब्द सूची ENABLE है, एक खुला शब्दकोश। यह आधिकारिक Scrabble सूचियों के बहुत करीब है, पर उनसे बिल्कुल मेल नहीं खाती, इसलिए विवादित शब्द अपने खेल के शब्दकोश में जाँचें।</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">ज़्यादा अंक पाने के सुझाव</h2>' +
      '<p class="mt-2">उच्च मूल्य के अक्षरों (J, Q, X, Z) को बोनस खानों पर रखें और रैक में स्वरों व व्यंजनों का संतुलन बनाए रखें। बिना U वाले Q की छोटी शब्द, या बोर्ड पर पहले से रखे अक्षरों के साथ बगल में बनने वाले दो अक्षरों के शब्द, अक्सर लंबे शब्दों से ज़्यादा अंक देते हैं। Scrabble में सातों अक्षर एक साथ इस्तेमाल करने पर 50 अंक का बोनस मिलता है, इसलिए जब रैक अच्छा लगे तो एनाग्राम टैब देखें।</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Scrabble और Words With Friends की रणनीति संक्षेप में</h2>' +
      '<p class="mt-2">रैक संतुलित रखें, S, E, R और T जैसे लचीले अक्षर बचाकर रखें, और दोहराए गए अक्षर या बिना U वाला Q रखने से बचें। भारी अक्षरों (J, X, Z, Q) को अक्षर बोनस खानों पर रखें जहाँ वे दो शब्द बनाएँ, और दो अक्षरों के शब्द याद रखें ताकि बोर्ड के अक्षरों के समानांतर खेल सकें। रैक अनुमति दे तो सात अक्षरों वाला बिंगो बनाएँ: Scrabble में 50 बोनस अंक, Words With Friends में उससे कम। पूरी <a href="scrabble-strategy-guide.html" style="text-decoration:underline">Scrabble रणनीति गाइड</a> पढ़ें या जानें कि <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">दोनों खेल कैसे अलग हैं</a>।</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">शब्द सूची का श्रेय</h2><p class="mt-2">शब्द सूचियाँ: ENABLE (सार्वजनिक डोमेन) और SCOWL, कॉपीराइट 2000-2016 Kevin Atkinson। <a href="credits.html" style="text-decoration:underline">पूरे श्रेय और लाइसेंस</a>।</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">हमारी शब्द सूची के बारे में</h2>' +
      '<p class="mt-2">सॉल्वर ENABLE का इस्तेमाल करता है, जो दो से पंद्रह अक्षरों वाले लगभग 168,500 शब्दों की सूची है, साथ में QI, ZA और OK जैसे कुछ आधुनिक शब्द। यह बड़ी और तेज़ है, पर आधिकारिक Scrabble शब्दकोशों से बिल्कुल एक जैसी नहीं, जिनमें नए शब्द भी हैं। शब्द सूची मेन्यू में रोज़मर्रा के शब्दों की सूची और ब्रिटिश वर्तनी वाली सूची भी है, दोनों मुफ़्त SCOWL सूचियों पर आधारित। <a href="word-list-explained.html" style="text-decoration:underline">पढ़ें कि हमारी सूची</a> आधिकारिक सूचियों से कैसे अलग है।</p>',
    toolsTitle: 'और मुफ़्त वर्ड टूल',
    guidesTitle: 'गाइड और शब्द सूचियाँ',
    faqTitle: 'अक्सर पूछे जाने वाले प्रश्न',
    tools: [
      ['spelling-bee-solver.html', 'Spelling Bee सॉल्वर', 'सात अक्षरों के लिए हर शब्द और पैंग्राम, अंकों के साथ।'],
      ['quordle-solver.html', 'Quordle सॉल्वर', 'एक साथ चार बोर्ड ट्रैक करें और सबसे अच्छा साझा अनुमान पाएँ।'],
      ['wordle-solver.html', 'Wordle सॉल्वर और क्रॉसवर्ड सहायक', 'हरे, पीले और ग्रे अक्षर डालें और अंकों के अनुसार क्रमबद्ध शब्द पाएँ।'],
      ['word-checker.html', 'Scrabble शब्द जाँचक', 'किसी भी शब्द की वैधता, दोनों खेलों के अंक, परिभाषा, हुक और एनाग्राम।'],
      ['bingo-finder.html', 'बिंगो खोजक', 'सात और आठ अक्षरों वाले शब्द खोजें और वह अक्षर जो उन्हें पूरा करे।'],
      ['daily-rack.html', 'रोज़ का रैक पहेली', 'हर दिन सात अक्षरों का नया रैक, जिसमें हमेशा एक बिंगो छिपा होता है।']
    ],
    guides: [
      ['two-letter-words.html', 'Scrabble में दो अक्षरों के शब्द', 'हर मान्य दो-अक्षर शब्द, पहले अक्षर के अनुसार और अंकों के साथ।'],
      ['words-with-q-without-u.html', 'बिना U वाले Q शब्द', 'हमारे शब्दकोश के सभी बिना U वाले Q शब्द, ताकि Q कभी अटके नहीं।'],
      ['high-scoring-j-x-z-words.html', 'ज़्यादा अंक देने वाले J, X, Z शब्द', '8 और 10 अंकों वाले अक्षरों से बने छोटे शब्द।'],
      ['scrabble-strategy-guide.html', 'Scrabble रणनीति गाइड', 'रैक संतुलन, बिंगो, हुक, बोनस खाने और अंतिम चरण।'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble बनाम Words With Friends', 'अक्षर मान, बोर्ड, बोनस और शब्दकोशों की तुलना।'],
      ['how-to-solve-anagrams.html', 'एनाग्राम जल्दी सुलझाएँ', 'अक्षरों को सुलझाने की आज़माई तकनीकें, उदाहरणों के साथ।'],
      ['wordscapes-tips.html', 'Wordscapes के सुझाव', 'लेवल जल्दी पूरे करने और बोनस शब्द खोजने के व्यावहारिक तरीके।'],
      ['word-list-explained.html', 'हमारी शब्द सूची समझें', 'हमारा शब्दकोश कहाँ से आता है और आधिकारिक सूचियों से कैसे अलग है।'],
      ['wordfeud-tile-values.html', 'Wordfeud अक्षर मान', 'Wordfeud के आधिकारिक मान, Scrabble और Words With Friends के साथ।'],
      ['word-cookies-guide.html', 'Word Cookies के सुझाव', 'लेवल जल्दी पूरे करने और अपने अक्षर जाँचने की आदतें।']
    ],
    faq: [
      ['अक्षरों से शब्द कैसे बनाएँ?', 'पेज के ऊपर वाले बॉक्स में अपने अक्षर लिखें। सॉल्वर उन्हें लगभग 168,000 शब्दों से मिलाता है और हर बनने वाला शब्द दिखाता है, सबसे लंबे और सबसे ज़्यादा अंक वाले पहले। सूची टाइप करते ही बदलती रहती है।'],
      ['ब्लैंक टाइल और वाइल्डकार्ड कैसे काम करते हैं?', 'हर ब्लैंक टाइल के लिए ? या * लिखें। ब्लैंक किसी भी अक्षर की जगह ले सकती है, इसलिए ?A? से CAT, BAD और EAR जैसे शब्द मिलते हैं। Scrabble और Words With Friends में ब्लैंक के शून्य अंक होते हैं और सॉल्वर भी वही दिखाता है।'],
      ['Scrabble और Words With Friends मोड में क्या अंतर है?', 'दोनों खेलों में अक्षरों के अंक अलग हैं। जैसे Q दोनों में 10 का है, पर H Scrabble में 4 और Words With Friends में 3 है, और U Scrabble में 1 पर Words With Friends में 2 है। अपना खेल चुनें और हर शब्द के आगे के अंक उसी के अनुसार बदल जाएँगे।'],
      ['क्या किसी ख़ास अक्षर से शुरू या ख़त्म होने वाले शब्द खोज सकते हैं?', 'हाँ। गेम टैब के नीचे शुरू होता है, समाप्त होता है और इसमें है वाले बॉक्स इस्तेमाल करें। सभी अक्षर इस्तेमाल करें पर निशान लगाकर सिर्फ़ असली एनाग्राम भी देख सकते हैं, और लंबाई के फ़िल्टर से छाँट सकते हैं।'],
      ['सॉल्वर कौन-सा शब्दकोश इस्तेमाल करता है?', 'डिफ़ॉल्ट रूप से ENABLE, यानी लगभग 168,000 शब्दों की एक खुली सूची। शब्द सूची मेन्यू में रोज़मर्रा के शब्दों की छोटी सूची और ब्रिटिश वर्तनी वाली सूची भी है। इनमें से कोई आधिकारिक Scrabble शब्दकोश नहीं है, इसलिए विवादित शब्द हमेशा खुद जाँचें।'],
      ['क्या यह Wordfeud और Word Cookies के लिए भी काम करता है?', 'हाँ। आधिकारिक अंग्रेज़ी Wordfeud मानों और 40 अंकों के बोनस के लिए Wordfeud टैब चुनें, या तीन या अधिक अक्षरों वाले शब्दों के लिए Word Cookies। हर खेल का अपना शब्दकोश है, इसलिए कोई दुर्लभ शब्द एक में मान्य हो सकता है और दूसरे में नहीं।'],
      ['रोज़मर्रा के शब्दों की सूची क्या है?', 'यह आम अंग्रेज़ी शब्दों की छोटी सूची है, जो मुफ़्त SCOWL सूचियों से बनी है और सिर्फ़ उन शब्दों तक सीमित है जो ENABLE में भी हैं। हल्की पहेलियों के लिए उपयोगी। Scrabble के लिए पूरी सूची पर लौटें, जहाँ दुर्लभ शब्द भी मान्य हैं।'],
      ['ब्रिटिश वर्तनी वाली सूची क्या जोड़ती है?', 'यह मुफ़्त SCOWL सूचियों की मदद से पूरी ENABLE सूची में colour, centre और realise जैसी ब्रिटिश वर्तनियाँ जोड़ती है। ब्रिटिश अंग्रेज़ी की पहेलियों में उपयोगी। यह आधिकारिक Collins सूची नहीं है, इसलिए विवादित शब्द खुद जाँचें।'],
      ['क्या मेरा डेटा किसी सर्वर पर भेजा जाता है?', 'लिखे गए अक्षर अपलोड नहीं होते। पूरी गणना आपके ब्राउज़र में होती है। साइट केवल पेज व्यू की अनाम गिनती GoatCounter को भेजती है, जो कुकी सेट नहीं करता और व्यक्तिगत डेटा नहीं लेता। किसी शब्द पर टैप करने पर उसकी परिभाषा किसी मुफ़्त तीसरे-पक्ष शब्दकोश सेवा से माँगी जा सकती है। विवरण के लिए गोपनीयता नीति देखें।'],
      ['Wordscapes मोड क्या है?', 'Wordscapes तीन या अधिक अक्षरों वाले शब्द स्वीकार करता है, इसलिए यह मोड दो अक्षरों के शब्द छिपा देता है और लंबाई के अनुसार क्रम लगाता है। एनाग्राम मोड सिर्फ़ वे शब्द दिखाता है जिनमें आपके सभी अक्षर इस्तेमाल होते हैं।']
    ],
    foot: 'Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies या Wordscapes से कोई संबद्धता नहीं; सभी ट्रेडमार्क उनके स्वामियों के हैं।',
    ui: {
      'Word list': 'शब्द सूची',
      'Full list (ENABLE, about 168,000 words)': 'पूरी सूची (ENABLE, लगभग 168,000 शब्द)',
      'Everyday words (common words only, smaller list)': 'रोज़मर्रा के शब्द (केवल सामान्य शब्द, छोटी सूची)',
      'UK spellings added (ENABLE plus British spellings)': 'ब्रिटिश वर्तनी जोड़ी गई (ENABLE और ब्रिटिश)',
      'Starts with': 'शुरू होता है',
      'Ends with': 'समाप्त होता है',
      'Contains': 'इसमें है',
      'Use all letters': 'सभी अक्षर इस्तेमाल करें',
      'LETTERS': 'अक्षर'
    },
    switchLabel: 'भाषा',
    points: 'अंक',
    length: 'लंबाई',
    az: 'A–Z'
  }
};
