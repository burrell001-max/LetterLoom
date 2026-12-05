/* LetterLoom language layer.
 *
 * Supported URL form:  ?lang=en | ?lang=nl | ?lang=es
 * English is the default and is served from the clean URL.
 *
 * What this file does, in order:
 *   1. Reads the active language (set by the inline bootstrap in <head>).
 *   2. For translated pages, swaps the visible copy and the page metadata.
 *   3. Rewrites <title>, description, Open Graph and Twitter tags.
 *   4. Injects hreflang alternates and the language-correct canonical.
 *   5. Keeps ?lang= on links to translated pages only.
 *   6. Labels the header language dropdown for the active language.
 *   7. On pages that only exist in English, shows a short notice instead.
 *
 * English is never modified, so a visitor without ?lang= gets exactly the
 * original page.
 */
(function () {
  'use strict';

  var BASE = 'https://burrell001-max.github.io/LetterLoom/';
  var LANGS = [
    { code: 'en', label: 'English' },
    { code: 'es', label: 'Español' },
    { code: 'fr', label: 'Français' },
    { code: 'de', label: 'Deutsch' },
    { code: 'pt', label: 'Português' },
    { code: 'it', label: 'Italiano' },
    { code: 'nl', label: 'Nederlands' },
    { code: 'zh', label: '中文（简体）' },
    { code: 'ja', label: '日本語' },
    { code: 'ko', label: '한국어' },
    { code: 'hi', label: 'हिन्दी' },
    { code: 'ar', label: 'العربية', dir: 'rtl' }
  ];
  /* Languages whose page content is actually translated. Everything else gets
   * the translated chrome and a notice; see BUILD.md. */
  var CONTENT_LANGS = ['en', 'es', 'fr', 'de', 'pt', 'it', 'nl', 'zh', 'ja', 'ko', 'hi', 'ar'];

  /* Chrome: footer navigation, theme button, language label and the notice
   * shown on pages that have no translated content yet. */
  var C = {
    en: { lang: 'Language', theme: 'Theme', notice: 'This page is currently only available in English.',
          nav: 'Footer links', themeLabel: 'Toggle dark mode', top: 'Tools & Guides', share: 'Share',
          foot: ['Tools & Guides', 'About', 'Contact', 'Word Lists', 'Credits', 'Privacy Policy', 'Cookie Policy', 'Terms of Use'] },
    es: { lang: 'Idioma', theme: 'Tema', notice: 'Esta página solo está disponible en inglés por ahora.',
          nav: 'Enlaces del pie de página', themeLabel: 'Cambiar el tema', top: 'Guías', share: 'Compartir',
          foot: ['Herramientas y guías', 'Acerca de', 'Contacto', 'Listas de palabras', 'Créditos', 'Política de privacidad', 'Política de cookies', 'Términos de uso'] },
    fr: { lang: 'Langue', theme: 'Thème', notice: "Cette page n'est disponible qu'en anglais pour le moment.",
          nav: 'Liens de pied de page', themeLabel: 'Changer de thème', top: 'Guides', share: 'Partager',
          foot: ['Outils et guides', 'À propos', 'Contact', 'Listes de mots', 'Crédits', 'Politique de confidentialité', 'Politique de cookies', "Conditions d'utilisation"] },
    de: { lang: 'Sprache', theme: 'Design', notice: 'Diese Seite ist derzeit nur auf Englisch verfügbar.',
          nav: 'Links in der Fußzeile', themeLabel: 'Design wechseln', top: 'Ratgeber', share: 'Teilen',
          foot: ['Tools & Ratgeber', 'Über uns', 'Kontakt', 'Wortlisten', 'Danksagungen', 'Datenschutzerklärung', 'Cookie-Richtlinie', 'Nutzungsbedingungen'] },
    pt: { lang: 'Idioma', theme: 'Tema', notice: 'Esta página está disponível apenas em inglês por enquanto.',
          nav: 'Ligações do rodapé', themeLabel: 'Alternar o tema', top: 'Guias', share: 'Partilhar',
          foot: ['Ferramentas e guias', 'Sobre', 'Contacto', 'Listas de palavras', 'Créditos', 'Política de privacidade', 'Política de cookies', 'Termos de utilização'] },
    it: { lang: 'Lingua', theme: 'Tema', notice: 'Questa pagina per ora è disponibile solo in inglese.',
          nav: 'Link del piè di pagina', themeLabel: 'Cambia tema', top: 'Guide', share: 'Condividi',
          foot: ['Strumenti e guide', 'Chi siamo', 'Contatti', 'Elenchi di parole', 'Crediti', 'Informativa sulla privacy', 'Informativa sui cookie', 'Termini di utilizzo'] },
    nl: { lang: 'Taal', theme: 'Thema', notice: 'Deze pagina is voorlopig alleen in het Engels beschikbaar.',
          nav: 'Links in de voettekst', themeLabel: 'Thema wisselen', top: 'Gidsen', share: 'Delen',
          foot: ['Tools & gidsen', 'Over ons', 'Contact', 'Woordenlijsten', 'Bronnen', 'Privacybeleid', 'Cookiebeleid', 'Gebruiksvoorwaarden'] },
    ja: { lang: '言語', theme: 'テーマ', notice: 'このページは現在英語のみで提供されています。',
          nav: 'フッターのリンク', themeLabel: 'テーマを切り替え', top: 'ガイド', share: '共有',
          foot: ['ツールとガイド', '運営者情報', 'お問い合わせ', '単語リスト', 'クレジット', 'プライバシーポリシー', 'クッキーポリシー', '利用規約'] },
    ko: { lang: '언어', theme: '테마', notice: '이 페이지는 현재 영어로만 제공됩니다.',
          nav: '바닥글 링크', themeLabel: '테마 전환', top: '가이드', share: '공유',
          foot: ['도구 및 가이드', '소개', '문의', '단어 목록', '크레딧', '개인정보 처리방침', '쿠키 정책', '이용약관'] },
    zh: { lang: '语言', theme: '主题', notice: '此页面目前仅提供英文版本。',
          nav: '页脚链接', themeLabel: '切换主题', top: '指南', share: '分享',
          foot: ['工具与指南', '关于我们', '联系我们', '单词列表', '致谢', '隐私政策', 'Cookie 政策', '使用条款'] },
    ar: { lang: 'اللغة', theme: 'المظهر', notice: 'هذه الصفحة متاحة بالإنجليزية فقط في الوقت الحالي.',
          nav: 'روابط التذييل', themeLabel: 'تبديل المظهر', top: 'الأدلة', share: 'مشاركة',
          foot: ['الأدوات والأدلة', 'من نحن', 'اتصل بنا', 'قوائم الكلمات', 'الاعتمادات', 'سياسة الخصوصية', 'سياسة ملفات تعريف الارتباط', 'شروط الاستخدام'] },
    hi: { lang: 'भाषा', theme: 'थीम', notice: 'यह पृष्ठ फ़िलहाल केवल अंग्रेज़ी में उपलब्ध है।',
          nav: 'फ़ुटर लिंक', themeLabel: 'थीम बदलें', top: 'गाइड', share: 'साझा करें',
          foot: ['टूल और गाइड', 'हमारे बारे में', 'संपर्क', 'शब्द सूचियाँ', 'श्रेय', 'गोपनीयता नीति', 'कुकी नीति', 'उपयोग की शर्तें'] }
  };
  /* Header tools menu, one entry per language. `items` is keyed by href and
   * not by position, so seo_build.TOOLS can grow without invalidating a
   * translation that is already written. Game names stay as brands; the
   * descriptive words around them are translated. */
  var TL = {
    en: { tools: 'Tools', guides: 'Guides', items: {
      'index.html': 'Word Unscrambler', 'word-checker.html': 'Word Checker',
      'wordle-solver.html': 'Wordle Solver', 'quordle-solver.html': 'Quordle Solver',
      'spelling-bee-solver.html': 'Spelling Bee Solver', 'bingo-finder.html': 'Bingo Finder',
      'letter-counter.html': 'Letter Counter',
      'scrabble-score-calculator.html': 'Scrabble Score Calculator',
      'boggle-solver.html': 'Boggle Solver', 'daily-rack.html': 'Daily Rack',
      'tile-bag.html': 'Tile Bag',
      'word-ladder.html': 'Word Ladder', 'word-lists.html': 'Word Lists' } },
    es: { tools: 'Herramientas', guides: 'Guías', items: {
      'index.html': 'Desordenador de palabras', 'word-checker.html': 'Verificador de palabras',
      'wordle-solver.html': 'Solucionador de Wordle', 'quordle-solver.html': 'Solucionador de Quordle',
      'spelling-bee-solver.html': 'Solucionador de Spelling Bee', 'bingo-finder.html': 'Buscador de bingos',
      'letter-counter.html': 'Contador de letras',
      'scrabble-score-calculator.html': 'Calculadora de puntos de Scrabble',
      'boggle-solver.html': 'Solucionador de Boggle', 'daily-rack.html': 'Rack diario',
      'tile-bag.html': 'Bolsa de fichas',
      'word-ladder.html': 'Escalera de palabras', 'word-lists.html': 'Listas de palabras' } },
    fr: { tools: 'Outils', guides: 'Guides', items: {
      'index.html': 'Débloqueur de mots', 'word-checker.html': 'Vérificateur de mots',
      'wordle-solver.html': 'Solveur Wordle', 'quordle-solver.html': 'Solveur Quordle',
      'spelling-bee-solver.html': 'Solveur Spelling Bee', 'bingo-finder.html': 'Chercheur de bingos',
      'letter-counter.html': 'Compteur de lettres',
      'scrabble-score-calculator.html': 'Calculateur de points Scrabble',
      'boggle-solver.html': 'Solveur Boggle', 'daily-rack.html': 'Chevalet du jour',
      'tile-bag.html': 'Sac de lettres',
      'word-ladder.html': 'Échelle de mots', 'word-lists.html': 'Listes de mots' } },
    de: { tools: 'Werkzeuge', guides: 'Ratgeber', items: {
      'index.html': 'Wortentschlüssler', 'word-checker.html': 'Wortprüfer',
      'wordle-solver.html': 'Wordle-Löser', 'quordle-solver.html': 'Quordle-Löser',
      'spelling-bee-solver.html': 'Spelling-Bee-Löser', 'bingo-finder.html': 'Bingo-Finder',
      'letter-counter.html': 'Buchstabenzähler',
      'scrabble-score-calculator.html': 'Scrabble-Punkterechner',
      'boggle-solver.html': 'Boggle-Löser', 'daily-rack.html': 'Tägliches Bänkchen',
      'tile-bag.html': 'Steinbeutel',
      'word-ladder.html': 'Wortleiter', 'word-lists.html': 'Wortlisten' } },
    pt: { tools: 'Ferramentas', guides: 'Guias', items: {
      'index.html': 'Desembaralhador de palavras', 'word-checker.html': 'Verificador de palavras',
      'wordle-solver.html': 'Solucionador de Wordle', 'quordle-solver.html': 'Solucionador de Quordle',
      'spelling-bee-solver.html': 'Solucionador de Spelling Bee', 'bingo-finder.html': 'Localizador de bingos',
      'letter-counter.html': 'Contador de letras',
      'scrabble-score-calculator.html': 'Calculadora de pontos de Scrabble',
      'boggle-solver.html': 'Solucionador de Boggle', 'daily-rack.html': 'Rack diário',
      'tile-bag.html': 'Saco de peças',
      'word-ladder.html': 'Escada de palavras', 'word-lists.html': 'Listas de palavras' } },
    it: { tools: 'Strumenti', guides: 'Guide', items: {
      'index.html': 'Anagrammatore', 'word-checker.html': 'Verificatore di parole',
      'wordle-solver.html': 'Risolutore Wordle', 'quordle-solver.html': 'Risolutore Quordle',
      'spelling-bee-solver.html': 'Risolutore Spelling Bee', 'bingo-finder.html': 'Cercatore di bingo',
      'letter-counter.html': 'Contatore di lettere',
      'scrabble-score-calculator.html': 'Calcolatore di punti Scrabble',
      'boggle-solver.html': 'Risolutore Boggle', 'daily-rack.html': 'Rastrelliera del giorno',
      'tile-bag.html': 'Sacchetto delle tessere',
      'word-ladder.html': 'Scala di parole', 'word-lists.html': 'Elenchi di parole' } },
    nl: { tools: 'Tools', guides: 'Gidsen', items: {
      'index.html': 'Woordontwarner', 'word-checker.html': 'Woordcontrole',
      'wordle-solver.html': 'Wordle-oplosser', 'quordle-solver.html': 'Quordle-oplosser',
      'spelling-bee-solver.html': 'Spelling Bee-oplosser', 'bingo-finder.html': 'Bingozocker',
      'letter-counter.html': 'Letterteller',
      'scrabble-score-calculator.html': 'Scrabble-puntenberekenaar',
      'boggle-solver.html': 'Boggle-oplosser', 'daily-rack.html': 'Dagelijks rekje',
      'tile-bag.html': 'Letterzak',
      'word-ladder.html': 'Woordladder', 'word-lists.html': 'Woordenlijsten' } },
    zh: { tools: '工具', guides: '指南', items: {
      'index.html': '单词解析器', 'word-checker.html': '单词检查器',
      'wordle-solver.html': 'Wordle 求解器', 'quordle-solver.html': 'Quordle 求解器',
      'spelling-bee-solver.html': 'Spelling Bee 求解器', 'bingo-finder.html': 'Bingo 查找器',
      'letter-counter.html': '字母计数器',
      'scrabble-score-calculator.html': 'Scrabble 计分器',
      'boggle-solver.html': 'Boggle 求解器', 'daily-rack.html': '每日字牌',
      'tile-bag.html': '字母袋',
      'word-ladder.html': '单词接龙', 'word-lists.html': '单词列表' } },
    ja: { tools: 'ツール', guides: 'ガイド', items: {
      'index.html': '単語アナグラム解除', 'word-checker.html': '単語チェッカー',
      'wordle-solver.html': 'Wordle ソルバー', 'quordle-solver.html': 'Quordle ソルバー',
      'spelling-bee-solver.html': 'Spelling Bee ソルバー', 'bingo-finder.html': 'ビンゴ検索',
      'letter-counter.html': '文字カウンター',
      'scrabble-score-calculator.html': 'Scrabble 得点計算',
      'boggle-solver.html': 'Boggle ソルバー', 'daily-rack.html': '今日のラック',
      'tile-bag.html': 'タイルバッグ',
      'word-ladder.html': '単語しりとり', 'word-lists.html': '単語リスト' } },
    ko: { tools: '도구', guides: '가이드', items: {
      'index.html': '단어 해독기', 'word-checker.html': '단어 검사기',
      'wordle-solver.html': 'Wordle 해결사', 'quordle-solver.html': 'Quordle 해결사',
      'spelling-bee-solver.html': 'Spelling Bee 해결사', 'bingo-finder.html': '빙고 찾기',
      'letter-counter.html': '글자 수 세기',
      'scrabble-score-calculator.html': 'Scrabble 점수 계산기',
      'boggle-solver.html': 'Boggle 해결사', 'daily-rack.html': '오늘의 타일',
      'tile-bag.html': '타일 주머니',
      'word-ladder.html': '단어 사다리', 'word-lists.html': '단어 목록' } },
    hi: { tools: 'टूल', guides: 'गाइड', items: {
      'index.html': 'शब्द अनस्क्रैम्बलर', 'word-checker.html': 'शब्द जाँच',
      'wordle-solver.html': 'Wordle सॉल्वर', 'quordle-solver.html': 'Quordle सॉल्वर',
      'spelling-bee-solver.html': 'Spelling Bee सॉल्वर', 'bingo-finder.html': 'बिंगो खोज',
      'letter-counter.html': 'अक्षर गणक',
      'scrabble-score-calculator.html': 'Scrabble स्कोर कैलकुलेटर',
      'boggle-solver.html': 'Boggle सॉल्वर', 'daily-rack.html': 'दैनिक रैक',
      'tile-bag.html': 'टाइल बैग',
      'word-ladder.html': 'शब्द सीढ़ी', 'word-lists.html': 'शब्द सूचियाँ' } },
    ar: { tools: 'الأدوات', guides: 'الأدلة', items: {
      'index.html': 'مفكك الكلمات', 'word-checker.html': 'مدقق الكلمات',
      'wordle-solver.html': 'حلّال Wordle', 'quordle-solver.html': 'حلّال Quordle',
      'spelling-bee-solver.html': 'حلّال Spelling Bee', 'bingo-finder.html': 'باحث البينغو',
      'letter-counter.html': 'عدّاد الحروف',
      'scrabble-score-calculator.html': 'حاسبة نقاط Scrabble',
      'boggle-solver.html': 'حلّال Boggle', 'daily-rack.html': 'رفّ اليوم',
      'tile-bag.html': 'حقيبة الحروف',
      'word-ladder.html': 'سلّم الكلمات', 'word-lists.html': 'قوائم الكلمات' } }
  };
  for (var lk in TL) {
    if (!C[lk]) continue;
    C[lk].tools = TL[lk].tools;
    C[lk].guides = TL[lk].guides;
    C[lk].toolNames = TL[lk].items;
  }
  var L = window.__llLang || 'en';
  var PAGE = document.documentElement.getAttribute('data-page') || window.__llPage || 'home';
  var T = {};
  /* Home-page translations for the seven languages not defined below live in
   * lang-home.js, which is loaded first on the home page only. */
  if (window.__llHomeT) {
    for (var hk in window.__llHomeT) {
      if (Object.prototype.hasOwnProperty.call(window.__llHomeT, hk)) T[hk] = window.__llHomeT[hk];
    }
  }

  /* Only the home page carries a translation, so ?lang= is preserved on links
   * to it and stripped from links to every English-only page. */
  var TRANSLATED = { home: 1 };
  function pageId(pathname) {
    var seg = pathname.split('/').pop() || '';
    if (seg === '' || seg === 'index.html') return 'home';
    return seg.replace(/\.html$/, '');
  }
  function isTranslated(pathname) { return TRANSLATED[pageId(pathname)] === 1; }

  /* ---------------------------------------------------------------- copy -- */

  T.nl = {
    title: 'Gratis woordontwarner & anagramoplosser | LetterLoom',
    desc: 'Gratis woordontwarner en anagramoplosser: typ je letters, gebruik ? voor blanco stenen en zie direct alle woorden met punten voor Scrabble en Wordfeud.',
    h1: 'Woordontwarner & anagramoplosser',
    sub: 'Gebruik <b>?</b> of <b>*</b> voor blanco stenen. Resultaten verschijnen terwijl je typt.',
    notice: 'Deze pagina is alleen in het Engels beschikbaar.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">Zo gebruik je de woordontwarner</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>Typ de letters van je rekje of puzzel. Gebruik <b>?</b> of <b>*</b> voor blanco stenen.</li><li>Kies een spelltab: Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies of Anagrammen.</li><li>Beperk de lijst met een lengtefilter of met de vakken Begint met, Eindigt op en Bevat.</li><li>Tik op een woord om de letterwaarden en een korte betekenis te zien.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Hoe de oplosser werkt</h2>' +
      '<p class="mt-2">Je letters worden in je browser vergeleken met een lijst van ongeveer 168.000 woorden. Er gaat niets naar een server en de resultaten staan er binnen enkele milliseconden. Elke blanco steen mag voor elke letter staan en levert nul punten op. De modi Scrabble en Words With Friends sorteren op letterwaarde, Wordscapes toont woorden van drie letters of meer en de anagrammodus laat alleen woorden zien die alle letters gebruiken.</p>' +
      '<p class="mt-2">De woordenlijst is ENABLE, een open woordenboek. Hij lijkt sterk op de officiële Scrabble-lijsten, maar is niet identiek. Controleer betwiste woorden daarom in het woordenboek van je eigen spel.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Tips voor meer punten</h2>' +
      '<p class="mt-2">Let op hoogwaardige letters (J, Q, X, Z) op bonusvakken en houd een gebalanceerd rekje met klinkers en medeklinkers. Korte woorden met een Q zonder U, of tweeletterwoorden naast bestaande stenen, leveren vaak meer op dan langere woorden. Wie in Scrabble alle zeven stenen gebruikt, krijgt 50 bonuspunten; kijk dus op het tabblad Anagrammen als je rekje veelbelovend is.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Scrabble- en Words With Friends-strategie in het kort</h2>' +
      '<p class="mt-2">Houd je rekje in balans, bewaar flexibele letters zoals S, E, R en T en vermijd dubbele letters of een Q zonder U. Leg zware letters (J, X, Z, Q) op letterbonusvakken waar ze twee woorden vormen, en leer de tweeletterwoorden om parallel aan stenen op het bord te leggen. Ga voor zevenletterwoorden als je rekje het toelaat: 50 bonuspunten in Scrabble, minder in Words With Friends. Lees de volledige <a href="scrabble-strategy-guide.html" style="text-decoration:underline">Scrabble-strategiegids</a> of bekijk <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">hoe de twee spellen verschillen</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Bronnen van de woordenlijst</h2><p class="mt-2">Woordenlijsten: ENABLE (publiek domein) en SCOWL, copyright 2000-2016 Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">Alle bronnen en licenties</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Over onze woordenlijst</h2>' +
      '<p class="mt-2">De oplosser gebruikt ENABLE, een lijst van ongeveer 168.500 woorden van twee tot vijftien letters, aangevuld met enkele moderne woorden zoals QI, ZA en OK. De lijst is groot en snel, maar niet identiek aan officiële Scrabble-woordenboeken, die recentere woorden bevatten. Het menu Woordenlijst biedt ook een lijst met alledaagse woorden en een lijst met Britse spellingen, beide gebaseerd op de gratis SCOWL-lijsten. <a href="word-list-explained.html" style="text-decoration:underline">Lees hoe onze lijst zich verhoudt</a> tot de officiële.</p>',
    toolsTitle: 'Meer gratis woordtools',
    guidesTitle: 'Gidsen en woordenlijsten',
    faqTitle: 'Veelgestelde vragen',
    tools: [
      ['spelling-bee-solver.html', 'Spelling Bee-oplosser', 'Elk woord en pangram voor de zeven letters, met scores.'],
      ['quordle-solver.html', 'Quordle-oplosser', 'Volg vier borden tegelijk en vind de beste gedeelde gok.'],
      ['wordle-solver.html', 'Wordle-oplosser en kruiswoordhulp', 'Vul groene, gele en grijze letters in en krijg woorden op score.'],
      ['word-checker.html', 'Scrabble-woordcontrole', 'Geldigheid, punten in beide spellen, betekenis, haken en anagrammen.'],
      ['bingo-finder.html', 'Bingo-zoeker', 'Vind woorden van zeven en acht letters en welke steen ze afmaakt.'],
      ['daily-rack.html', 'Dagelijkse rekjespuzzel', 'Elke dag een nieuw puzzelrekje van zeven stenen, met altijd een bingo.']
    ],
    guides: [
      ['two-letter-words.html', 'Tweeletterwoorden voor Scrabble', 'Elk geldig tweeletterwoord in onze lijst, per beginletter met punten.'],
      ['words-with-q-without-u.html', 'Woorden met Q zonder U', 'Elk Q-woord zonder U uit ons woordenboek, zodat een Q nooit dood ligt.'],
      ['high-scoring-j-x-z-words.html', 'Hoog scorende J-, X- en Z-woorden', 'Korte woorden met de 8- en 10-puntstegels.'],
      ['scrabble-strategy-guide.html', 'Scrabble-strategiegids', 'Rekbalance, bingo\u2019s, haken, bonusvakken en eindspel.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble versus Words With Friends', 'Letterwaarden, bordindeling, bonussen en woordenboeken vergeleken.'],
      ['how-to-solve-anagrams.html', 'Anagrammen sneller oplossen', 'Bewezen technieken om letters te ontwarren, met voorbeelden.'],
      ['wordscapes-tips.html', 'Tips voor Wordscapes', 'Praktische manieren om levels sneller te halen en bonuswoorden te vinden.'],
      ['word-list-explained.html', 'Onze woordenlijst uitgelegd', 'Waar ons woordenboek vandaan komt en hoe het afwijkt van officiële lijsten.'],
      ['wordfeud-tile-values.html', 'Wordfeud-letterwaarden', 'De officiële Wordfeud-waarden naast Scrabble en Words With Friends.'],
      ['word-cookies-guide.html', 'Tips voor Word Cookies', 'Gewoontes om levels sneller te halen en je letters te controleren.']
    ],
    faq: [
      ['Hoe ontwar ik letters tot woorden?', 'Typ je letters in het vak boven aan de pagina. De oplosser vergelijkt ze met ongeveer 168.000 woorden en toont elk woord dat je kunt maken, langste en hoogste score eerst. De lijst past zich aan terwijl je typt.'],
      ['Hoe werken blanco stenen en jokers?', 'Typ ? of * voor elke blanco steen. Een blanco mag voor elke letter staan, dus ?A? vindt woorden als CAT, BAD en EAR. In Scrabble en Words With Friends levert een blanco nul punten op, en de oplosser doet hetzelfde.'],
      ['Wat is het verschil tussen de modi Scrabble en Words With Friends?', 'De spellen gebruiken andere letterwaarden. De Q is in beide 10 punten, maar de H is 4 in Scrabble en 3 in Words With Friends, en de U is 1 in Scrabble maar 2 in Words With Friends. Kies je spel en de punten naast elk woord veranderen mee.'],
      ['Kan ik woorden vinden die met een bepaalde letter beginnen of eindigen?', 'Ja. Gebruik de vakken Begint met, Eindigt op en Bevat onder de spelltabs. Je kunt ook Alle letters gebruiken aanvinken om alleen echte anagrammen te zien, en op een lengtefilter tikken.'],
      ['Welk woordenboek gebruikt de oplosser?', 'Standaard gebruikt hij ENABLE, een open lijst van ongeveer 168.000 woorden. Het menu Woordenlijst biedt ook een kleinere lijst met alledaagse woorden en een lijst met Britse spellingen. Geen daarvan is een officieel Scrabble-woordenboek, dus controleer betwiste woorden altijd zelf.'],
      ['Werkt het ook voor Wordfeud en Word Cookies?', 'Ja. Kies het tabblad Wordfeud voor de officiële Engelse Wordfeud-waarden en de bonus van 40 punten, of Word Cookies voor woorden van drie letters of meer. Beide spellen gebruiken hun eigen woordenboek, dus een zeldzaam woord kan in het ene wel en in het andere niet gelden.'],
      ['Wat is de lijst met alledaagse woorden?', 'Dat is een kleinere lijst met gewone Engelse woorden, gebouwd uit de gratis SCOWL-lijsten en beperkt tot woorden die ook in ENABLE staan. Handig voor losse puzzels. Schakel terug naar de volledige lijst voor Scrabble, waar obscure woorden zijn toegestaan.'],
      ['Wat voegt de lijst met Britse spellingen toe?', 'Hij voegt Britse spellingen zoals colour, centre en realise toe aan de volledige ENABLE-lijst, met behulp van de gratis SCOWL-lijsten. Handig voor puzzels in Brits Engels. Het is niet de officiële Collins-lijst, dus controleer betwiste woorden zelf.'],
      ['Worden mijn gegevens naar een server gestuurd?', 'Nee. Het oplossen gebeurt volledig in je browser, dus de letters die je typt worden niet geüpload. Als je op een woord tikt, kan de betekenis worden opgehaald bij een gratis woordenboekdienst van derden. Zie het Privacybeleid voor details.'],
      ['Wat is de Wordscapes-modus?', 'Wordscapes accepteert woorden van drie letters of meer, dus deze modus verbergt tweeletterwoorden en sorteert op lengte. De anagrammodus toont alleen woorden die al je letters gebruiken.']
    ],
    foot: 'Niet verbonden aan Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies of Wordscapes; alle merken zijn eigendom van hun eigenaren.',
    ui: {
      'Word list': 'Woordenlijst',
      'Full list (ENABLE, about 168,000 words)': 'Volledige lijst (ENABLE, circa 168.000 woorden)',
      'Everyday words (common words only, smaller list)': 'Alledaagse woorden (alleen gewone woorden)',
      'UK spellings added (ENABLE plus British spellings)': 'Britse spellingen toegevoegd (ENABLE plus Brits)',
      'Starts with': 'Begint met',
      'Ends with': 'Eindigt op',
      'Contains': 'Bevat',
      'Use all letters': 'Alle letters gebruiken',
      'LETTERS': 'LETTERS'
    },
    switchLabel: 'Taal',
    points: 'Punten',
    length: 'Lengte',
    az: 'A–Z'
  };

  T.es = {
    title: 'Ordena letras y resuelve anagramas | LetterLoom',
    desc: 'Ordenador de palabras y anagramas gratis: escribe tus letras, usa ? para comodines y ve al instante todas las palabras con puntos de Scrabble.',
    h1: 'Ordenador de palabras y anagramas',
    sub: 'Usa <b>?</b> o <b>*</b> para los comodines. Los resultados cambian mientras escribes.',
    notice: 'Esta página solo está disponible en inglés.',
    prose:
      '<h2 class="text-lg font-bold" style="color:var(--fg)">Cómo usar el ordenador de palabras</h2>' +
      '<ol class="mt-2" style="list-style:decimal;padding-left:1.2rem"><li>Escribe las letras de tu atril o del puzle. Usa <b>?</b> o <b>*</b> para los comodines.</li><li>Elige una pestaña de juego: Scrabble, Words With Friends, Wordfeud, Wordscapes, Word Cookies o Anagramas.</li><li>Filtra la lista por longitud o con las casillas Empieza por, Termina en y Contiene.</li><li>Toca cualquier palabra para ver sus puntos y una definición corta.</li></ol>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Cómo funciona el solucionador</h2>' +
      '<p class="mt-2">Tus letras se comparan en tu navegador con una lista de unas 168.000 palabras, así que no se envía nada a un servidor y los resultados llegan en milisegundos. Cada comodín puede valer por cualquier letra y vale cero puntos. Los modos Scrabble y Words With Friends ordenan por valor de ficha, Wordscapes muestra palabras de tres letras o más y el modo Anagramas solo lista palabras que usan todas tus letras.</p>' +
      '<p class="mt-2">La lista de palabras es ENABLE, un diccionario abierto. Se parece mucho a las listas oficiales de Scrabble, pero no es idéntica, así que comprueba las palabras dudosas en el diccionario de tu propio juego.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Consejos para puntuar más</h2>' +
      '<p class="mt-2">Busca las letras de alto valor (J, Q, X, Z) en casillas especiales y mantén un atril equilibrado de vocales y consonantes. Las palabras cortas con una Q sin U, o las de dos letras junto a fichas ya colocadas, suelen puntuar más que las largas. Usar las siete fichas en Scrabble da 50 puntos extra, así que mira la pestaña Anagramas cuando el atril parezca prometedor.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Estrategia de Scrabble y Words With Friends en breve</h2>' +
      '<p class="mt-2">Equilibra el atril, guarda letras flexibles como S, E, R y T y evita las letras repetidas o una Q sin U. Coloca las letras pesadas (J, X, Z, Q) en casillas de letra donde formen dos palabras y aprende las palabras de dos letras para jugar en paralelo a las fichas del tablero. Busca palabras de siete letras cuando el atril lo permita: 50 puntos extra en Scrabble y menos en Words With Friends. Lee la <a href="scrabble-strategy-guide.html" style="text-decoration:underline">guía de estrategia de Scrabble</a> o mira <a href="scrabble-vs-words-with-friends.html" style="text-decoration:underline">en qué se diferencian los dos juegos</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Créditos de la lista de palabras</h2><p class="mt-2">Listas de palabras: ENABLE (dominio público) y SCOWL, copyright 2000-2016 de Kevin Atkinson. <a href="credits.html" style="text-decoration:underline">Todos los créditos y licencias</a>.</p>' +
      '<h2 class="text-lg font-bold mt-6" style="color:var(--fg)">Sobre nuestra lista de palabras</h2>' +
      '<p class="mt-2">El solucionador usa ENABLE, una lista de unas 168.500 palabras de dos a quince letras, más algunos añadidos modernos como QI, ZA y OK. Es amplia y rápida, pero no es idéntica a los diccionarios oficiales de Scrabble, que incluyen palabras más recientes. El menú Lista de palabras también ofrece una lista de palabras de uso diario y una de grafías británicas, ambas basadas en las listas gratuitas SCOWL. <a href="word-list-explained.html" style="text-decoration:underline">Lee cómo se compara nuestra lista</a> con las oficiales.</p>',
    toolsTitle: 'Más herramientas de palabras gratis',
    guidesTitle: 'Guías y listas de palabras',
    faqTitle: 'Preguntas frecuentes',
    tools: [
      ['spelling-bee-solver.html', 'Solucionador de Spelling Bee', 'Todas las palabras y el pangrama de las siete letras, con puntos.'],
      ['quordle-solver.html', 'Solucionador de Quordle', 'Sigue cuatro tableros a la vez y encuentra la mejor palabra compartida.'],
      ['wordle-solver.html', 'Solucionador de Wordle y crucigramas', 'Introduce letras verdes, amarillas y grises y recibe palabras ordenadas.'],
      ['word-checker.html', 'Comprobador de palabras', 'Validez, puntos en los dos juegos, definición, enlaces y anagramas.'],
      ['bingo-finder.html', 'Buscador de bingos', 'Encuentra palabras de siete y ocho letras y qué ficha las completa.'],
      ['daily-rack.html', 'Puzle diario de atril', 'Cada día un atril nuevo de siete fichas, siempre con un bingo escondido.']
    ],
    guides: [
      ['two-letter-words.html', 'Palabras de dos letras para Scrabble', 'Todas las palabras válidas de dos letras, por letra inicial y con puntos.'],
      ['words-with-q-without-u.html', 'Palabras con Q sin U', 'Todas las palabras con Q y sin U del diccionario, para que la Q nunca sobre.'],
      ['high-scoring-j-x-z-words.html', 'Palabras con J, X y Z de muchos puntos', 'Palabras cortas con las fichas de 8 y 10 puntos.'],
      ['scrabble-strategy-guide.html', 'Guía de estrategia de Scrabble', 'Equilibrio del atril, bingos, enlaces, casillas especiales y final de partida.'],
      ['scrabble-vs-words-with-friends.html', 'Scrabble frente a Words With Friends', 'Valores de ficha, tableros, bonificaciones y diccionarios comparados.'],
      ['how-to-solve-anagrams.html', 'Resolver anagramas más rápido', 'Técnicas probadas para ordenar letras, con ejemplos reales.'],
      ['wordscapes-tips.html', 'Trucos para Wordscapes', 'Formas prácticas de superar niveles antes y encontrar palabras extra.'],
      ['word-list-explained.html', 'Nuestra lista de palabras explicada', 'De dónde viene nuestro diccionario y en qué se diferencia de los oficiales.'],
      ['wordfeud-tile-values.html', 'Valores de ficha de Wordfeud', 'Los valores oficiales de Wordfeud junto a Scrabble y Words With Friends.'],
      ['word-cookies-guide.html', 'Trucos para Word Cookies', 'Hábitos para superar niveles y comprobar qué palabras forman tus letras.']
    ],
    faq: [
      ['¿Cómo ordeno las letras para formar palabras?', 'Escribe tus letras en el cuadro de la parte superior. El solucionador las compara con unas 168.000 palabras y muestra todas las que puedes formar, primero las más largas y las de más puntos. La lista se actualiza mientras escribes.'],
      ['¿Cómo funcionan los comodines?', 'Escribe ? o * por cada comodín. Un comodín puede valer por cualquier letra, así que ?A? encuentra palabras como CAT, BAD y EAR. En Scrabble y Words With Friends un comodín vale cero puntos, y el solucionador lo refleja.'],
      ['¿Cuál es la diferencia entre los modos Scrabble y Words With Friends?', 'Los dos juegos usan valores de ficha distintos. Por ejemplo, la Q vale 10 en ambos, pero la H vale 4 en Scrabble y 3 en Words With Friends, y la U vale 1 en Scrabble y 2 en Words With Friends. Elige tu juego y los puntos de cada palabra cambian.'],
      ['¿Puedo buscar palabras que empiecen o terminen por una letra?', 'Sí. Usa las casillas Empieza por, Termina en y Contiene bajo las pestañas de juego. También puedes marcar Usar todas las letras para ver solo anagramas reales y tocar un filtro de longitud.'],
      ['¿Qué diccionario usa el solucionador?', 'Por defecto usa ENABLE, una lista abierta de unas 168.000 palabras. El menú Lista de palabras también ofrece una lista de palabras de uso diario y otra de grafías británicas. Ninguna es un diccionario oficial de Scrabble, así que comprueba siempre las palabras dudosas.'],
      ['¿Funciona para Wordfeud y Word Cookies?', 'Sí. Elige la pestaña Wordfeud para los valores oficiales de Wordfeud en inglés y la bonificación de 40 puntos, o Word Cookies para palabras de tres letras o más. Cada juego usa su propio diccionario, así que una palabra rara puede valer en uno y no en el otro.'],
      ['¿Qué es la lista de palabras de uso diario?', 'Es una lista más corta de palabras inglesas comunes, creada a partir de las listas gratuitas SCOWL y limitada a palabras que también están en ENABLE. Sirve para puzles informales. Vuelve a la lista completa para jugar al estilo Scrabble, donde se permiten palabras poco conocidas.'],
      ['¿Qué añade la lista de grafías británicas?', 'Añade grafías británicas como colour, centre y realise a la lista completa ENABLE, usando las listas gratuitas SCOWL. Ayuda con puzles de estilo británico. No es la lista oficial Collins, así que comprueba las palabras dudosas.'],
      ['¿Se envían mis datos a un servidor?', 'No. Todo el cálculo ocurre en tu navegador, así que las letras que escribes no se suben. Al tocar una palabra se puede pedir su definición a un servicio de diccionario gratuito de terceros. Consulta la Política de Privacidad para más detalles.'],
      ['¿Qué es el modo Wordscapes?', 'Los puzles de Wordscapes aceptan palabras de tres letras o más, así que este modo oculta las de dos letras y ordena por longitud. El modo Anagramas solo muestra palabras que usan todas tus letras.']
    ],
    foot: 'No está afiliado a Scrabble, Hasbro, Mattel, Words With Friends, Wordfeud, Word Cookies ni Wordscapes; todas las marcas pertenecen a sus propietarios.',
    ui: {
      'Word list': 'Lista de palabras',
      'Full list (ENABLE, about 168,000 words)': 'Lista completa (ENABLE, unas 168.000 palabras)',
      'Everyday words (common words only, smaller list)': 'Palabras de uso diario (solo comunes)',
      'UK spellings added (ENABLE plus British spellings)': 'Grafías británicas añadidas (ENABLE y británico)',
      'Starts with': 'Empieza por',
      'Ends with': 'Termina en',
      'Contains': 'Contiene',
      'Use all letters': 'Usar todas las letras',
      'LETTERS': 'LETRAS'
    },
    switchLabel: 'Idioma',
    points: 'Puntos',
    length: 'Longitud',
    az: 'A–Z'
  };

  /* ------------------------------------------------------------- helpers -- */

  function setMeta(attr, key, value) {
    var el = document.head.querySelector('meta[' + attr + '="' + key + '"]');
    if (!el) {
      el = document.createElement('meta');
      el.setAttribute(attr, key);
      document.head.appendChild(el);
    }
    el.setAttribute('content', value);
  }

  function setCanonical(href) {
    var el = document.head.querySelector('link[rel="canonical"]');
    if (el) el.setAttribute('href', href);
  }

  /* Replace the English strings inside the page's JSON-LD with the active
   * language so structured data and visible copy agree. */
  function translateSchema(d) {
    if (!d || !d.faq) return;
    var nodes = document.querySelectorAll('script[type="application/ld+json"]');
    Array.prototype.forEach.call(nodes, function (s) {
      var j;
      try { j = JSON.parse(s.textContent); } catch (e) { return; }
      var g = j['@graph'] || [j];
      g.forEach(function (n) {
        if (n['@type'] === 'FAQPage') {
          n.mainEntity = d.faq.map(function (q) {
            return { '@type': 'Question', name: q[0],
                     acceptedAnswer: { '@type': 'Answer', text: q[1] } };
          });
          n.inLanguage = L;
        }
        if (n['@type'] === 'WebApplication') {
          n.description = d.desc;
          n.inLanguage = L;
        }
        if (n['@type'] === 'WebSite') n.inLanguage = L;
      });
      s.textContent = JSON.stringify(j);
    });
  }

  function addAlternates() {
    document.head.querySelectorAll('link[rel="alternate"][data-ll]').forEach(function (n) { n.remove(); });
    var frag = document.createDocumentFragment();
    LANGS.filter(function (g) { return CONTENT_LANGS.indexOf(g.code) >= 0; }).forEach(function (g) {
      var lk = document.createElement('link');
      lk.rel = 'alternate';
      lk.hreflang = g.code;
      lk.href = g.code === 'en' ? BASE : BASE + '?lang=' + g.code;
      lk.setAttribute('data-ll', '1');
      frag.appendChild(lk);
    });
    var xd = document.createElement('link');
    xd.rel = 'alternate';
    xd.hreflang = 'x-default';
    xd.href = BASE;
    xd.setAttribute('data-ll', '1');
    frag.appendChild(xd);
    document.head.appendChild(frag);
  }

  function cards(list) {
    return list.map(function (c) {
      return '<a href="' + c[0] + '" style="display:block;background:var(--card);border:1px solid var(--line);' +
        'border-radius:12px;padding:.8rem 1rem;margin-top:.5rem;color:var(--fg)"><b>' + c[1] + '</b><br>' +
        '<span style="color:var(--mut)">' + c[2] + '</span></a>';
    }).join('');
  }

  function translateHome(d) {
    var h1 = document.getElementById('ll-h1');
    if (h1) h1.textContent = d.h1;
    var sub = document.getElementById('ll-sub');
    if (sub) sub.innerHTML = d.sub;

    var prose = document.getElementById('ll-prose');
    if (prose) prose.innerHTML = d.prose;

    var tools = document.getElementById('ll-tools');
    if (tools) {
      /* lang-new.js carries the cards added after the dictionaries were
         written; merge, never replace, so the older lists stay translated. */
      var extra = (window.__llNew && window.__llNew[L]) || {};
      var toolCards = d.tools.concat(extra.tools || []);
      var guideCards = d.guides.concat(extra.guides || []);
      tools.innerHTML =
        '<h2 class="text-lg font-bold" style="color:var(--fg)">' + d.toolsTitle + '</h2>' +
        cards(toolCards) +
        '<h2 class="text-lg font-bold" style="color:var(--fg);margin-top:1.5rem">' + d.guidesTitle + '</h2>' +
        cards(guideCards);
    }

    var faq = document.getElementById('ll-faq');
    if (faq) {
      faq.innerHTML = '<h2 class="text-lg font-bold" style="color:var(--fg)">' + d.faqTitle + '</h2>' +
        d.faq.map(function (q) {
          return '<details><summary>' + q[0] + '</summary>' +
            '<p style="color:var(--mut)">' + q[1] + '</p></details>';
        }).join('');
    }

    var ft = document.querySelector('footer.ft p');
    if (ft) ft.textContent = '\u00A9 2026 LetterLoom. ' + d.foot;

    var q = document.getElementById('q');
    if (q) q.setAttribute('placeholder', d.ui.LETTERS);
    document.querySelectorAll('label').forEach(function (lab) {
      var t = lab.childNodes[0];
      if (t && t.nodeType === 3 && d.ui[t.textContent.trim()] !== undefined) {
        t.textContent = d.ui[t.textContent.trim()];
      }
    });
    var opts = document.querySelectorAll('#k option');
    Array.prototype.forEach.call(opts, function (o) {
      if (d.ui[o.textContent.trim()]) o.textContent = d.ui[o.textContent.trim()];
    });
    var th = document.getElementById('th');
    if (th) th.textContent = (C[L] || C.en).theme;
  }

  function showNotice(d) {
    var main = document.querySelector('main');
    if (!main || document.getElementById('ll-notice')) return;
    var p = document.createElement('p');
    p.id = 'll-notice';
    p.lang = 'en';
    p.style.cssText = 'margin:1rem 0;padding:.7rem .9rem;border:1px solid var(--line);border-radius:10px;background:var(--card);font-size:.9rem';
    var a = document.createElement('a');
    a.href = location.pathname;
    a.setAttribute('data-nolang', '1');
    a.textContent = 'English';
    a.style.cssText = 'color:var(--acc);text-decoration:underline';
    p.textContent = d.notice + ' ';
    p.appendChild(a);
    main.insertBefore(p, main.firstChild);
  }

  /* The switcher itself is a <details> menu of real <a> links, written by the
   * build scripts, so it opens, closes and navigates without JavaScript. This
   * only labels the button for the active language, marks the current choice
   * and points the links at the current page. */
  function syncLang() {
    var box = document.querySelector('.ll-lang');
    if (!box) return;
    var label = 'English';
    LANGS.forEach(function (g) { if (g.code === L) label = g.label; });
    var cur = box.querySelector('.ll-cur');
    if (cur) { cur.textContent = label; cur.setAttribute('lang', L); }
    var sr = box.querySelector('.ll-sr');
    if (sr) sr.textContent = (C[L] || C.en).lang;
    Array.prototype.forEach.call(box.querySelectorAll('.ll-lang-menu a'), function (a) {
      var code = a.getAttribute('hreflang') || 'en';
      if (code === L) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
      if (L !== 'en' && !document.documentElement.hasAttribute('data-static')) {
        a.setAttribute('href', location.pathname + (code === 'en' ? '' : '?lang=' + code));
      }
    });
    if (box.getAttribute('data-ll-bound')) return;
    box.setAttribute('data-ll-bound', '1');
    box.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('a') : null;
      if (!a) return;
      try { localStorage.setItem('ll-lang', a.getAttribute('hreflang') || 'en'); } catch (err) {}
    });
  }

  /* Translate the chrome that is repeated on every page. */
  function chrome() {
    var c = C[L] || C.en;
    var order = ['guides.html', 'about.html', 'contact.html', 'word-lists.html',
                 'credits.html', 'privacy.html', 'cookies.html', 'terms.html'];
    var nav = document.querySelector('footer nav');
    if (nav) {
      Array.prototype.forEach.call(nav.querySelectorAll('a'), function (a) {
        var h = (a.getAttribute('href') || '').split('#')[0].split('?')[0];
        var i = order.indexOf(h);
        if (i >= 0 && c.foot[i]) a.textContent = c.foot[i];
      });
    }
    var th = document.getElementById('th');
    if (th && c.theme) th.textContent = c.theme;
    if (th && c.themeLabel) th.setAttribute('aria-label', c.themeLabel);
    /* Footer share row: the verb is translated, the network names stay brands. */
    var social = document.querySelector('.ft-social');
    if (social) {
      var share = c.share || 'Share';
      social.setAttribute('aria-label', share);
      var lab = social.querySelector('.ft-social-label');
      if (lab) lab.textContent = share;
      Array.prototype.forEach.call(social.querySelectorAll('a[data-net]'), function (a) {
        a.setAttribute('aria-label', share + ' \u00b7 ' + a.getAttribute('data-net'));
      });
    }
    /* Header tools menu and the Guides link that sits beside the language
       switcher: translate the labels, then give every link the active
       language. The menu is a <details> of real links, so it already opens,
       closes and navigates before any of this runs. */
    var nav = document.querySelector('.ll-nav');
    var g = nav ? nav.querySelector('.hdr-guides') : document.querySelector('.hdr-guides');
    if (nav) {
      var sum = nav.querySelector('.ll-tools summary');
      var lbl = nav.querySelector('.ll-tools .ll-lbl');
      if (lbl && c.tools) lbl.textContent = c.tools;
      if (sum) sum.setAttribute('aria-label', c.tools || 'Tools');
      if (c.toolNames) {
        Array.prototype.forEach.call(nav.querySelectorAll('.ll-tools-menu a[data-tool]'),
          function (a) {
            var t = c.toolNames[a.getAttribute('data-tool')];
            if (t) a.textContent = t;
          });
      }
      if (c.foot && c.foot[0]) nav.setAttribute('aria-label', c.foot[0]);
    }
    if (g) {
      if (c.guides) g.textContent = c.guides;
      if (c.foot && c.foot[0]) g.setAttribute('aria-label', c.foot[0]);
      if (L !== 'en' && location.pathname.indexOf('/' + L + '/') < 0) {
        g.setAttribute('href', location.pathname.replace(/[^/]*$/, '') + L + '/guides.html');
      }
    }
    /* The nav links carry data-nolang so localiseLink leaves their relative
       path alone: on a page inside /xx/ the link must stay ../tool.html and
       take the language in the query string, not be resolved against /xx/. */
    if (nav && L !== 'en' && !document.documentElement.hasAttribute('data-static')) {
      Array.prototype.forEach.call(nav.querySelectorAll('a[href]'), function (a) {
        var raw = a.getAttribute('href') || '';
        if (!raw || /^(#|mailto:|tel:|javascript:|data:|https?:)/i.test(raw)) return;
        var path = raw.split('#')[0].replace(/[?&]lang=[^&]*/, '');
        a.setAttribute('href', path + (path.indexOf('?') >= 0 ? '&' : '?') + 'lang=' + L);
      });
    }
    syncLang();
  }

  /* Every internal link must carry the active language, otherwise the next
   * page loads with no hint and falls back to English. */
  function localiseLink(a) {
    if (!a || L === 'en') return;
    if (a.hasAttribute('data-nolang') || (a.closest && a.closest('.ll-lang'))) return;
    var raw = a.getAttribute('href');
    if (!raw || /^(#|mailto:|tel:|javascript:|data:)/i.test(raw)) return;
    var u;
    try { u = new URL(raw, location.href); } catch (e) { return; }
    if (u.origin !== location.origin) return;
    /* Older pages inside /xx/ only had the home page, so a link written there
       had to point at the English page and carry the language in the query.
       Localized pages now exist for real, and stripping the directory would
       bounce the visitor back to English, so only do it away from /xx/. */
    var dir = '/' + L + '/';
    var at = u.pathname.indexOf(dir);
    var here = location.pathname.indexOf(dir) >= 0;
    if (at >= 0 && !here) u.pathname = u.pathname.slice(0, at + 1) + u.pathname.slice(at + dir.length);
    if (u.pathname === '/') u.pathname = '/index.html';
    u.searchParams.set('lang', L);
    a.setAttribute('href', u.pathname + (u.search || '') + u.hash);
  }

  function linkLang() {
    document.querySelectorAll('a[href]').forEach(localiseLink);
    /* results and other widgets render links after load: fix them on the way out */
    document.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('a[href]') : null;
      if (!a) return;
      localiseLink(a);
    }, true);
  }

  /* Tool pages build their results with JavaScript, so the fixed phrases
   * that arrive after load need translating too. `ui` holds exact strings and
   * `uix` holds [regex, replacement] pairs for the sentences built from
   * numbers; both are applied to text nodes only, never to markup. */
  function toolPhrases(p) {
    var U = p.ui || {}, X = p.uix || [];
    if (!Object.keys(U).length && !X.length) return;
    var root = document.querySelector('main') || document.body;
    if (!root) return;
    /* Labels the tools generate (placeholders and aria-labels on the cells
     * they build) are attributes, not text nodes, so they need their own
     * pass with the same maps. */
    function swapAttr(el, name) {
      var a = el.getAttribute(name);
      if (!a) return;
      var t = a.trim(), i;
      if (Object.prototype.hasOwnProperty.call(U, t)) {
        if (U[t] !== t) el.setAttribute(name, U[t]);
        return;
      }
      for (i = 0; i < X.length; i++) {
        var re = new RegExp(X[i][0]);
        if (!re.test(t)) continue;
        el.setAttribute(name, t.replace(re, X[i][1]));
        return;
      }
    }
    function attrPass() {
      var list = root.querySelectorAll('[placeholder],[aria-label]');
      for (var j = 0; j < list.length; j++) {
        swapAttr(list[j], 'placeholder');
        swapAttr(list[j], 'aria-label');
      }
    }
    function pass() {
      var it = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null, false), n, t, v, i;
      while ((n = it.nextNode())) {
        t = n.nodeValue.trim();
        if (!t) continue;
        if (Object.prototype.hasOwnProperty.call(U, t)) {
          if (U[t] !== t) n.nodeValue = n.nodeValue.replace(t, U[t]);
          continue;
        }
        for (i = 0; i < X.length; i++) {
          var re = new RegExp(X[i][0]);
          if (!re.test(t)) continue;
          v = t.replace(re, X[i][1]);
          if (v !== t) n.nodeValue = n.nodeValue.replace(t, v);
          break;
        }
      }
      attrPass();
    }
    pass();
    if (!window.MutationObserver) return;
    var mo = new MutationObserver(function () {
      mo.disconnect();
      pass();
      mo.observe(root, { childList: true, subtree: true, characterData: true });
    });
    mo.observe(root, { childList: true, subtree: true, characterData: true });
  }

  /* Generated list pages and the tool pages ship their own translated text
   * (window.__llPT). Page dictionaries use `t` for the data-t map; the older
   * flat list-page dictionaries keep their keys at the top level. */
  function applyPage() {
    var PT = window.__llPT, p = PT && PT[L];
    if (!p) return false;
    var map = p.t || p;
    document.querySelectorAll('[data-t]').forEach(function (el) {
      var v = map[el.getAttribute('data-t')];
      if (v !== undefined && v !== null) el.innerHTML = v;
    });
    document.querySelectorAll('[data-t-ph]').forEach(function (el) {
      var v = map[el.getAttribute('data-t-ph')];
      if (v) el.setAttribute('placeholder', v);
    });
    document.querySelectorAll('[data-t-aria]').forEach(function (el) {
      var v = map[el.getAttribute('data-t-aria')];
      if (v) el.setAttribute('aria-label', v);
    });
    toolPhrases(p);
    var plain = function (h) { return String(h == null ? '' : h).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(); };
    var title = plain(map.h1) || document.title.replace(/\s*\|\s*LetterLoom$/, '');
    document.title = title + ' | LetterLoom';
    var desc = plain(map.intro) || plain(map.lead) || plain(map.p2) || plain(p.h1);
    setMeta('name', 'description', desc);
    setMeta('property', 'og:title', title);
    setMeta('property', 'og:description', desc);
    setMeta('name', 'twitter:title', title);
    setMeta('name', 'twitter:description', desc);
    document.documentElement.lang = L;
    document.documentElement.dir = (L === 'ar') ? 'rtl' : 'ltr';
    /* Keep structured data honest: the visible page is translated, so the
       WebApplication node must say so and carry the translated name. */
    document.querySelectorAll('script[type="application/ld+json"]').forEach(function (s) {
      var j;
      try { j = JSON.parse(s.textContent); } catch (e) { return; }
      var g = j['@graph'] || [j], touched = false;
      g.forEach(function (n) {
        if (!n || typeof n !== 'object') return;
        if (n.inLanguage !== L) { n.inLanguage = L; touched = true; }
        if (n['@type'] === 'WebApplication' || n['@type'] === 'SoftwareApplication') {
          if (title && n.name !== title) { n.name = title; touched = true; }
          if (desc && n.description !== desc) { n.description = desc; touched = true; }
        }
      });
      if (touched) s.textContent = JSON.stringify(j);
    });
    return true;
  }

  /* ------------------------------------------------------------- execute -- */

  chrome();
  /* Static /xx/ pages already carry their own copy, canonical and schema; they
   * only need their links kept in the same language. */
  var staticPage = document.documentElement.hasAttribute('data-static');
  var translated = false;
  if (!staticPage && L !== 'en') translated = applyPage();

  if (!staticPage && L !== 'en') {
    var d = T[L];
    if (PAGE === 'home' && d) {
      document.title = d.title;
      setMeta('name', 'description', d.desc);
      setMeta('property', 'og:title', d.title);
      setMeta('property', 'og:description', d.desc);
      setMeta('property', 'og:url', BASE + '?lang=' + L);
      setMeta('name', 'twitter:title', d.title);
      setMeta('name', 'twitter:description', d.desc);
      setCanonical(BASE + L + '/');
      document.documentElement.lang = L;
      document.documentElement.dir = (L === 'ar') ? 'rtl' : 'ltr';
      translateHome(d);
      translateSchema(d);
    } else if (!translated) {
      /* long-form pages still only have English body copy, so the language
       * attribute has to say so */
      document.documentElement.lang = 'en';
      document.documentElement.dir = 'ltr';
      showNotice(d || { notice: (C[L] || C.en).notice });
    }
  }
  linkLang();
  document.documentElement.classList.remove('ll-pending');
})();
