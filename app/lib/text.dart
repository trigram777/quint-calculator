/// Every piece of text the app shows.
library;

const String appVersion = '1.0.2';

const String appTitle = 'Quint Calculator';

const String emptyHint = 'Tap your cards in the order you drew them: three or more.';
String addMore(int n) =>
    'Add ${n == 1 ? 'one more card' : '$n more cards'}: a spread has three or more.';
const String readyHint = 'Add the rest of your spread, then calculate its quint.';
const String fullHint = 'The spread is full: calculate its quint.';
const String calculate = 'Calculate';
const String quintHeading = 'The quint';
const String quintNote = 'Each Major from I to XXI is exactly as likely: 1 in 21.';

const String spreadHeading = 'Your spread';
String spreadCount(int n, int most) => '$spreadHeading ($n of $most)';
String spreadDone(int n) => '$spreadHeading ($n cards)';
const String undo = 'Undo';
const String clear = 'Clear';
const String newSpread = 'New spread';

const String majorsHeading = 'The Majors';
const List<String> suitHeadings = ['Bâtons', 'Coupes', 'Épées', 'Deniers'];

/// How a screen reader hears a card already in the spread.
String inSpread(int position) => 'card $position in your spread';

const String about = 'About';
const List<String> aboutParagraphs = [
  'The quint, short for quintessence card, is derived from the cards present in a Tarot '
      'spread. Adding the cards’ numbers and determining the quint with the standard digit-sum '
      'reduction method has several issues: Depending on the length of the spread, certain '
      'Major Arcana can never be the quint (in a spread of three Major Arcana, it is '
      'impossible for either the Magician or the Popess to be the quint). Moreover it is far more likely for '
      'a certain core set of cards to be the quint, but since the Tarot spread itself is '
      'created from exactly equal probabilities (when you draw a card from a deck, it is '
      'equally likely that you will draw any one of the available cards), it stands to reason '
      'that it should be exactly equally likely for any one Major Arcana card to be the quint.',
  'This calculator takes any spread length and derives its quint with an exactly equal '
      'likelihood of being any of the Major Arcana cards. It reads the spread in the order the '
      'cards were drawn: each card counts its place among the cards still in the deck when it '
      'was drawn. For any spread of three to twenty cards, drawn from the 22 Majors or all 78, '
      'each numbered Major, I to XXI, is exactly as likely to be the quint as any other. '
      'Following the convention of Alejandro Jodorowsky, the Fool has no number and thus can '
      'appear in the spread but is never the quint. All of this is why the order you enter the '
      'cards in matters, and why its quint is not the one you would add up by hand.',
];
const String proofLead = 'How the math works, proved, for specialists:';
const String proofAddress = 'hepteract.com/quint/proof/';
const String sobriety =
    'It is a calculator, and it gives no meanings or prognostications. It is free, and it '
    'collects nothing.';
const String credit =
    'The cards: CBD Tarot de Marseille by Dr. Yoav Ben-Dov, www.cbdtarot.com, CC BY-NC-SA 3.0, '
    'upscaled for Tarot-Ching. The Quint Calculator is by Chris Coleman (hepteract.com).';
const String sourceLead =
    'The code is free software under the GNU General Public License, version 3 or later:';
const String sourceAddress = 'github.com/trigram777/quint-calculator';
const String artLicense = 'The cards’ license';
const String packageLicenses = 'Licenses';
String version(String v) => 'Version $v';
