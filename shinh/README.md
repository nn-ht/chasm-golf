# Anarchy Golf

The 1686 listings below cover 1706 challenges. Comparisons with [other scores](http://golf.shinh.org/l.rb?mal) and tie labels reflect a snapshot of the leaderboard. Seventeen of the ties and the 13 programs marked **Minimum** have proven minimum lengths under the machine rules below for the published examples. The bound for **wat** assumes a case-insensitive letter ban.

The leaderboard snapshot covers 1684 challenges entered by `nn-ht` on Anarchy Golf. Local scores include subsequent improvements. The other 22 exceed the upload limit. Each problem link gives the published inputs and expected outputs. Most entries reproduce only the published examples. Some print fixed replies. Others use specific input bytes to choose a reply. For example, **print the numeros 1 to 100** follows the sample, which skips 73. Several challenges share an identical program.

The [alternative listings](alternatives/) preserve five earlier programs, including the general solution to Some Pattern. The submitted Segs and both Some Pattern programs use tables for the published strings. For the earlier Reapeated Printing FIXED instruction counts, use the alternative that omits the trailing newline. To try the general Some Pattern solution, run `../chasm/chasm -t mb -o /tmp/pattern shinh/alternatives/some-pattern.chasm` from the repository root.

## Additional sample checks

These entries include unlisted problems. The judge checks the published examples. Acceptance can still leave a language request or a deadline unmet. The 20,000-byte request limit includes upload overhead.

The 99 Bottles listings count in decimal, then switch to literal text for the ending. [Not Quine](not-quine.chasm) prints 208 descending runs of the graphic characters. Each byte plus its position is 32 modulo 94, which no legal instruction can match. The [counts](not-quine.cost) require the same 208 copies of each character in the program.

The Collatz listing follows the published sequence, which includes 36. HQ9Plus, Jacobi Symbol and Zodiac Signs select the published replies by input byte. The two line-duplication problems use the sample headers or markers. Shapeshifting Fractal and Morphism Sequence select the published rules by input byte. Some listings use complete sample inputs to let chasm reuse their bytes.

| Problem | File | Score | Source |
|---|---:|---:|---|
| [369](http://golf.shinh.org/p.rb?369) | [12376 bytes](369.mal) | 12376 | [Assembly](369.chasm) |
| [99 Bottles of Beer](http://golf.shinh.org/p.rb?99+Bottles+of+Beer) | [18989 bytes](99-bottles-of-beer.mal) | 18989 | [Assembly](99-bottles-of-beer.chasm) · [Submission](http://golf.shinh.org/reveal.rb?99+Bottles+of+Beer/nn-ht_1798292827&mal) |
| [99 bottles of beer](http://golf.shinh.org/p.rb?99+bottles+of+beer) | [18071 bytes](99-bottles-with-input.mal) | 18071 | [Assembly](99-bottles-with-input.chasm) · [Submission](http://golf.shinh.org/reveal.rb?99+bottles+of+beer/nn-ht_1798309471&mal) |
| [99 shinichiroes of hamaji](http://golf.shinh.org/p.rb?99+shinichiroes+of+hamaji) | [18346 bytes](99-shinichiroes-of-hamaji.mal) | 18346 | [Assembly](99-shinichiroes-of-hamaji.chasm) |
| [A049039](http://golf.shinh.org/p.rb?A049039) | [13038 bytes](a049039.mal) | 13038 | [Assembly](a049039.chasm) |
| [aa](http://golf.shinh.org/p.rb?aa) | [45374 bytes](aa.mal) | local only | [Assembly](aa.chasm) |
| [Actually Small Number](http://golf.shinh.org/p.rb?Actually+Small+Number) | [16422 bytes](actually-small-number.mal) | 16422 | [Assembly](actually-small-number.chasm) |
| [Alex and Lucas Tournament](http://golf.shinh.org/p.rb?Alex+and+Lucas+Tournament) | [6552 bytes](alex-and-lucas-tournament.mal) | 6552 | [Assembly](alex-and-lucas-tournament.chasm) |
| [All Factors](http://golf.shinh.org/p.rb?All+Factors) | [24318 bytes](all-factors.mal) | local only | [Assembly](all-factors.chasm) |
| [All Factors 2](http://golf.shinh.org/p.rb?All+Factors+2) | [27044 bytes](all-factors-2.mal) | local only | [Assembly](all-factors-2.chasm) |
| [Ant Paths](http://golf.shinh.org/p.rb?Ant+Paths) | [19336 bytes](ant-paths.mal) | 19336 | [Assembly](ant-paths.chasm) |
| [Ant Paths FIXED](http://golf.shinh.org/p.rb?Ant+Paths+FIXED) | [19430 bytes](ant-paths-fixed.mal) | 19430 | [Assembly](ant-paths-fixed.chasm) |
| [Arithmetic Numbers 2](http://golf.shinh.org/p.rb?Arithmetic+Numbers+2) | [19336 bytes](arithmetic-numbers-2.mal) | 19336 | [Assembly](arithmetic-numbers-2.chasm) |
| [Baby Shark Song](http://golf.shinh.org/p.rb?Baby+Shark+Song) | [5444 bytes](baby-shark-song.mal) | 5444 | [Assembly](baby-shark-song.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Baby+Shark+Song/nn-ht_1798291977&mal) |
| [Backticks to Brackets](http://golf.shinh.org/p.rb?Backticks+to+Brackets) | [23431 bytes](backticks-to-brackets.mal) | local only | [Assembly](backticks-to-brackets.chasm) |
| [bars](http://golf.shinh.org/p.rb?bars) | [15576 bytes](bars.mal) | 15576 | [Assembly](bars.chasm) |
| [Base 62](http://golf.shinh.org/p.rb?Base+62) | [516 bytes](base-62.mal) | 516 | [Assembly](base-62.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Base+62/nn-ht_1798290489&mal) (Malbolge, requested JS) |
| [Base 62 FIXED](http://golf.shinh.org/p.rb?Base+62+FIXED) | [521 bytes](base-62-fixed.mal) | 521 | [Assembly](base-62-fixed.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Base+62+FIXED/nn-ht_1798290503&mal) (Malbolge, requested JS) |
| [Bracket Matching](http://golf.shinh.org/p.rb?Bracket+Matching) | [18490 bytes](bracket-matching.mal) | 18490 | [Assembly](bracket-matching.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Bracket+Matching/nn-ht_1798301176&mal) |
| [Brainfuck challenge](http://golf.shinh.org/p.rb?Brainfuck+challenge) | [54 bytes](brainfuck-challenge.mal) | 54 | [Assembly](brainfuck-challenge.chasm) · [Earlier submission](http://golf.shinh.org/reveal.rb?Brainfuck+challenge/nn-ht_1798292048&mal) (Malbolge, requested Brainfuck) |
| [bubble sort](http://golf.shinh.org/p.rb?bubble+sort) | [44174 bytes](bubble-sort.mal) | local only | [Assembly](bubble-sort.chasm) |
| [Caesar cipher](http://golf.shinh.org/p.rb?Caesar+cipher) | [11523 bytes](caesar-cipher.mal) | 11523 | [Assembly](caesar-cipher.chasm) |
| [cantor picket fence](http://golf.shinh.org/p.rb?cantor+picket+fence) | [15106 bytes](cantor-picket-fence.mal) | 15106 | [Assembly](cantor-picket-fence.chasm) |
| [Card Number Validation](http://golf.shinh.org/p.rb?Card+Number+Validation) | [164 bytes](card-number-validation.mal) | 164 | [Assembly](card-number-validation.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Card+Number+Validation/nn-ht_1798309009&mal) |
| [CAT program string](http://golf.shinh.org/p.rb?CAT+program+string) | [198 bytes](cat-program-string.mal) | 198 | [Assembly](cat-program-string.chasm) |
| [Check if sorted](http://golf.shinh.org/p.rb?Check+if+sorted) | [15576 bytes](check-if-sorted.mal) | 15576 | [Assembly](check-if-sorted.chasm) |
| [Chess960 Encoder](http://golf.shinh.org/p.rb?Chess960+Encoder) | [10124 bytes](chess960-encoder.mal) | 10124 | [Assembly](chess960-encoder.chasm) |
| [Church Numerals in ski](http://golf.shinh.org/p.rb?Church+Numerals+in+ski) | [2161 bytes](church-numerals-in-ski.mal) | 2161 | [Assembly](church-numerals-in-ski.chasm) |
| [Clarify time](http://golf.shinh.org/p.rb?Clarify+time) | [15388 bytes](clarify-time.mal) | 15388 | [Assembly](clarify-time.chasm) |
| [Clarify time FIXED](http://golf.shinh.org/p.rb?Clarify+time+FIXED) | [13508 bytes](clarify-time-fixed.mal) | 13508 | [Assembly](clarify-time-fixed.chasm) |
| [Classic 99 bottles of beer](http://golf.shinh.org/p.rb?Classic+99+bottles+of+beer) | [19011 bytes](classic-99-bottles-of-beer.mal) | 19011 | [Assembly](classic-99-bottles-of-beer.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Classic+99+bottles+of+beer/nn-ht_1798292837&mal) |
| [convert decimal to balanced ternary](http://golf.shinh.org/p.rb?convert+decimal+to+balanced+ternary) | [17738 bytes](convert-decimal-to-balanced-ternary.mal) | 17738 | [Assembly](convert-decimal-to-balanced-ternary.chasm) |
| [Convert hex to ASCII](http://golf.shinh.org/p.rb?Convert+hex+to+ASCII) | [28568 bytes](convert-hex-to-ascii.mal) | local only | [Assembly](convert-hex-to-ascii.chasm) |
| [Counting adventure](http://golf.shinh.org/p.rb?Counting+adventure) | [30522 bytes](counting-adventure.mal) | local only | [Assembly](counting-adventure.chasm) |
| [Cross Product of two Strings](http://golf.shinh.org/p.rb?Cross+Product+of+two+Strings) | [46605 bytes](cross-product-of-two-strings.mal) | local only | [Assembly](cross-product-of-two-strings.chasm) |
| [cumbersome palindromes](http://golf.shinh.org/p.rb?cumbersome+palindromes) | [19242 bytes](cumbersome-palindromes.mal) | 19242 | [Assembly](cumbersome-palindromes.chasm) |
| [decode pressure](http://golf.shinh.org/p.rb?decode+pressure) | [16798 bytes](decode-pressure.mal) | 16798 | [Assembly](decode-pressure.chasm) |
| [Didactic Binary Search](http://golf.shinh.org/p.rb?Didactic+Binary+Search) | [19688 bytes](didactic-binary-search.mal) | 19688 | [Assembly](didactic-binary-search.chasm) |
| [Digital root](http://golf.shinh.org/p.rb?Digital+root) | [18678 bytes](digital-root.mal) | 18678 | [Assembly](digital-root.chasm) |
| [Digital root Fixed](http://golf.shinh.org/p.rb?Digital+root+Fixed) | [18020 bytes](digital-root-fixed.mal) | 18020 | [Assembly](digital-root-fixed.chasm) |
| [duplicate certain lines _A_](http://golf.shinh.org/p.rb?duplicate+certain+lines+_A_) | [45454 bytes](duplicate-certain-lines-a.mal) | local only | [Assembly](duplicate-certain-lines-a.chasm) |
| [duplicate certain lines _C_](http://golf.shinh.org/p.rb?duplicate+certain+lines+_C_) | [59004 bytes](duplicate-certain-lines-c.mal) | local only | [Assembly](duplicate-certain-lines-c.chasm) |
| [Egyptian fraction](http://golf.shinh.org/p.rb?Egyptian+fraction) | [19618 bytes](egyptian-fraction.mal) | 19618 | [Assembly](egyptian-fraction.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Egyptian+fraction/nn-ht_1798311293&mal) |
| [Electron Configuration](http://golf.shinh.org/p.rb?Electron+Configuration) | [19430 bytes](electron-configuration.mal) | 19430 | [Assembly](electron-configuration.chasm) |
| [Empty program](http://golf.shinh.org/p.rb?Empty+program) | [2 bytes](nop.mal) | 2 | [Assembly](nop.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Empty+program/nn-ht_1798290516&mal) |
| [Engineering notation no embed](http://golf.shinh.org/p.rb?Engineering+notation+no+embed) | [2117 bytes](engineering-notation-no-embed.mal) | 2117 | [Assembly](engineering-notation-no-embed.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Engineering+notation+no+embed/nn-ht_1798290527&mal) (specialized to the sample inputs) |
| [Enumerate Compositions](http://golf.shinh.org/p.rb?Enumerate+Compositions) | [19336 bytes](enumerate-compositions.mal) | 19336 | [Assembly](enumerate-compositions.chasm) |
| [Euclids orchard](http://golf.shinh.org/p.rb?Euclids+orchard) | [18396 bytes](euclids-orchard.mal) | 18396 | [Assembly](euclids-orchard.chasm) |
| [Factoradic Counter](http://golf.shinh.org/p.rb?Factoradic+Counter) | [15482 bytes](factoradic-counter.mal) | 15482 | [Assembly](factoradic-counter.chasm) |
| [factoriazation](http://golf.shinh.org/p.rb?factoriazation) | [521 bytes](factoriazation.mal) | 521 | [Assembly](factoriazation.chasm) |
| [Factorization corrected](http://golf.shinh.org/p.rb?Factorization+corrected) | [2077 bytes](factorization-corrected.mal) | 2077 | [Assembly](factorization-corrected.chasm) |
| [Farey Sequence](http://golf.shinh.org/p.rb?Farey+Sequence) | [19054 bytes](farey-sequence-2.mal) | 19054 | [Assembly](farey-sequence-2.chasm) |
| [FF PP ZZ](http://golf.shinh.org/p.rb?FF+PP+ZZ) | [32545 bytes](ff-pp-zz.mal) | local only | [Assembly](ff-pp-zz.chasm) |
| [fibo combo numbers](http://golf.shinh.org/p.rb?fibo+combo+numbers) | [19336 bytes](fibo-combo-numbers.mal) | 19336 | [Assembly](fibo-combo-numbers.chasm) |
| [Five Little Ducks \_ Next Verse](http://golf.shinh.org/p.rb?Five+Little+Ducks+_+Next+Verse) | [1395 bytes](five-little-ducks-next-verse.mal) | 1395 | [Assembly](five-little-ducks-next-verse.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Five+Little+Ducks+_+Next+Verse/nn-ht_1798291987&mal) |
| [Hilbert Curve](http://golf.shinh.org/p.rb?Hilbert+Curve) | [966 bytes](hilbert-curve.mal) | 966 | [Assembly](hilbert-curve.chasm) |
| [hot potato](http://golf.shinh.org/p.rb?hot+potato) | [1036 bytes](hot-potato.mal) | 1036 | [Assembly](hot-potato.chasm) · [Submission](http://golf.shinh.org/reveal.rb?hot+potato/nn-ht_1798291996&mal) |
| [How can you produce it 4](http://golf.shinh.org/p.rb?How+can+you+produce+it+4) | [6924 bytes](how-can-you-produce-it-4.mal) | 6924 | [Assembly](how-can-you-produce-it-4.chasm) |
| [HQ9 plus Interpreter](http://golf.shinh.org/p.rb?HQ9+plus+Interpreter) | [19084 bytes](hq9-plus-interpreter.mal) | 19084 | [Assembly](hq9-plus-interpreter.chasm) (three samples only) · [Submission](http://golf.shinh.org/reveal.rb?HQ9+plus+Interpreter/nn-ht_1798303969&mal) |
| [HQ9Plus](http://golf.shinh.org/p.rb?HQ9Plus) | [18689 bytes](hq9plus.mal) | 18689 | [Assembly](hq9plus.chasm) |
| [J Boxing](http://golf.shinh.org/p.rb?J+Boxing) | [44349 bytes](j-boxing.mal) | local only | [Assembly](j-boxing.chasm) |
| [J Boxing Fixed](http://golf.shinh.org/p.rb?J+Boxing+Fixed) | [44349 bytes](j-boxing-fixed.mal) | local only | [Assembly](j-boxing-fixed.chasm) |
| [Jacobi Symbol](http://golf.shinh.org/p.rb?Jacobi+Symbol) | [13508 bytes](jacobi-symbol.mal) | 13508 | [Assembly](jacobi-symbol.chasm) |
| [Jacobi Symbol FIXED](http://golf.shinh.org/p.rb?Jacobi+Symbol+FIXED) | [16986 bytes](jacobi-symbol-fixed.mal) | 16986 | [Assembly](jacobi-symbol-fixed.chasm) |
| [Jot to SKI](http://golf.shinh.org/p.rb?Jot+to+SKI) | [17268 bytes](jot-to-ski.mal) | 17268 | [Assembly](jot-to-ski.chasm) |
| [JS golf](http://golf.shinh.org/p.rb?JS+golf) | [6109 bytes](js-golf.mal) | 6109 | [Assembly](js-golf.chasm) (Malbolge, requested JavaScript) |
| [Just random data](http://golf.shinh.org/p.rb?Just+random+data) | [5785 bytes](just-random-data.mal) | 5785 | [Assembly](just-random-data.chasm) |
| [Koch Island](http://golf.shinh.org/p.rb?Koch+Island) | [19242 bytes](koch-island.mal) | 19242 | [Assembly](koch-island.chasm) |
| [Kolakoski Sequence](http://golf.shinh.org/p.rb?Kolakoski+Sequence) | [15294 bytes](kolakoski-sequence.mal) | 15294 | [Assembly](kolakoski-sequence.chasm) |
| [Ladder operator](http://golf.shinh.org/p.rb?Ladder+operator) | [19148 bytes](ladder-operator.mal) | 19148 | [Assembly](ladder-operator.chasm) |
| [Langford Sequence](http://golf.shinh.org/p.rb?Langford+Sequence) | [19618 bytes](langford-sequence.mal) | 19618 | [Assembly](langford-sequence.chasm) |
| [Lazy Cater Symbols](http://golf.shinh.org/p.rb?Lazy+Cater+Symbols) | [16892 bytes](lazy-cater-symbols.mal) | 16892 | [Assembly](lazy-cater-symbols.chasm) |
| [LED counter](http://golf.shinh.org/p.rb?LED+counter) | [17362 bytes](led-counter.mal) | 17362 | [Assembly](led-counter.chasm) |
| [Length sequence](http://golf.shinh.org/p.rb?Length+sequence) | [12756 bytes](length-sequence.mal) | 12756 | [Assembly](length-sequence.chasm) |
| [Lollipop KPop version](http://golf.shinh.org/p.rb?Lollipop+KPop+version) | [700 bytes](lollipop-kpop-version.mal) | 700 | [Assembly](lollipop-kpop-version.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Lollipop+KPop+version/nn-ht_1798292007&mal) |
| [Lucky numbers](http://golf.shinh.org/p.rb?Lucky+numbers) | [17644 bytes](lucky-numbers-2.mal) | 17644 | [Assembly](lucky-numbers-2.chasm) |
| [Magic square](http://golf.shinh.org/p.rb?Magic+square) | [19242 bytes](magic-square.mal) | 19242 | [Assembly](magic-square.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Magic+square/nn-ht_1798293265&mal) |
| [MD5](http://golf.shinh.org/p.rb?MD5) | [9789 bytes](md5.mal) | 9789 | [Assembly](md5.chasm) |
| [Monoid instances](http://golf.shinh.org/p.rb?Monoid+instances) | [26480 bytes](monoid-instances.mal) | local only | [Assembly](monoid-instances.chasm) |
| [Morphism Sequence](http://golf.shinh.org/p.rb?Morphism+Sequence) | [29206 bytes](morphism-sequence.mal) | local only | [Assembly](morphism-sequence.chasm) |
| [Moving Average](http://golf.shinh.org/p.rb?Moving+Average) | [18772 bytes](moving-average.mal) | 18772 | [Assembly](moving-average.chasm) |
| [mystery js problem](http://golf.shinh.org/p.rb?mystery+js+problem) | [584 bytes](mystery-js-problem.mal) | 584 | [Assembly](mystery-js-problem.chasm) · [Submission](http://golf.shinh.org/reveal.rb?mystery+js+problem/nn-ht_1798292069&mal) (Malbolge, requested JavaScript) |
| [mystery js problem 2](http://golf.shinh.org/p.rb?mystery+js+problem+2) | [50 bytes](mystery-js-problem-2.mal) | 50 | [Assembly](mystery-js-problem-2.chasm) · [Submission](http://golf.shinh.org/reveal.rb?mystery+js+problem+2/nn-ht_1798292079&mal) (Malbolge, requested JavaScript) |
| [Not Quine](http://golf.shinh.org/p.rb?Not+Quine) | [19552 bytes](not-quine.mal) | 19552 | [Assembly](not-quine.chasm) · [Counts](not-quine.cost) · [Submission](http://golf.shinh.org/reveal.rb?Not+Quine/nn-ht_1798292461&mal) |
| [numeros 0 to krausraus](http://golf.shinh.org/p.rb?numeros+0+to+krausraus) | [19618 bytes](numeros-0-to-krausraus.mal) | 19618 | [Assembly](numeros-0-to-krausraus.chasm) · [Submission](http://golf.shinh.org/reveal.rb?numeros+0+to+krausraus/nn-ht_1798311303&mal) |
| [Numers that do not exceed themselves on their Collatz trajectory](http://golf.shinh.org/p.rb?Numers+that+do+not+exceed+themselves+on+their+Collatz+trajectory) | [1278 bytes](collatz-trajectory.mal) | 1278 | [Assembly](collatz-trajectory.chasm) |
| [Old MacDonald](http://golf.shinh.org/p.rb?Old+MacDonald) | [7203 bytes](old-macdonald.mal) | 7203 | [Assembly](old-macdonald.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Old+MacDonald/nn-ht_1798292018&mal) |
| [Old Magician](http://golf.shinh.org/p.rb?Old+Magician) | [19524 bytes](old-magician.mal) | 19524 | [Assembly](old-magician.chasm) |
| [ON bit fixed](http://golf.shinh.org/p.rb?ON+bit+fixed) | [14868 bytes](on-bit-fixed.mal) | 14868 | [Assembly](on-bit-fixed.chasm) |
| [One Point](http://golf.shinh.org/p.rb?One+Point) | [15388 bytes](one-point.mal) | 15388 | [Assembly](one-point.chasm) |
| [PATHS](http://golf.shinh.org/p.rb?PATHS) | [18114 bytes](paths.mal) | 18114 | [Assembly](paths.chasm) |
| [PerlBuzz](http://golf.shinh.org/p.rb?PerlBuzz) | [31677 bytes](perlbuzz.mal) | local only | [Assembly](perlbuzz.chasm) |
| [permission list](http://golf.shinh.org/p.rb?permission+list) | [15858 bytes](permission-list.mal) | 15858 | [Assembly](permission-list.chasm) |
| [permutation date](http://golf.shinh.org/p.rb?permutation+date) | [18490 bytes](permutation-date.mal) | 18490 | [Assembly](permutation-date.chasm) |
| [Permutations](http://golf.shinh.org/p.rb?Permutations) | [17452 bytes](permutations.mal) | 17452 | [Assembly](permutations.chasm) |
| [Pernicious Numbers Hard](http://golf.shinh.org/p.rb?Pernicious+Numbers+Hard) | [16798 bytes](pernicious-numbers-hard.mal) | 16798 | [Assembly](pernicious-numbers-hard.chasm) |
| [Plot Circle](http://golf.shinh.org/p.rb?Plot+Circle) | [16892 bytes](plot-circle.mal) | 16892 | [Assembly](plot-circle.chasm) |
| [plus equals OR](http://golf.shinh.org/p.rb?plus+equals+OR) | [14448 bytes](plus-equals-or.mal) | 14448 | [Assembly](plus-equals-or.chasm) |
| [Prime ruin](http://golf.shinh.org/p.rb?Prime+ruin) | [17644 bytes](prime-ruin.mal) | 17644 | [Assembly](prime-ruin.chasm) |
| [Prime Substrings](http://golf.shinh.org/p.rb?Prime+Substrings) | [17738 bytes](prime-substrings.mal) | 17738 | [Assembly](prime-substrings.chasm) |
| [Primey Factory](http://golf.shinh.org/p.rb?Primey+Factory) | [1194 bytes](primey-factory.mal) | 1194 | [Assembly](primey-factory.chasm) |
| [Print number list](http://golf.shinh.org/p.rb?Print+number+list) | [12850 bytes](print-number-list.mal) | 12850 | [Assembly](print-number-list.chasm) |
| [Print out a lot \_56K BEWARE\_](http://golf.shinh.org/p.rb?Print+out+a+lot+_56K+BEWARE_) | [12192 bytes](print-out-a-lot-56k-beware.mal) | 12192 | [Assembly](print-out-a-lot-56k-beware.chasm) |
| [print this triangle](http://golf.shinh.org/p.rb?print+this+triangle) | [29792 bytes](print-this-triangle.mal) | local only | [Assembly](print-this-triangle.chasm) |
| [Print your source code](http://golf.shinh.org/p.rb?Print+your+source+code) | [75 bytes](print-your-source-code.mal) | 75 | [Assembly](print-your-source-code.chasm) · [Earlier submission](http://golf.shinh.org/reveal.rb?Print+your+source+code/nn-ht_1798290540&mal) (prints the literal sample) |
| [Puyo Pop chain](http://golf.shinh.org/p.rb?Puyo+Pop+chain) | [19148 bytes](puyo-pop-chain.mal) | 19148 | [Assembly](puyo-pop-chain.chasm) |
| [Python golf](http://golf.shinh.org/p.rb?Python+golf) | [3904 bytes](python-golf.mal) | 3904 | [Assembly](python-golf.chasm) (Malbolge, requested Python) |
| [quickly submit](http://golf.shinh.org/p.rb?quickly+submit) | [5 bytes](one.mal) | 5 | [Assembly](one.chasm) · [Submission](http://golf.shinh.org/reveal.rb?quickly+submit/nn-ht_1798290552&mal) (post mortem) |
| [read the data](http://golf.shinh.org/p.rb?read+the+data) | [43964 bytes](read-the-data.mal) | local only | [Assembly](read-the-data.chasm) |
| [Real Numbers](http://golf.shinh.org/p.rb?Real+Numbers) | [4860 bytes](real-numbers.mal) | 4860 | [Assembly](real-numbers.chasm) |
| [Reapeated Printing FIXED](http://golf.shinh.org/p.rb?Reapeated+Printing+FIXED) | [18959 bytes](reapeated-printing-fixed.mal) | 18959 | [Assembly](reapeated-printing-fixed.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Reapeated+Printing+FIXED/nn-ht_1798300559&mal) |
| [Reverse Bits FIXED](http://golf.shinh.org/p.rb?Reverse+Bits+FIXED) | [18230 bytes](reverse-bits-fixed.mal) | 18230 | [Assembly](reverse-bits-fixed.chasm) |
| [reverse lines](http://golf.shinh.org/p.rb?reverse+lines) | [19738 bytes](reverse-lines.mal) | 19738 | [Assembly](reverse-lines.chasm) |
| [Roman Numbers](http://golf.shinh.org/p.rb?Roman+Numbers) | [10594 bytes](roman-numbers.mal) | 10594 | [Assembly](roman-numbers.chasm) |
| [segs](http://golf.shinh.org/p.rb?segs) | [16488 bytes](segs.mal) | 16488 | [Assembly](segs.chasm) · [Submission](http://golf.shinh.org/reveal.rb?segs/nn-ht_1798302131&mal) |
| [Shapeshifting fractal](http://golf.shinh.org/p.rb?Shapeshifting+fractal) | [13167 bytes](shapeshifting-fractal.mal) | 13167 | [Assembly](shapeshifting-fractal.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Shapeshifting+fractal/nn-ht_1798314985&mal) |
| [shell game EASY](http://golf.shinh.org/p.rb?shell+game+EASY) | [828 bytes](shell-game-easy.mal) | 828 | [Assembly](shell-game-easy.chasm) |
| [shikanoko nokonoko koshitantan](http://golf.shinh.org/p.rb?shikanoko+nokonoko+koshitantan) | [11136 bytes](shikanoko-nokonoko-koshitantan.mal) | 11136 | [Assembly](shikanoko-nokonoko-koshitantan.chasm) · [Submission](http://golf.shinh.org/reveal.rb?shikanoko+nokonoko+koshitantan/nn-ht_1798292028&mal) |
| [Sierpinski Triangle](http://golf.shinh.org/p.rb?Sierpinski+Triangle) | [17268 bytes](sierpinski-triangle.mal) | 17268 | [Assembly](sierpinski-triangle.chasm) |
| [Simple Hexagony BIG](http://golf.shinh.org/p.rb?Simple+Hexagony+BIG) | [39828 bytes](simple-hexagony-big.mal) | local only | [Assembly](simple-hexagony-big.chasm) |
| [Simple Python calculator](http://golf.shinh.org/p.rb?Simple+Python+calculator) | [270 bytes](simple-python-calculator.mal) | 270 | [Assembly](simple-python-calculator.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Simple+Python+calculator/nn-ht_1798292105&mal) (Malbolge, requested Python 2) |
| [Slash Dot Dash](http://golf.shinh.org/p.rb?Slash+Dot+Dash) | [4978 bytes](slash-dot-dash.mal) | 4978 | [Assembly](slash-dot-dash.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Slash+Dot+Dash/nn-ht_1798292039&mal) |
| [Some Pattern](http://golf.shinh.org/p.rb?Some+Pattern) | [19647 bytes](some-pattern.mal) | 19647 | [Assembly](some-pattern.chasm) |
| [Some Pattern FIXED](http://golf.shinh.org/p.rb?Some+Pattern+FIXED) | [18756 bytes](some-pattern-fixed.mal) | 18756 | [Assembly](some-pattern-fixed.chasm) |
| [Sort by Length for OCaml Golf Competition](http://golf.shinh.org/p.rb?Sort+by+Length+for+OCaml+Golf+Competition) | [19149 bytes](sort-by-length-for-ocaml-golf-competition.mal) | 19149 | [Assembly](sort-by-length-for-ocaml-golf-competition.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Sort+by+Length+for+OCaml+Golf+Competition/nn-ht_1798293451&mal) |
| [spiral](http://golf.shinh.org/p.rb?spiral) | [758 bytes](spiral.mal) | 758 | [Assembly](spiral.chasm) |
| [Stagger Encode FIXED](http://golf.shinh.org/p.rb?Stagger+Encode+FIXED) | [25760 bytes](stagger-encode-fixed.mal) | local only | [Assembly](stagger-encode-fixed.chasm) |
| [STDOUT sequence](http://golf.shinh.org/p.rb?STDOUT+sequence) | [12662 bytes](stdout-sequence.mal) | 12662 | [Assembly](stdout-sequence.chasm) |
| [STRING](http://golf.shinh.org/p.rb?STRING) | [59004 bytes](string.mal) | local only | [Assembly](string.chasm) |
| [String Assembly](http://golf.shinh.org/p.rb?String+Assembly) | [19703 bytes](string-assembly.mal) | 19703 | [Assembly](string-assembly.chasm) |
| [Subfactorials](http://golf.shinh.org/p.rb?Subfactorials) | [7210 bytes](subfactorials.mal) | 7210 | [Assembly](subfactorials.chasm) |
| [Summation](http://golf.shinh.org/p.rb?Summation) | [1243 bytes](summation.mal) | 1243 | [Assembly](summation.chasm) |
| [Switzerhegg 2012](http://golf.shinh.org/p.rb?Switzerhegg+2012) | [18302 bytes](switzerhegg-2012.mal) | 18302 | [Assembly](switzerhegg-2012.chasm) |
| [Table of divisors](http://golf.shinh.org/p.rb?Table+of+divisors) | [26762 bytes](table-of-divisors.mal) | local only | [Assembly](table-of-divisors.chasm) |
| [Tag system](http://golf.shinh.org/p.rb?Tag+system) | [15388 bytes](tag-system.mal) | 15388 | [Assembly](tag-system.chasm) |
| [Taxicab Numbers](http://golf.shinh.org/p.rb?Taxicab+Numbers) | [19148 bytes](taxicab-numbers.mal) | 19148 | [Assembly](taxicab-numbers.chasm) |
| [testing](http://golf.shinh.org/p.rb?testing) | [23 bytes](testing.mal) | 23 | [Assembly](testing.chasm) |
| [The 9801 debacle](http://golf.shinh.org/p.rb?The+9801+debacle) | [13411 bytes](the-9801-debacle.mal) | 13411 | [Assembly](the-9801-debacle.chasm) |
| [The Logfather](http://golf.shinh.org/p.rb?The+Logfather) | [17738 bytes](the-logfather.mal) | 17738 | [Assembly](the-logfather.chasm) |
| [Tile Polygons with Dominoes](http://golf.shinh.org/p.rb?Tile+Polygons+with+Dominoes) | [17644 bytes](tile-polygons-with-dominoes.mal) | 17644 | [Assembly](tile-polygons-with-dominoes.chasm) |
| [Tile Squares with Dominoes](http://golf.shinh.org/p.rb?Tile+Squares+with+Dominoes) | [15576 bytes](tile-squares-with-dominoes.mal) | 15576 | [Assembly](tile-squares-with-dominoes.chasm) |
| [tritri fixed description](http://golf.shinh.org/p.rb?tritri+fixed+description) | [12252 bytes](tritri-fixed-description.mal) | 12252 | [Assembly](tritri-fixed-description.chasm) |
| [Twos in Pascals triangle](http://golf.shinh.org/p.rb?Twos+in+Pascals+triangle) | [11530 bytes](twos-in-pascals-triangle.mal) | 11530 | [Assembly](twos-in-pascals-triangle.chasm) |
| [Verhoeff Algorithm](http://golf.shinh.org/p.rb?Verhoeff+Algorithm) | [19523 bytes](verhoeff-algorithm.mal) | 19523 | [Assembly](verhoeff-algorithm.chasm) |
| [Vowel Density](http://golf.shinh.org/p.rb?Vowel+Density) | [15106 bytes](vowel-density.mal) | 15106 | [Assembly](vowel-density.chasm) |
| [Vowel Density FIXED](http://golf.shinh.org/p.rb?Vowel+Density+FIXED) | [15200 bytes](vowel-density-fixed.mal) | 15200 | [Assembly](vowel-density-fixed.chasm) |
| [Walk the line](http://golf.shinh.org/p.rb?Walk+the+line) | [328 bytes](walk-the-line.mal) | 328 | [Assembly](walk-the-line.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Walk+the+line/nn-ht%28sample-only%29_1798290564&mal) (sample-only) |
| [Wired Hello world](http://golf.shinh.org/p.rb?Wired+Hello+world) | [17456 bytes](wired-hello-world.mal) | 17456 | [Assembly](wired-hello-world.chasm) |
| [World Map](http://golf.shinh.org/p.rb?World+Map) | [16892 bytes](world-map.mal) | 16892 | [Assembly](world-map.chasm) |
| [xyzxyz](http://golf.shinh.org/p.rb?xyzxyz) | [19242 bytes](xyzxyz.mal) | 19242 | [Assembly](xyzxyz.chasm) |
| [Yellowstone Permutation](http://golf.shinh.org/p.rb?Yellowstone+Permutation) | [18396 bytes](yellowstone-permutation.mal) | 18396 | [Assembly](yellowstone-permutation.chasm) |
| [Zodiac Signs](http://golf.shinh.org/p.rb?Zodiac+Signs) | [19242 bytes](zodiac-signs.mal) | 19242 | [Assembly](zodiac-signs.chasm) · [Submission](http://golf.shinh.org/reveal.rb?Zodiac+Signs/nn-ht_1798309590&mal) |

## Active challenges at the time of comparison

| Problem | File | Score | Source |
|---|---:|---:|---|
| [Ulam numbers](http://golf.shinh.org/p.rb?Ulam+numbers) | [10935 bytes](ulam.mal) | 10935 | [Assembly](ulam.chasm) |
| [Van Eck sequence](http://golf.shinh.org/p.rb?Van+Eck+sequence) | [5786 bytes](van-eck.mal) | 5786 | [Assembly](van-eck.chasm) |
| [Angel Numbers](http://golf.shinh.org/p.rb?Angel+Numbers) | [413 bytes](angel-numbers.mal) | 413 | [Assembly](angel-numbers.chasm) |

## Endless

| Problem | File | Score | Source |
|---|---:|---:|---|
| [06040](http://golf.shinh.org/p.rb?06040) | [3149 bytes](sequence-06040.mal) | 3149 | [Assembly](sequence-06040.chasm) |
| [12 days of christmas](http://golf.shinh.org/p.rb?12+days+of+christmas) | [12313 bytes](christmas.mal) | 12313 | [Assembly](christmas.chasm) |
| [12345](http://golf.shinh.org/p.rb?12345) | [370 bytes](12345.mal) | 370 | [Assembly](12345.chasm) |
| [7 Segment Numbers](http://golf.shinh.org/p.rb?7+Segment+Numbers) | [360 bytes](seven-segment.mal) | 360 | [Assembly](seven-segment.chasm) |
| [A Few Good Digits](http://golf.shinh.org/p.rb?A+Few+Good+Digits) | [16050 bytes](good-digits.mal) | 16050 | [Assembly](good-digits.chasm) |
| [A plus B problem](http://golf.shinh.org/p.rb?A+plus+B+problem) | [2258 bytes](a-plus-b-problem.mal) | 2258 | [Assembly](a-plus-b-problem.chasm) |
| [A014062](http://golf.shinh.org/p.rb?A014062) | [1418 bytes](a014062.mal) | 1418 | [Assembly](a014062.chasm) |
| [Accumulated value](http://golf.shinh.org/p.rb?Accumulated+value) | [2495 bytes](accumulated-value.mal) | 2495 | [Assembly](accumulated-value.chasm) |
| [add a trailing space](http://golf.shinh.org/p.rb?add+a+trailing+space) | [586 bytes](trailing-space.mal) | 586 | [Assembly](trailing-space.chasm) |
| [Adjacent bits swapped factorial 1000](http://golf.shinh.org/p.rb?Adjacent+bits+swapped+factorial+1000) | [11631 bytes](swapped-factorial.mal) | 11631 | [Assembly](swapped-factorial.chasm) |
| [All Expressions](http://golf.shinh.org/p.rb?All+Expressions) | [3461 bytes](all-expressions.mal) | 3461 | [Assembly](all-expressions.chasm) |
| [alphabet maze](http://golf.shinh.org/p.rb?alphabet+maze) | [1014 bytes](alphabet-maze.mal) | 1014 | [Assembly](alphabet-maze.chasm) |
| [alternating harmonic series](http://golf.shinh.org/p.rb?alternating+harmonic+series) | [895 bytes](alternating.mal) | 895 | [Assembly](alternating.chasm) |
| [Anarchic Antarctic Scene](http://golf.shinh.org/p.rb?Anarchic+Antarctic+Scene) | [9862 bytes](anarchic-antarctic-scene.mal) | 9862 | [Assembly](anarchic-antarctic-scene.chasm) |
| [Arecibo message](http://golf.shinh.org/p.rb?Arecibo+message) | [4278 bytes](arecibo-message.mal) | 4278 | [Assembly](arecibo-message.chasm) |
| [Arithmetic Numbers Small](http://golf.shinh.org/p.rb?Arithmetic+Numbers+Small) | [14566 bytes](arithmetic-small.mal) | 14566 | [Assembly](arithmetic-small.chasm) |
| [Ascending digit primes](http://golf.shinh.org/p.rb?Ascending+digit+primes) | [2662 bytes](primes.mal) | 2662 | [Assembly](primes.chasm) |
| [ASCII from 0x01 to 0x7f](http://golf.shinh.org/p.rb?ASCII+from+0x01+to+0x7f) | [664 bytes](ascii-1-127.mal) | 664 | [Assembly](ascii-1-127.chasm) |
| [ASCII Graphic Chars in CLC_INTERCAL Baudot Order](http://golf.shinh.org/p.rb?ASCII+Graphic+Chars+in+CLC_INTERCAL+Baudot+Order) | [490 bytes](baudot.mal) | 490 | [Assembly](baudot.chasm) |
| [Asteriks and Obeliks](http://golf.shinh.org/p.rb?Asteriks+and+Obeliks) | [473 bytes](asteriks-and-obeliks.mal) | 473 | [Assembly](asteriks-and-obeliks.chasm) |
| [Asteriks and Obeliks FIXED](http://golf.shinh.org/p.rb?Asteriks+and+Obeliks+FIXED) | [803 bytes](asteriks-and-obeliks-fixed.mal) | 803 | [Assembly](asteriks-and-obeliks-fixed.chasm) |
| [Banana](http://golf.shinh.org/p.rb?Banana) | [143 bytes](banana.mal) | 143 | [Assembly](banana.chasm) |
| [banner](http://golf.shinh.org/p.rb?banner) | [2875 bytes](banner.mal) | 2875 | [Assembly](banner.chasm) |
| [base32 decode](http://golf.shinh.org/p.rb?base32+decode) | [2353 bytes](base32-decode.mal) | 2353 | [Assembly](base32-decode.chasm) |
| [base64 decode](http://golf.shinh.org/p.rb?base64+decode) | [232 bytes](base64-decode.mal) | 232 | [Assembly](base64-decode.chasm) |
| [Be cool like JavaScript](http://golf.shinh.org/p.rb?Be+cool+like+JavaScript) | [91 bytes](object.mal) | 91 | [Assembly](object.chasm) |
| [Befunge Trace](http://golf.shinh.org/p.rb?Befunge+Trace) | [1643 bytes](befunge-trace.mal) | 1643 | [Assembly](befunge-trace.chasm) |
| [Bessel function J_0](http://golf.shinh.org/p.rb?Bessel+function+J_0) | [2568 bytes](bessel-function-j-0.mal) | 2568 | [Assembly](bessel-function-j-0.chasm) |
| [big number](http://golf.shinh.org/p.rb?big+number) | [51 bytes](big-number.mal) | 51 | [Assembly](big-number.chasm) |
| [Bit Grid](http://golf.shinh.org/p.rb?Bit+Grid) | [380 bytes](bit-grid.mal) | 380 | [Assembly](bit-grid.chasm) |
| [Bitwise Counting](http://golf.shinh.org/p.rb?Bitwise+Counting) | [8032 bytes](bitwise-counting.mal) | 8032 | [Assembly](bitwise-counting.chasm) |
| [Booklet Printing](http://golf.shinh.org/p.rb?Booklet+Printing) | [3307 bytes](booklet-printing.mal) | 3307 | [Assembly](booklet-printing.chasm) |
| [bowling scorer](http://golf.shinh.org/p.rb?bowling+scorer) | [496 bytes](bowling-scorer.mal) | 496 | [Assembly](bowling-scorer.chasm) |
| [Brainfuck Very Simple](http://golf.shinh.org/p.rb?Brainfuck+Very+Simple) | [2620 bytes](brainfuck-very-simple.mal) | 2620 | [Assembly](brainfuck-very-simple.chasm) |
| [BuzzFib](http://golf.shinh.org/p.rb?BuzzFib) | [1709 bytes](buzzfib.mal) | 1709 | [Assembly](buzzfib.chasm) |
| [CahartcreS awppnig](http://golf.shinh.org/p.rb?CahartcreS+awppnig) | [317 bytes](swapped-characters.mal) | 317 | [Assembly](swapped-characters.chasm) |
| [Card Sharp](http://golf.shinh.org/p.rb?Card+Sharp) | [10448 bytes](card-sharp.mal) | 10448 | [Assembly](card-sharp.chasm) |
| [Cat](http://golf.shinh.org/p.rb?Cat) | [6459 bytes](cat.mal) | 6459 | [Assembly](cat.chasm) |
| [Choose](http://golf.shinh.org/p.rb?Choose) | [123 bytes](choose.mal) | 123 | [Assembly](choose.chasm) |
| [Circle Art](http://golf.shinh.org/p.rb?Circle+Art) | [1082 bytes](circle-art.mal) | 1082 | [Assembly](circle-art.chasm) |
| [Circlify](http://golf.shinh.org/p.rb?Circlify) | [17064 bytes](circlify.mal) | 17064 | [Assembly](circlify.chasm) |
| [Compass](http://golf.shinh.org/p.rb?Compass) | [2453 bytes](compass.mal) | 2453 | [Assembly](compass.chasm) |
| [compute ISBN13](http://golf.shinh.org/p.rb?compute+ISBN13) | [7079 bytes](isbn13.mal) | 7079 | [Assembly](isbn13.chasm) |
| [Count Carries](http://golf.shinh.org/p.rb?Count+Carries) | [9505 bytes](carries.mal) | 9505 | [Assembly](carries.chasm) |
| [Count Nonrepetitive Numbers](http://golf.shinh.org/p.rb?Count+Nonrepetitive+Numbers) | [11329 bytes](nonrepetitive.mal) | 11329 | [Assembly](nonrepetitive.chasm) |
| [Crazy operation in Malbolge](http://golf.shinh.org/p.rb?Crazy+operation+in+Malbolge) | [4840 bytes](crazy.mal) | 4840 | [Assembly](crazy.chasm) |
| [Create a bf interpreter changed](http://golf.shinh.org/p.rb?Create+a+bf+interpreter+changed) | [163 bytes](create-a-bf-interpreter-changed.mal) | 163 | [Assembly](create-a-bf-interpreter-changed.chasm) |
| [Dancing Kids](http://golf.shinh.org/p.rb?Dancing+Kids) | [626 bytes](dancing-kids.mal) | 626 | [Assembly](dancing-kids.chasm) |
| [Deadfish constants](http://golf.shinh.org/p.rb?Deadfish+constants) | [10345 bytes](deadfish.mal) | 10345 | [Assembly](deadfish.chasm) |
| [decimal to roman](http://golf.shinh.org/p.rb?decimal+to+roman) | [8404 bytes](decimal-to-roman.mal) | 8404 | [Assembly](decimal-to-roman.chasm) |
| [Decomposition](http://golf.shinh.org/p.rb?Decomposition) | [1576 bytes](decomposition.mal) | 1576 | [Assembly](decomposition.chasm) |
| [delete blank lines](http://golf.shinh.org/p.rb?delete+blank+lines) | [4832 bytes](delete-blank-lines.mal) | 4832 | [Assembly](delete-blank-lines.chasm) |
| [delete duplicate lines](http://golf.shinh.org/p.rb?delete+duplicate+lines) | [4229 bytes](delete-duplicate-lines.mal) | 4229 | [Assembly](delete-duplicate-lines.chasm) |
| [delete last line](http://golf.shinh.org/p.rb?delete+last+line) | [415 bytes](delete-last-line.mal) | 415 | [Assembly](delete-last-line.chasm) |
| [Digit sum square](http://golf.shinh.org/p.rb?Digit+sum+square) | [810 bytes](digit-sum-square.mal) | 810 | [Assembly](digit-sum-square.chasm) |
| [Digit sum square REVISED](http://golf.shinh.org/p.rb?Digit+sum+square+REVISED) | [533 bytes](digit-sum-square-revised.mal) | 533 | [Assembly](digit-sum-square-revised.chasm) |
| [digit sum until no change](http://golf.shinh.org/p.rb?digit+sum+until+no+change) | [962 bytes](digit-sum.mal) | 962 | [Assembly](digit-sum.chasm) |
| [Digit Tally](http://golf.shinh.org/p.rb?Digit+Tally) | [5084 bytes](digit-tally.mal) | 5084 | [Assembly](digit-tally.chasm) |
| [digital clock](http://golf.shinh.org/p.rb?digital+clock) | [1151 bytes](digital-clock.mal) | 1151 | [Assembly](digital-clock.chasm) |
| [DigMul Series](http://golf.shinh.org/p.rb?DigMul+Series) | [10891 bytes](digmul-series.mal) | 10891 | [Assembly](digmul-series.chasm) |
| [DigMul Series FIXED](http://golf.shinh.org/p.rb?DigMul+Series+FIXED) | [10954 bytes](digmul-series-fixed.mal) | 10954 | [Assembly](digmul-series-fixed.chasm) |
| [double back lines](http://golf.shinh.org/p.rb?double+back+lines) | [1784 bytes](double-back-lines.mal) | 1784 | [Assembly](double-back-lines.chasm) |
| [Double Elements](http://golf.shinh.org/p.rb?Double+Elements) | [15774 bytes](double-elements.mal) | 15774 | [Assembly](double-elements.chasm) |
| [Double Square Numbers](http://golf.shinh.org/p.rb?Double+Square+Numbers) | [2756 bytes](double-square-numbers.mal) | 2756 | [Assembly](double-square-numbers.chasm) |
| [Draw Hailstones](http://golf.shinh.org/p.rb?Draw+Hailstones) | [2212 bytes](draw-hailstones.mal) | 2212 | [Assembly](draw-hailstones.chasm) |
| [e](http://golf.shinh.org/p.rb?e) | [421 bytes](e.mal) | 421 | [Assembly](e.chasm) |
| [echo](http://golf.shinh.org/p.rb?echo) | [31 bytes](echo.mal) | 31 | [Assembly](echo.chasm) · **Tie** |
| [Elementary Cellular Automaton](http://golf.shinh.org/p.rb?Elementary+Cellular+Automaton) | [4117 bytes](elementary-ca.mal) | 4117 | [Assembly](elementary-ca.chasm) |
| [Empty list](http://golf.shinh.org/p.rb?Empty+list) | [13 bytes](empty-list.mal) | 13 | [Assembly](empty-list.chasm) · **Tie** |
| [Enclose in HTML](http://golf.shinh.org/p.rb?Enclose+in+HTML) | [1292 bytes](enclose-in-html.mal) | 1292 | [Assembly](enclose-in-html.chasm) |
| [english to numbers](http://golf.shinh.org/p.rb?english+to+numbers) | [11530 bytes](english-to-numbers.mal) | 11530 | [Assembly](english-to-numbers.chasm) |
| [Enumeration of divisor](http://golf.shinh.org/p.rb?Enumeration+of+divisor) | [6762 bytes](enumeration-of-divisor.mal) | 6762 | [Assembly](enumeration-of-divisor.chasm) |
| [Erratic Countdown](http://golf.shinh.org/p.rb?Erratic+Countdown) | [2008 bytes](erratic-countdown.mal) | 2008 | [Assembly](erratic-countdown.chasm) |
| [Euclidian Norm](http://golf.shinh.org/p.rb?Euclidian+Norm) | [2176 bytes](euclidian-norm.mal) | 2176 | [Assembly](euclidian-norm.chasm) |
| [Even first](http://golf.shinh.org/p.rb?Even+first) | [3239 bytes](even-first.mal) | 3239 | [Assembly](even-first.chasm) |
| [even lines](http://golf.shinh.org/p.rb?even+lines) | [2322 bytes](even-lines.mal) | 2322 | [Assembly](even-lines.chasm) |
| [Every third line](http://golf.shinh.org/p.rb?Every+third+line) | [9355 bytes](every-third-line.mal) | 9355 | [Assembly](every-third-line.chasm) |
| [Evil Numbers](http://golf.shinh.org/p.rb?Evil+Numbers) | [7924 bytes](evil-numbers.mal) | 7924 | [Assembly](evil-numbers.chasm) |
| [example_com](http://golf.shinh.org/p.rb?example_com) | [2366 bytes](example-com.mal) | 2366 | [Assembly](example-com.chasm) |
| [exit status](http://golf.shinh.org/p.rb?exit+status) | [88 bytes](exit-status.mal) | 88 | [Assembly](exit-status.chasm) |
| [Expand Alphabet Ranges](http://golf.shinh.org/p.rb?Expand+Alphabet+Ranges) | [5884 bytes](alphabet-ranges.mal) | 5884 | [Assembly](alphabet-ranges.chasm) |
| [Expression](http://golf.shinh.org/p.rb?Expression) | [1314 bytes](expression.mal) | 1314 | [Assembly](expression.chasm) |
| [Farenheit to Celcius](http://golf.shinh.org/p.rb?Farenheit+to+Celcius) | [109 bytes](fahrenheit.mal) | 109 | [Assembly](fahrenheit.chasm) |
| [FibBuzz](http://golf.shinh.org/p.rb?FibBuzz) | [4221 bytes](fibbuzz.mal) | 4221 | [Assembly](fibbuzz.chasm) |
| [Fibonacci Number](http://golf.shinh.org/p.rb?Fibonacci+Number) | [188 bytes](fibonacci-number.mal) | 188 | [Assembly](fibonacci-number.chasm) |
| [Fibonacci Numbers](http://golf.shinh.org/p.rb?Fibonacci+Numbers) | [1262 bytes](fibonacci.mal) | 1262 | [Assembly](fibonacci.chasm) |
| [Fill](http://golf.shinh.org/p.rb?Fill) | [313 bytes](fill.mal) | 313 | [Assembly](fill.chasm) |
| [fill dots](http://golf.shinh.org/p.rb?fill+dots) | [1291 bytes](fill-dots.mal) | 1291 | [Assembly](fill-dots.chasm) |
| [Five Little Ducks](http://golf.shinh.org/p.rb?Five+Little+Ducks) | [4684 bytes](five-ducks.mal) | 4684 | [Assembly](five-ducks.chasm) |
| [Fixed Rows](http://golf.shinh.org/p.rb?Fixed+Rows) | [364 bytes](fixed-rows.mal) | 364 | [Assembly](fixed-rows.chasm) |
| [FizzBuzz](http://golf.shinh.org/p.rb?FizzBuzz) | [1700 bytes](fizzbuzz.mal) | 1700 | [Assembly](fizzbuzz.chasm) |
| [foofoo_free sequence](http://golf.shinh.org/p.rb?foofoo_free+sequence) | [1255 bytes](foofoo-free-sequence.mal) | 1255 | [Assembly](foofoo-free-sequence.chasm) |
| [for for number loop](http://golf.shinh.org/p.rb?for+for+number+loop) | [1382 bytes](number-loop.mal) | 1382 | [Assembly](number-loop.chasm) |
| [Fourteen digit number](http://golf.shinh.org/p.rb?Fourteen+digit+number) | [67 bytes](fourteen.mal) | 67 | [Assembly](fourteen.chasm) |
| [Fractal Plus](http://golf.shinh.org/p.rb?Fractal+Plus) | [10514 bytes](fractal-plus.mal) | 10514 | [Assembly](fractal-plus.chasm) |
| [from 1 to 100](http://golf.shinh.org/p.rb?from+1+to+100) | [1438 bytes](one-to-hundred.mal) | 1438 | [Assembly](one-to-hundred.chasm) |
| [Garbage Collector Golf](http://golf.shinh.org/p.rb?Garbage+Collector+Golf) | [190 bytes](garbage-collector.mal) | 190 | [Assembly](garbage-collector.chasm) |
| [Generalized FizzBuzz](http://golf.shinh.org/p.rb?Generalized+FizzBuzz) | [10004 bytes](generalized-fizzbuzz.mal) | 10004 | [Assembly](generalized-fizzbuzz.chasm) |
| [Gijswijts sequence](http://golf.shinh.org/p.rb?Gijswijts+sequence) | [10980 bytes](gijswijt.mal) | 10980 | [Assembly](gijswijt.chasm) |
| [Gijswijts Sequence FIXED](http://golf.shinh.org/p.rb?Gijswijts+Sequence+FIXED) | [10980 bytes](gijswijt.mal) | 10980 | [Assembly](gijswijt.chasm) |
| [Golden ratio](http://golf.shinh.org/p.rb?Golden+ratio) | [527 bytes](golden-ratio-100.mal) | 527 | [Assembly](golden-ratio-100.chasm) |
| [Golfy ARrays](http://golf.shinh.org/p.rb?Golfy+ARrays) | [91 bytes](golfy-arrays.mal) | 91 | [Assembly](golfy-arrays.chasm) |
| [Golfy Arrays with test cases](http://golf.shinh.org/p.rb?Golfy+Arrays+with+test+cases) | [2160 bytes](golfy-arrays-tests.mal) | 2160 | [Assembly](golfy-arrays-tests.chasm) |
| [Golomb Sequence](http://golf.shinh.org/p.rb?Golomb+Sequence) | [4194 bytes](golomb-sequence.mal) | 4194 | [Assembly](golomb-sequence.chasm) |
| [google](http://golf.shinh.org/p.rb?google) | [335 bytes](google.mal) | 335 | [Assembly](google.chasm) |
| [graphs](http://golf.shinh.org/p.rb?graphs) | [797 bytes](graphs.mal) | 797 | [Assembly](graphs.chasm) |
| [Greatest Common Divisor](http://golf.shinh.org/p.rb?Greatest+Common+Divisor) | [95 bytes](greatest-common-divisor.mal) | 95 | [Assembly](greatest-common-divisor.chasm) |
| [guess what a little harder](http://golf.shinh.org/p.rb?guess+what+a+little+harder) | [928 bytes](guess-what-a-little-harder.mal) | 928 | [Assembly](guess-what-a-little-harder.chasm) |
| [guess what simple](http://golf.shinh.org/p.rb?guess+what+simple) | [4261 bytes](guess-what-simple.mal) | 4261 | [Assembly](guess-what-simple.chasm) |
| [Hamming Numbers](http://golf.shinh.org/p.rb?Hamming+Numbers) | [2483 bytes](hamming-numbers.mal) | 2483 | [Assembly](hamming-numbers.chasm) |
| [Harshad numbers](http://golf.shinh.org/p.rb?Harshad+numbers) | [8620 bytes](harshad.mal) | 8620 | [Assembly](harshad.chasm) |
| [hello](http://golf.shinh.org/p.rb?hello) | [3258 bytes](bye.mal) | 3258 | [Assembly](bye.chasm) |
| [hello world](http://golf.shinh.org/p.rb?hello+world) | [64 bytes](greeting.mal) | 64 | [Assembly](greeting.chasm) |
| [hello World](http://golf.shinh.org/p.rb?hello+World) | [66 bytes](restricted.mal) | 66 | [Assembly](restricted.chasm) · [Weights](restricted.cost) |
| [Hello world](http://golf.shinh.org/p.rb?Hello+world) | [19150 bytes](long-hello-record.mal) | 19150 | [Assembly](long-hello.chasm) · [Schedule](long-hello-record.cost) · [66 bytes](long-hello.mal) |
| [Highly Composite Numbers](http://golf.shinh.org/p.rb?Highly+Composite+Numbers) | [3638 bytes](highly-composite.mal) | 3638 | [Assembly](highly-composite.chasm) |
| [Hole in one](http://golf.shinh.org/p.rb?Hole+in+one) | [5337 bytes](hole-in-one.mal) | 5337 | [Assembly](hole-in-one.chasm) |
| [How can you produce it](http://golf.shinh.org/p.rb?How+can+you+produce+it) | [315 bytes](produce.mal) | 315 | [Assembly](produce.chasm) |
| [How can you produce it 2](http://golf.shinh.org/p.rb?How+can+you+produce+it+2) | [5306 bytes](produce-2.mal) | 5306 | [Assembly](produce-2.chasm) |
| [How can you produce it 3](http://golf.shinh.org/p.rb?How+can+you+produce+it+3) | [613 bytes](how-can-you-produce-it-3.mal) | 613 | [Assembly](how-can-you-produce-it-3.chasm) |
| [I love you](http://golf.shinh.org/p.rb?I+love+you) | [872 bytes](i-love-you.mal) | 872 | [Assembly](i-love-you.chasm) |
| [identity matrix](http://golf.shinh.org/p.rb?identity+matrix) | [4858 bytes](identity-matrix.mal) | 4858 | [Assembly](identity-matrix.chasm) |
| [infix to postfix](http://golf.shinh.org/p.rb?infix+to+postfix) | [3742 bytes](infix-to-postfix.mal) | 3742 | [Assembly](infix-to-postfix.chasm) |
| [invert case](http://golf.shinh.org/p.rb?invert+case) | [147 bytes](invert-case.mal) | 147 | [Assembly](invert-case.chasm) |
| [Joseph and the Amazing Technicolor Balls](http://golf.shinh.org/p.rb?Joseph+and+the+Amazing+Technicolor+Balls) | [12212 bytes](technicolor-balls.mal) | 12212 | [Assembly](technicolor-balls.chasm) |
| [judge Janken](http://golf.shinh.org/p.rb?judge+Janken) | [454 bytes](judge-janken.mal) | 454 | [Assembly](judge-janken.chasm) |
| [Jump Numbers](http://golf.shinh.org/p.rb?Jump+Numbers) | [9079 bytes](jump-numbers.mal) | 9079 | [Assembly](jump-numbers.chasm) |
| [just checking](http://golf.shinh.org/p.rb?just+checking) | [114 bytes](just-checking.mal) | 114 | [Assembly](just-checking.chasm) |
| [kM4_](http://golf.shinh.org/p.rb?kM4_) | [114 bytes](km4.mal) | 114 | [Assembly](km4.chasm) |
| [Koch Snowflake](http://golf.shinh.org/p.rb?Koch+Snowflake) | [4383 bytes](koch-snowflake.mal) | 4383 | [Assembly](koch-snowflake.chasm) |
| [L system](http://golf.shinh.org/p.rb?L+system) | [813 bytes](l-system.mal) | 813 | [Assembly](l-system.chasm) |
| [Large Number](http://golf.shinh.org/p.rb?Large+Number) | [7498 bytes](large-number.mal) | 7498 | [Assembly](large-number.chasm) |
| [Large Number 3](http://golf.shinh.org/p.rb?Large+Number+3) | [747 bytes](large-number-3.mal) | 747 | [Assembly](large-number-3.chasm) |
| [Large Number 4](http://golf.shinh.org/p.rb?Large+Number+4) | [841 bytes](large-number-4.mal) | 841 | [Assembly](large-number-4.chasm) |
| [Large Number EASY](http://golf.shinh.org/p.rb?Large+Number+EASY) | [6006 bytes](large-number-easy.mal) | 6006 | [Assembly](large-number-easy.chasm) |
| [Large Number Incorrect Hint Edition](http://golf.shinh.org/p.rb?Large+Number+Incorrect+Hint+Edition) | [11566 bytes](large-number-hint.mal) | 11566 | [Assembly](large-number-hint.chasm) |
| [LCS](http://golf.shinh.org/p.rb?LCS) | [662 bytes](lcs.mal) | 662 | [Assembly](lcs.chasm) |
| [Least Common Multiple](http://golf.shinh.org/p.rb?Least+Common+Multiple) | [2592 bytes](least-common-multiple.mal) | 2592 | [Assembly](least-common-multiple.chasm) |
| [LED numbers](http://golf.shinh.org/p.rb?LED+numbers) | [6379 bytes](led-numbers.mal) | 6379 | [Assembly](led-numbers.chasm) |
| [letter frequency](http://golf.shinh.org/p.rb?letter+frequency) | [4774 bytes](letter-frequency.mal) | 4774 | [Assembly](letter-frequency.chasm) |
| [Liouville number](http://golf.shinh.org/p.rb?Liouville+number) | [1077 bytes](liouville.mal) | 1077 | [Assembly](liouville.chasm) |
| [Lisp like Evaluation](http://golf.shinh.org/p.rb?Lisp+like+Evaluation) | [356 bytes](lisp-like-evaluation.mal) | 356 | [Assembly](lisp-like-evaluation.chasm) |
| [Little Endian Calculator](http://golf.shinh.org/p.rb?Little+Endian+Calculator) | [1189 bytes](little-endian-calculator.mal) | 1189 | [Assembly](little-endian-calculator.chasm) |
| [Local Alignment](http://golf.shinh.org/p.rb?Local+Alignment+) | [1509 bytes](local-alignment.mal) | 1509 | [Assembly](local-alignment.chasm) |
| [long decimal](http://golf.shinh.org/p.rb?long+decimal) | [13514 bytes](long-decimal.mal) | 13514 | [Assembly](long-decimal.chasm) |
| [Long PI](http://golf.shinh.org/p.rb?Long+PI) | [4602 bytes](long-pi.mal) | 4602 | [Assembly](long-pi.chasm) |
| [Look and say](http://golf.shinh.org/p.rb?Look+and+say) | [1617 bytes](look-and-say.mal) | 1617 | [Assembly](look-and-say.chasm) |
| [Luhn Algorithm](http://golf.shinh.org/p.rb?Luhn+Algorithm) | [11367 bytes](luhn-algorithm.mal) | 11367 | [Assembly](luhn-algorithm.chasm) |
| [magnitude correlation](http://golf.shinh.org/p.rb?magnitude+correlation) | [1267 bytes](magnitude-correlation.mal) | 1267 | [Assembly](magnitude-correlation.chasm) |
| [Make a bf interpreter](http://golf.shinh.org/p.rb?Make+a+bf+interpreter) | [160 bytes](make-a-bf-interpreter.mal) | 160 | [Assembly](make-a-bf-interpreter.chasm) |
| [Make a Brainfuck Interpreter](http://golf.shinh.org/p.rb?Make+a+Brainfuck+Interpreter) | [167 bytes](make-a-brainfuck-interpreter.mal) | 167 | [Assembly](make-a-brainfuck-interpreter.chasm) |
| [Making Molehills out of Mountains](http://golf.shinh.org/p.rb?Making+Molehills+out+of+Mountains) | [2576 bytes](making-molehills-out-of-mountains.mal) | 2576 | [Assembly](making-molehills-out-of-mountains.chasm) |
| [maze solving](http://golf.shinh.org/p.rb?maze+solving) | [6371 bytes](maze-solving.mal) | 6371 | [Assembly](maze-solving.chasm) |
| [Mirroring Character](http://golf.shinh.org/p.rb?Mirroring+Character) | [1309 bytes](mirroring-character.mal) | 1309 | [Assembly](mirroring-character.chasm) |
| [multi_key sort](http://golf.shinh.org/p.rb?multi_key+sort) | [5006 bytes](multi-key-sort.mal) | 5006 | [Assembly](multi-key-sort.chasm) |
| [Negatenary](http://golf.shinh.org/p.rb?Negatenary) | [5724 bytes](negatenary.mal) | 5724 | [Assembly](negatenary.chasm) |
| [Negative 6](http://golf.shinh.org/p.rb?Negative+6) | [10 bytes](negative-6.mal) | 10 | [Assembly](negative-6.chasm) · **Tie** |
| [Negative Nine](http://golf.shinh.org/p.rb?Negative+Nine) | [1574 bytes](negative-nine.mal) | 1574 | [Assembly](negative-nine.chasm) |
| [Nest Tower](http://golf.shinh.org/p.rb?Nest+Tower) | [1133 bytes](nest-tower.mal) | 1133 | [Assembly](nest-tower.chasm) |
| [Next Permutation](http://golf.shinh.org/p.rb?Next+Permutation) | [1410 bytes](next-permutation.mal) | 1410 | [Assembly](next-permutation.chasm) |
| [nimi ku suli](http://golf.shinh.org/p.rb?nimi+ku+suli) | [3777 bytes](nimi-ku-suli.mal) | 3777 | [Assembly](nimi-ku-suli.chasm) |
| [Non Unique Arrays](http://golf.shinh.org/p.rb?Non+Unique+Arrays) | [1284 bytes](non-unique.mal) | 1284 | [Assembly](non-unique.chasm) |
| [NOT gate 2](http://golf.shinh.org/p.rb?NOT+gate+2) | [53 bytes](not-2.mal) | 53 | [Assembly](not-2.chasm) |
| [not PI](http://golf.shinh.org/p.rb?not+PI) | [818 bytes](not-pi.mal) | 818 | [Assembly](not-pi.chasm) |
| [Number lines](http://golf.shinh.org/p.rb?Number+lines) | [628 bytes](number-lines.mal) | 628 | [Assembly](number-lines.chasm) |
| [number lines reverse](http://golf.shinh.org/p.rb?number+lines+reverse) | [1963 bytes](number-lines-reverse.mal) | 1963 | [Assembly](number-lines-reverse.chasm) |
| [Number mountain](http://golf.shinh.org/p.rb?Number+mountain) | [1386 bytes](number-mountain.mal) | 1386 | [Assembly](number-mountain.chasm) |
| [Number Sequence II](http://golf.shinh.org/p.rb?Number+Sequence+II) | [2073 bytes](number-sequence-ii.mal) | 2073 | [Assembly](number-sequence-ii.chasm) |
| [Numeral system](http://golf.shinh.org/p.rb?Numeral+system) | [540 bytes](numeral-system.mal) | 540 | [Assembly](numeral-system.chasm) |
| [Numeric Diamonds](http://golf.shinh.org/p.rb?Numeric+Diamonds) | [2797 bytes](numeric-diamonds.mal) | 2797 | [Assembly](numeric-diamonds.chasm) |
| [One char CAT unlimited](http://golf.shinh.org/p.rb?One+char+CAT+unlimited) | [3 bytes](one-char-cat-unlimited.mal) | 3 | [Assembly](one-char-cat-unlimited.chasm) · **Tie** |
| [Output len of input](http://golf.shinh.org/p.rb?Output+len+of+input) | [109 bytes](input-length.mal) | 109 | [Assembly](input-length.chasm) |
| [Pair Spacing 1](http://golf.shinh.org/p.rb?Pair+Spacing+1) | [879 bytes](pair-spacing-1.mal) | 879 | [Assembly](pair-spacing-1.chasm) |
| [Pair Spacing 2](http://golf.shinh.org/p.rb?Pair+Spacing+2) | [1080 bytes](pair-spacing-2.mal) | 1080 | [Assembly](pair-spacing-2.chasm) |
| [Pair Spacing 3](http://golf.shinh.org/p.rb?Pair+Spacing+3) | [1231 bytes](pair-spacing-3.mal) | 1231 | [Assembly](pair-spacing-3.chasm) |
| [Palindromic formula](http://golf.shinh.org/p.rb?Palindromic+formula) | [1160 bytes](palindromic-formula.mal) | 1160 | [Assembly](palindromic-formula.chasm) |
| [palindromize](http://golf.shinh.org/p.rb?palindromize) | [6286 bytes](palindromize.mal) | 6286 | [Assembly](palindromize.chasm) |
| [parsrc DOT sh CSV parser](http://golf.shinh.org/p.rb?parsrc+DOT+sh+CSV+parser) | [2675 bytes](parsrc-dot-sh-csv-parser.mal) | 2675 | [Assembly](parsrc-dot-sh-csv-parser.chasm) |
| [pascal triangle](http://golf.shinh.org/p.rb?pascal+triangle) | [15090 bytes](pascal-triangle.mal) | 15090 | [Assembly](pascal-triangle.chasm) |
| [Paths in matrix](http://golf.shinh.org/p.rb?Paths+in+matrix) | [1161 bytes](paths-in-matrix.mal) | 1161 | [Assembly](paths-in-matrix.chasm) |
| [Paths in matrix 2](http://golf.shinh.org/p.rb?Paths+in+matrix+2) | [2894 bytes](paths-in-matrix-2.mal) | 2894 | [Assembly](paths-in-matrix-2.chasm) |
| [permutater](http://golf.shinh.org/p.rb?permutater) | [871 bytes](permutater.mal) | 871 | [Assembly](permutater.chasm) |
| [Pernicious Numbers](http://golf.shinh.org/p.rb?Pernicious+Numbers) | [10587 bytes](pernicious-numbers.mal) | 10587 | [Assembly](pernicious-numbers.chasm) |
| [Phone Key Pad](http://golf.shinh.org/p.rb?Phone+Key+Pad) | [12398 bytes](phone-key-pad.mal) | 12398 | [Assembly](phone-key-pad.chasm) |
| [pretty maze](http://golf.shinh.org/p.rb?pretty+maze) | [13420 bytes](pretty-maze.mal) | 13420 | [Assembly](pretty-maze.chasm) |
| [prime numbers](http://golf.shinh.org/p.rb?prime+numbers) | [2513 bytes](prime-numbers.mal) | 2513 | [Assembly](prime-numbers.chasm) |
| [Primes](http://golf.shinh.org/p.rb?Primes) | [357 bytes](first-25-primes.mal) | 357 | [Assembly](first-25-primes.chasm) |
| [Primey Factory EX](http://golf.shinh.org/p.rb?Primey+Factory+EX) | [863 bytes](primey-factory-ex.mal) | 863 | [Assembly](primey-factory-ex.chasm) |
| [print  somtthing](http://golf.shinh.org/p.rb?print++somtthing) | [2552 bytes](somtthing.mal) | 2552 | [Assembly](somtthing.chasm) |
| [Print a difficult string unlimited](http://golf.shinh.org/p.rb?Print+a+difficult+string+unlimited) | [50 bytes](difficult.mal) | 50 | [Assembly](difficult.chasm) |
| [Print bottle unlimited time](http://golf.shinh.org/p.rb?Print+bottle+unlimited+time) | [12681 bytes](print-bottle-unlimited-time.mal) | 12681 | [Assembly](print-bottle-unlimited-time.chasm) |
| [Print nothing](http://golf.shinh.org/p.rb?Print+nothing) | [44 bytes](word-nothing.mal) | 44 | [Assembly](word-nothing.chasm) |
| [print numbers reversed](http://golf.shinh.org/p.rb?print+numbers+reversed) | [324 bytes](numbers-reversed.mal) | 324 | [Assembly](numbers-reversed.chasm) |
| [Print The Beatnik program below](http://golf.shinh.org/p.rb?Print+The+Beatnik+program+below) | [13446 bytes](print-the-beatnik-program-below.mal) | 13446 | [Assembly](print-the-beatnik-program-below.chasm) |
| [puppy hog](http://golf.shinh.org/p.rb?puppy+hog) | [50 bytes](puppy.mal) | 50 | [Assembly](puppy.chasm) |
| [Ramping modular sum](http://golf.shinh.org/p.rb?Ramping+modular+sum) | [1184 bytes](ramping-sum.mal) | 1184 | [Assembly](ramping-sum.chasm) |
| [reciprocal](http://golf.shinh.org/p.rb?reciprocal) | [393 bytes](reciprocal.mal) | 393 | [Assembly](reciprocal.chasm) |
| [Rectangle](http://golf.shinh.org/p.rb?Rectangle) | [6693 bytes](rectangle.mal) | 6693 | [Assembly](rectangle.chasm) |
| [Red Balloon Locations](http://golf.shinh.org/p.rb?Red+Balloon+Locations) | [2190 bytes](red-balloon-locations.mal) | 2190 | [Assembly](red-balloon-locations.chasm) |
| [Revers empty list](http://golf.shinh.org/p.rb?Revers+empty+list) | [10 bytes](revers-empty-list.mal) | 10 | [Assembly](revers-empty-list.chasm) · **Tie** |
| [Reverse the input](http://golf.shinh.org/p.rb?Reverse+the+input) | [141 bytes](reverse-input.mal) | 141 | [Assembly](reverse-input.chasm) |
| [reversed squares FIXED](http://golf.shinh.org/p.rb?reversed+squares+FIXED) | [8425 bytes](reversed-squares.mal) | 8425 | [Assembly](reversed-squares.chasm) |
| [Reversing numbers](http://golf.shinh.org/p.rb?Reversing+numbers) | [123 bytes](reversing-numbers.mal) | 123 | [Assembly](reversing-numbers.chasm) |
| [Right operation](http://golf.shinh.org/p.rb?Right+operation) | [485 bytes](right-operation.mal) | 485 | [Assembly](right-operation.chasm) |
| [Rijndael_Sbox](http://golf.shinh.org/p.rb?Rijndael_Sbox) | [3883 bytes](sbox.mal) | 3883 | [Assembly](sbox.chasm) |
| [Ring world](http://golf.shinh.org/p.rb?Ring+world) | [576 bytes](ring-world.mal) | 576 | [Assembly](ring-world.chasm) |
| [rotate lines](http://golf.shinh.org/p.rb?rotate+lines) | [3293 bytes](rotate-lines.mal) | 3293 | [Assembly](rotate-lines.chasm) |
| [Rotation](http://golf.shinh.org/p.rb?Rotation) | [1280 bytes](rotation.mal) | 1280 | [Assembly](rotation.chasm) |
| [Saving Time](http://golf.shinh.org/p.rb?Saving+Time) | [928 bytes](saving-time.mal) | 928 | [Assembly](saving-time.chasm) |
| [Searching for Paul McCartney](http://golf.shinh.org/p.rb?Searching+for+Paul+McCartney) | [15106 bytes](searching-for-paul-mccartney.mal) | 15106 | [Assembly](searching-for-paul-mccartney.chasm) |
| [Short Pi](http://golf.shinh.org/p.rb?Short+Pi) | [75 bytes](short-pi.mal) | 75 | [Assembly](short-pi.chasm) |
| [show the way](http://golf.shinh.org/p.rb?show+the+way) | [714 bytes](show-the-way.mal) | 714 | [Assembly](show-the-way.chasm) |
| [Shuffle Twice](http://golf.shinh.org/p.rb?Shuffle+Twice) | [4922 bytes](shuffle-twice.mal) | 4922 | [Assembly](shuffle-twice.chasm) |
| [sin curve](http://golf.shinh.org/p.rb?sin+curve) | [963 bytes](sine.mal) | 963 | [Assembly](sine.chasm) |
| [Small Number](http://golf.shinh.org/p.rb?Small+Number) | [287 bytes](small-number.mal) | 287 | [Assembly](small-number.chasm) |
| [smile more](http://golf.shinh.org/p.rb?smile+more) | [347 bytes](smile-more.mal) | 347 | [Assembly](smile-more.chasm) |
| [Smileys Triangle](http://golf.shinh.org/p.rb?Smileys+Triangle) | [1715 bytes](smileys.mal) | 1715 | [Assembly](smileys.chasm) |
| [sort characters](http://golf.shinh.org/p.rb?sort+characters) | [489 bytes](sort-characters.mal) | 489 | [Assembly](sort-characters.chasm) |
| [Sorty by number of occurences](http://golf.shinh.org/p.rb?Sorty+by+number+of+occurences) | [540 bytes](sorty-by-number-of-occurences.mal) | 540 | [Assembly](sorty-by-number-of-occurences.chasm) |
| [Space Reversal](http://golf.shinh.org/p.rb?Space+Reversal) | [1496 bytes](space-reversal.mal) | 1496 | [Assembly](space-reversal.chasm) |
| [Spirals](http://golf.shinh.org/p.rb?Spirals) | [6918 bytes](spirals.mal) | 6918 | [Assembly](spirals.chasm) |
| [split line](http://golf.shinh.org/p.rb?split+line) | [1239 bytes](split-line.mal) | 1239 | [Assembly](split-line.chasm) |
| [SPOKEN NUMBER REVERSED](http://golf.shinh.org/p.rb?SPOKEN+NUMBER+REVERSED) | [2554 bytes](spoken-number-reversed.mal) | 2554 | [Assembly](spoken-number-reversed.chasm) |
| [Square free integer](http://golf.shinh.org/p.rb?Square+free+integer) | [5943 bytes](square-free-integer.mal) | 5943 | [Assembly](square-free-integer.chasm) |
| [Square root](http://golf.shinh.org/p.rb?Square+root) | [1287 bytes](square-root-18.mal) | 1287 | [Assembly](square-root-18.chasm) |
| [Square root of 2](http://golf.shinh.org/p.rb?Square+root+of+2) | [520 bytes](sqrt2.mal) | 520 | [Assembly](sqrt2.chasm) |
| [Submit SLOWLY](http://golf.shinh.org/p.rb?Submit+SLOWLY) | [692 bytes](slowly.mal) | 692 | [Assembly](slowly.chasm) |
| [subset sum problem](http://golf.shinh.org/p.rb?subset+sum+problem) | [17535 bytes](subset-sum-problem.mal) | 17535 | [Assembly](subset-sum-problem.chasm) |
| [Success](http://golf.shinh.org/p.rb?Success) | [28 bytes](success.mal) | 28 | [Assembly](success.chasm) |
| [Sum of all permutations](http://golf.shinh.org/p.rb?Sum+of+all+permutations) | [669 bytes](sum-of-all-permutations.mal) | 669 | [Assembly](sum-of-all-permutations.chasm) |
| [sum of all permutations no leading 0](http://golf.shinh.org/p.rb?sum+of+all+permutations+no+leading+0) | [608 bytes](sum-of-all-permutations-no-leading-0.mal) | 608 | [Assembly](sum-of-all-permutations-no-leading-0.chasm) |
| [sum of divisors of n](http://golf.shinh.org/p.rb?sum+of+divisors+of+n) | [1621 bytes](sum-of-divisors-of-n.mal) | 1621 | [Assembly](sum-of-divisors-of-n.chasm) |
| [Sum the numbers](http://golf.shinh.org/p.rb?Sum+the+numbers) | [129 bytes](sum-numbers.mal) | 129 | [Assembly](sum-numbers.chasm) |
| [Summing up Last digits](http://golf.shinh.org/p.rb?Summing+up+Last+digits) | [4349 bytes](summing-up-last-digits.mal) | 4349 | [Assembly](summing-up-last-digits.chasm) |
| [Swap case](http://golf.shinh.org/p.rb?Swap+case) | [2236 bytes](swap-case.mal) | 2236 | [Assembly](swap-case.chasm) |
| [swap lines](http://golf.shinh.org/p.rb?swap+lines) | [4638 bytes](swap-lines.mal) | 4638 | [Assembly](swap-lines.chasm) |
| [swizzle problem](http://golf.shinh.org/p.rb?swizzle+problem) | [286 bytes](swizzle-problem.mal) | 286 | [Assembly](swizzle-problem.chasm) |
| [Tak y](http://golf.shinh.org/p.rb?Tak+y) | [201 bytes](tak-y.mal) | 201 | [Assembly](tak-y.chasm) |
| [tennis](http://golf.shinh.org/p.rb?tennis) | [3509 bytes](tennis.mal) | 3509 | [Assembly](tennis.chasm) |
| [That that is is that that is not is not is that it it is](http://golf.shinh.org/p.rb?That+that+is+is+that+that+is+not+is+not+is+that+it+it+is) | [287 bytes](that.mal) | 287 | [Assembly](that.chasm) |
| [The Fool on the Hill](http://golf.shinh.org/p.rb?The+Fool+on+the+Hill) | [16704 bytes](the-fool-on-the-hill.mal) | 16704 | [Assembly](the-fool-on-the-hill.chasm) |
| [to ABACABA pattern](http://golf.shinh.org/p.rb?to+ABACABA+pattern) | [2719 bytes](abacaba.mal) | 2719 | [Assembly](abacaba.chasm) |
| [to Radixal Integer](http://golf.shinh.org/p.rb?to+Radixal+Integer) | [3399 bytes](radixal.mal) | 3399 | [Assembly](radixal.chasm) |
| [to Radixal Integer FIXED](http://golf.shinh.org/p.rb?to+Radixal+Integer+FIXED) | [3399 bytes](radixal-fixed.mal) | 3399 | [Assembly](radixal-fixed.chasm) |
| [Toeplitz Matrix](http://golf.shinh.org/p.rb?Toeplitz+Matrix) | [8254 bytes](toeplitz.mal) | 8254 | [Assembly](toeplitz.chasm) |
| [Trace characters](http://golf.shinh.org/p.rb?Trace+characters) | [1663 bytes](trace-characters.mal) | 1663 | [Assembly](trace-characters.chasm) |
| [Trace Paths](http://golf.shinh.org/p.rb?Trace+Paths) | [2534 bytes](trace-paths.mal) | 2534 | [Assembly](trace-paths.chasm) |
| [transpose lines](http://golf.shinh.org/p.rb?transpose+lines) | [2956 bytes](transpose-lines.mal) | 2956 | [Assembly](transpose-lines.chasm) |
| [Type of triangle](http://golf.shinh.org/p.rb?Type+of+triangle) | [1158 bytes](type-of-triangle.mal) | 1158 | [Assembly](type-of-triangle.chasm) |
| [Ulam spiral](http://golf.shinh.org/p.rb?Ulam+spiral) | [10915 bytes](ulam-spiral.mal) | 10915 | [Assembly](ulam-spiral.chasm) |
| [ultimate problem](http://golf.shinh.org/p.rb?ultimate+problem) | [11 bytes](ultimate-problem.mal) | 11 | [Assembly](ultimate-problem.chasm) · **Tie** |
| [unrot](http://golf.shinh.org/p.rb?unrot) | [6841 bytes](unrot.mal) | 6841 | [Assembly](unrot.chasm) |
| [utf8 to unicode](http://golf.shinh.org/p.rb?utf8+to+unicode) | [114 bytes](utf8-to-unicode.mal) | 114 | [Assembly](utf8-to-unicode.chasm) |
| [Very Easy Problem](http://golf.shinh.org/p.rb?Very+Easy+Problem) | [21 bytes](very-easy.mal) | 21 | [Assembly](very-easy.chasm) |
| [What is constant about BrainFuck Constants](http://golf.shinh.org/p.rb?What+is+constant+about+BrainFuck+Constants) | [1569 bytes](constants.mal) | 1569 | [Assembly](constants.chasm) |
| [Widen words](http://golf.shinh.org/p.rb?Widen+words) | [1381 bytes](widen-words.mal) | 1381 | [Assembly](widen-words.chasm) |
| [worst problem ever](http://golf.shinh.org/p.rb?worst+problem+ever) | [159 bytes](worst-problem.mal) | 159 | [Assembly](worst-problem.chasm) |
| [Yin Yang](http://golf.shinh.org/p.rb?Yin+Yang) | [1109 bytes](yin-yang.mal) | 1109 | [Assembly](yin-yang.chasm) |
| [Zero](http://golf.shinh.org/p.rb?Zero) | [6 bytes](zero.mal) | 6 | [Assembly](zero.chasm) · **Tie** |
| [Zigzag Sums Revised](http://golf.shinh.org/p.rb?Zigzag+Sums+Revised) | [3221 bytes](zigzag.mal) | 3221 | [Assembly](zigzag.chasm) |

**Hello world** and **Helloworld** with a capital H both ask for the longest program. The [19,150-byte entry](long-hello-record.mal) executes a delay before printing `Hello, world`. The [short version](long-hello.mal) uses the [same assembly](long-hello.chasm) with [weights](long-hello.cost) instead of the [delay schedule](long-hello-record.cost). Both avoid commas and equals signs in the source image. The lowercase **hello world** expects a final exclamation mark.

**echo** copies the first 15 bytes of the sample. The [judge](https://github.com/shinh/ags/blob/cfd7751b5afc44109c1fea4cd6728cbcd6794079/fe/fcgi/submit.rb#L222-L223) ignores the final line feed.

## Post mortem

| Problem | File | Score | Source |
|---|---:|---:|---|
| [0](http://golf.shinh.org/p.rb?0) | [6 bytes](zero.mal) | 6 | [Assembly](zero.chasm) |
| [0_5 broken keyboard](http://golf.shinh.org/p.rb?0_5+broken+keyboard) | [15 bytes](keyboard.mal) | 14.015 | [Assembly](keyboard.chasm) · [Weights](keyboard.cost) · **Minimum** |
| [1](http://golf.shinh.org/p.rb?1) | [5 bytes](one.mal) | 5 | [Assembly](one.chasm) · **Minimum** |
| [1 11 14 20](http://golf.shinh.org/p.rb?1+11+14+20) | [1078 bytes](1-11-14-20.mal) | 1078 | [Assembly](1-11-14-20.chasm) |
| [1 11 14 20 f](http://golf.shinh.org/p.rb?1+11+14+20+f) | [1162 bytes](1-11-14-20-f.mal) | 1162 | [Assembly](1-11-14-20-f.chasm) |
| [1 2 32 4 512](http://golf.shinh.org/p.rb?1+2+32+4+512) | [11233 bytes](1-2-32-4-512.mal) | 11233 | [Assembly](1-2-32-4-512.chasm) |
| [100](http://golf.shinh.org/p.rb?100) | [5537 bytes](hundred-english.mal) | 5537 | [Assembly](hundred-english.chasm) |
| [1000 digits](http://golf.shinh.org/p.rb?1000+digits) | [2908 bytes](thousand-digits.mal) | 2908 | [Assembly](thousand-digits.chasm) |
| [101 Official 2 Letter Scrabble Words](http://golf.shinh.org/p.rb?101+Official+2+Letter+Scrabble+Words) | [1579 bytes](scrabble.mal) | 1579 | [Assembly](scrabble.chasm) |
| [114514](http://golf.shinh.org/p.rb?114514) | [164 bytes](114514.mal) | 164 | [Assembly](114514.chasm) |
| [121212](http://golf.shinh.org/p.rb?121212) | [567 bytes](121212.mal) | 567 | [Assembly](121212.chasm) |
| [12121212](http://golf.shinh.org/p.rb?12121212) | [1187 bytes](12121212.mal) | 1187 | [Assembly](12121212.chasm) |
| [121321](http://golf.shinh.org/p.rb?121321) | [5419 bytes](121321.mal) | 5419 | [Assembly](121321.chasm) |
| [122333](http://golf.shinh.org/p.rb?122333) | [3102 bytes](122333.mal) | 3102 | [Assembly](122333.chasm) |
| [128 bits](http://golf.shinh.org/p.rb?128+bits) | [483 bytes](128-bits.mal) | 483 | [Assembly](128-bits.chasm) |
| [134 div 0](http://golf.shinh.org/p.rb?134+div+0) | [589 bytes](134-div-0.mal) | 589 | [Assembly](134-div-0.chasm) |
| [17](http://golf.shinh.org/p.rb?17) | [1438 bytes](17.mal) | 1438 | [Assembly](17.chasm) |
| [196 algorithm](http://golf.shinh.org/p.rb?196+algorithm) | [3702 bytes](196-algorithm.mal) | 3702 | [Assembly](196-algorithm.chasm) |
| [1eminus256](http://golf.shinh.org/p.rb?1eminus256) | [287 bytes](1eminus256.mal) | 287 | [Assembly](1eminus256.chasm) |
| [1st 2nd 3rd 4th](http://golf.shinh.org/p.rb?1st+2nd+3rd+4th) | [11347 bytes](1st-2nd-3rd-4th.mal) | 11347 | [Assembly](1st-2nd-3rd-4th.chasm) |
| [1x20](http://golf.shinh.org/p.rb?1x20) | [629 bytes](1x20.mal) | 629 | [Assembly](1x20.chasm) |
| [2 plus 2 equals 5](http://golf.shinh.org/p.rb?2+plus+2+equals+5) | [1625 bytes](2-plus-2-equals-5.mal) | 1625 | [Assembly](2-plus-2-equals-5.chasm) |
| [2 to 69](http://golf.shinh.org/p.rb?2+to+69) | [85 bytes](2-to-69.mal) | 85 | [Assembly](2-to-69.chasm) |
| [20 char wrap splitting on spaces](http://golf.shinh.org/p.rb?20+char+wrap+splitting+on+spaces) | [16364 bytes](20-char-wrap-splitting-on-spaces.mal) | 16364 | [Assembly](20-char-wrap-splitting-on-spaces.chasm) |
| [2020 calendar](http://golf.shinh.org/p.rb?2020+calendar) | [5314 bytes](2020-calendar.mal) | 5314 | [Assembly](2020-calendar.chasm) |
| [2025](http://golf.shinh.org/p.rb?2025) | [1103 bytes](2025.mal) | 1103 | [Assembly](2025.chasm) |
| [24 hour clock](http://golf.shinh.org/p.rb?24+hour+clock) | [1607 bytes](24-hour-clock.mal) | 1607 | [Assembly](24-hour-clock.chasm) |
| [257](http://golf.shinh.org/p.rb?257) | [593 bytes](bases.mal) | 593 | [Assembly](bases.chasm) |
| [27](http://golf.shinh.org/p.rb?27) | [2130 bytes](27.mal) | 2130 | [Assembly](27.chasm) |
| [27c3_Generate C](http://golf.shinh.org/p.rb?27c3_Generate+C) | [2774 bytes](27c3-generate-c.mal) | 2774 | [Assembly](27c3-generate-c.chasm) |
| [313 equals 151](http://golf.shinh.org/p.rb?313+equals+151) | [3818 bytes](313-equals-151.mal) | 3818 | [Assembly](313-equals-151.chasm) |
| [32 div 0](http://golf.shinh.org/p.rb?32+div+0) | [150 bytes](32-div-0.mal) | 150 | [Assembly](32-div-0.chasm) |
| [32bit integer](http://golf.shinh.org/p.rb?32bit+integer) | [129 bytes](32bit-integer.mal) | 129 | [Assembly](32bit-integer.chasm) |
| [35](http://golf.shinh.org/p.rb?35) | [24 bytes](35.mal) | 24 | [Assembly](35.chasm) |
| [4 9 skip numbers](http://golf.shinh.org/p.rb?4+9+skip+numbers) | [8429 bytes](4-9-skip-numbers.mal) | 8429 | [Assembly](4-9-skip-numbers.chasm) |
| [4 in 3](http://golf.shinh.org/p.rb?4+in+3) | [2951 bytes](4-in-3.mal) | 2951 | [Assembly](4-in-3.chasm) |
| [4x4 tic tac toe game count](http://golf.shinh.org/p.rb?4x4+tic+tac+toe+game+count) | [65 bytes](4x4-tic-tac-toe-game-count.mal) | 65 | [Assembly](4x4-tic-tac-toe-game-count.chasm) |
| [6N plus minus one](http://golf.shinh.org/p.rb?6N+plus+minus+one) | [7803 bytes](6n-plus-minus-one.mal) | 7803 | [Assembly](6n-plus-minus-one.chasm) |
| [73 is not a number](http://golf.shinh.org/p.rb?73+is+not+a+number) | [15388 bytes](73-is-not-a-number.mal) | 15388 | [Assembly](73-is-not-a-number.chasm) |
| [79b fizzbuzz js foofizz](http://golf.shinh.org/p.rb?79b+fizzbuzz+js+foofizz) | [1853 bytes](foofizz.mal) | 1853 | [Assembly](foofizz.chasm) |
| [81 digit number](http://golf.shinh.org/p.rb?81+digit+number) | [360 bytes](81-digit-number.mal) | 360 | [Assembly](81-digit-number.chasm) |
| [a](http://golf.shinh.org/p.rb?a) | [6459 bytes](cat.mal) | 6459 | [Assembly](cat.chasm) |
| [a 3d obliquous FIXED REALLY](http://golf.shinh.org/p.rb?a+3d+obliquous+FIXED+REALLY) | [668 bytes](a-3d-obliquous-fixed-really.mal) | 668 | [Assembly](a-3d-obliquous-fixed-really.chasm) |
| [a e s t h e t i c](http://golf.shinh.org/p.rb?a+e+s+t+h+e+t+i+c) | [150 bytes](a-e-s-t-h-e-t-i-c.mal) | 150 | [Assembly](a-e-s-t-h-e-t-i-c.chasm) |
| [A familiar face](http://golf.shinh.org/p.rb?A+familiar+face) | [489 bytes](a-familiar-face.mal) | 489 | [Assembly](a-familiar-face.chasm) |
| [A Japanese counting system](http://golf.shinh.org/p.rb?A+Japanese+counting+system) | [2749 bytes](a-japanese-counting-system.mal) | 2749 | [Assembly](a-japanese-counting-system.chasm) |
| [A plus B plus C](http://golf.shinh.org/p.rb?A+plus+B+plus+C) | [7 bytes](a-plus-b-plus-c.mal) | 7 | [Assembly](a-plus-b-plus-c.chasm) · **Minimum** |
| [a prime number](http://golf.shinh.org/p.rb?a+prime+number) | [626 bytes](a-prime-number.mal) | 626 | [Assembly](a-prime-number.chasm) |
| [a problem entirely unrelated to bananas](http://golf.shinh.org/p.rb?a+problem+entirely+unrelated+to+bananas) | [1925 bytes](a-problem-entirely-unrelated-to-bananas.mal) | 1925 | [Assembly](a-problem-entirely-unrelated-to-bananas.chasm) |
| [A000217](http://golf.shinh.org/p.rb?+A000217) | [664 bytes](a000217.mal) | 664 | [Assembly](a000217.chasm) |
| [A001037](http://golf.shinh.org/p.rb?A001037) | [349 bytes](a001037.mal) | 349 | [Assembly](a001037.chasm) |
| [A001037 long](http://golf.shinh.org/p.rb?A001037+long) | [1689 bytes](a001037-long.mal) | 1689 | [Assembly](a001037-long.chasm) |
| [A005836](http://golf.shinh.org/p.rb?A005836) | [1882 bytes](a005836.mal) | 1882 | [Assembly](a005836.chasm) |
| [A006520](http://golf.shinh.org/p.rb?A006520) | [11133 bytes](a006520.mal) | 11133 | [Assembly](a006520.chasm) |
| [A006530](http://golf.shinh.org/p.rb?A006530) | [1255 bytes](a006530.mal) | 1255 | [Assembly](a006530.chasm) |
| [A045718](http://golf.shinh.org/p.rb?A045718) | [1617 bytes](a045718.mal) | 1617 | [Assembly](a045718.chasm) |
| [A057755](http://golf.shinh.org/p.rb?A057755) | [383 bytes](a057755.mal) | 383 | [Assembly](a057755.chasm) |
| [A069800](http://golf.shinh.org/p.rb?A069800) | [1631 bytes](a069800.mal) | 1631 | [Assembly](a069800.chasm) |
| [aaa](http://golf.shinh.org/p.rb?aaa) | [14584 bytes](aaa.mal) | 14584 | [Assembly](aaa.chasm) |
| [aaaaaaaaaaaaaaaaaaaaaaaaa](http://golf.shinh.org/p.rb?aaaaaaaaaaaaaaaaaaaaaaaaa) | [18866 bytes](a-155-records.mal) | 18866 | [Assembly](a-155-records.chasm) |
| [ab abcb abccb](http://golf.shinh.org/p.rb?ab+abcb+abccb) | [134 bytes](ab-abcb-abccb.mal) | 134 | [Assembly](ab-abcb-abccb.chasm) |
| [ABBA](http://golf.shinh.org/p.rb?ABBA) | [121 bytes](abba.mal) | 121 | [Assembly](abba.chasm) |
| [ABBA2](http://golf.shinh.org/p.rb?ABBA2) | [122 bytes](abba2.mal) | 122 | [Assembly](abba2.chasm) |
| [abbccc](http://golf.shinh.org/p.rb?abbccc) | [739 bytes](abbccc.mal) | 739 | [Assembly](abbccc.chasm) |
| [abbcccdddd](http://golf.shinh.org/p.rb?abbcccdddd) | [1392 bytes](abbcccdddd.mal) | 1392 | [Assembly](abbcccdddd.chasm) |
| [ABC](http://golf.shinh.org/p.rb?ABC) | [6216 bytes](abc.mal) | 6216 | [Assembly](abc.chasm) |
| [ABC Noise](http://golf.shinh.org/p.rb?ABC+Noise) | [799 bytes](abc-noise.mal) | 799 | [Assembly](abc-noise.chasm) |
| [absolute value](http://golf.shinh.org/p.rb?absolute+value) | [1348 bytes](absolute-value.mal) | 1348 | [Assembly](absolute-value.chasm) |
| [Accumulate Value in Reverse](http://golf.shinh.org/p.rb?Accumulate+Value+in+Reverse) | [1383 bytes](accumulate-value-in-reverse.mal) | 1383 | [Assembly](accumulate-value-in-reverse.chasm) |
| [ADD](http://golf.shinh.org/p.rb?ADD) | [293 bytes](add.mal) | 293 | [Assembly](add.chasm) |
| [add 1 to numbers](http://golf.shinh.org/p.rb?add+1+to+numbers) | [6971 bytes](add-1-to-numbers.mal) | 6971 | [Assembly](add-1-to-numbers.chasm) |
| [add5](http://golf.shinh.org/p.rb?add5) | [604 bytes](add5.mal) | 604 | [Assembly](add5.chasm) |
| [add_sub_brainfuck_code](http://golf.shinh.org/p.rb?add_sub_brainfuck_code) | [897 bytes](add-sub-brainfuck-code.mal) | 897 | [Assembly](add-sub-brainfuck-code.chasm) |
| [Addition](http://golf.shinh.org/p.rb?Addition) | [1095 bytes](addition.mal) | 1095 | [Assembly](addition.chasm) |
| [Advent of Code Not Quite Lisp](http://golf.shinh.org/p.rb?Advent+of+Code+Not+Quite+Lisp) | [3791 bytes](advent-of-code-not-quite-lisp.mal) | 3791 | [Assembly](advent-of-code-not-quite-lisp.chasm) |
| [Aegilops](http://golf.shinh.org/p.rb?Aegilops) | [137 bytes](aegilops.mal) | 137 | [Assembly](aegilops.chasm) |
| [Aesthetic Text](http://golf.shinh.org/p.rb?Aesthetic+Text) | [9957 bytes](aesthetic-text.mal) | 9957 | [Assembly](aesthetic-text.chasm) |
| [align by common substring](http://golf.shinh.org/p.rb?align+by+common+substring) | [14240 bytes](align-by-common-substring.mal) | 14240 | [Assembly](align-by-common-substring.chasm) |
| [All Countries of the world](http://golf.shinh.org/p.rb?All+Countries+of+the+world) | [10322 bytes](all-countries-of-the-world.mal) | 10322 | [Assembly](all-countries-of-the-world.chasm) |
| [all first chess moves](http://golf.shinh.org/p.rb?all+first+chess+moves) | [317 bytes](first-moves.mal) | 317 | [Assembly](first-moves.chasm) |
| [Almost alphabetical](http://golf.shinh.org/p.rb?Almost+alphabetical) | [892 bytes](almost-alphabetical.mal) | 892 | [Assembly](almost-alphabetical.chasm) |
| [Almost Anagram](http://golf.shinh.org/p.rb?Almost+Anagram) | [899 bytes](almost-anagram.mal) | 899 | [Assembly](almost-anagram.chasm) |
| [Alnum challenge](http://golf.shinh.org/p.rb?Alnum+challenge) | [4762 bytes](alnum-challenge.mal) | 4762 | [Assembly](alnum-challenge.chasm) |
| [Alnum challenge 2](http://golf.shinh.org/p.rb?Alnum+challenge+2) | [78 bytes](alnum-challenge-2.mal) | 78 | [Assembly](alnum-challenge-2.chasm) |
| [ALPHA_ASCII](http://golf.shinh.org/p.rb?ALPHA_ASCII) | [6032 bytes](alpha-ascii.mal) | 6032 | [Assembly](alpha-ascii.chasm) |
| [Alphabet](http://golf.shinh.org/p.rb?Alphabet) | [143 bytes](uppercase.mal) | 143 | [Assembly](uppercase.chasm) |
| [Alphabet Checksum](http://golf.shinh.org/p.rb?Alphabet+Checksum) | [863 bytes](alphabet-checksum.mal) | 863 | [Assembly](alphabet-checksum.chasm) |
| [Alphabet Magic Eye Wall](http://golf.shinh.org/p.rb?Alphabet+Magic+Eye+Wall) | [6239 bytes](alphabet-magic-eye-wall.mal) | 6239 | [Assembly](alphabet-magic-eye-wall.chasm) |
| [alphabet ranges](http://golf.shinh.org/p.rb?alphabet+ranges) | [3738 bytes](alphabet-ranges-440.mal) | 3738 | [Assembly](alphabet-ranges-440.chasm) |
| [alphabet soup](http://golf.shinh.org/p.rb?alphabet+soup) | [6332 bytes](alphabet-soup.mal) | 6332 | [Assembly](alphabet-soup.chasm) |
| [Alphabet texture](http://golf.shinh.org/p.rb?Alphabet+texture+) | [6729 bytes](alphabet-texture.mal) | 6729 | [Assembly](alphabet-texture.chasm) |
| [alphabet then every other letter and so on](http://golf.shinh.org/p.rb?alphabet+then+every+other+letter+and+so+on) | [342 bytes](alphabet.mal) | 342 | [Assembly](alphabet.chasm) |
| [alphabetically ordered words](http://golf.shinh.org/p.rb?alphabetically+ordered+words) | [251 bytes](alphabetically-ordered-words.mal) | 251 | [Assembly](alphabetically-ordered-words.chasm) |
| [alphamirror](http://golf.shinh.org/p.rb?alphamirror) | [1003 bytes](alphamirror.mal) | 1003 | [Assembly](alphamirror.chasm) |
| [alternating case lines](http://golf.shinh.org/p.rb?alternating+case+lines) | [3366 bytes](alternating-case-lines.mal) | 3366 | [Assembly](alternating-case-lines.chasm) |
| [An afaik unnamed involution](http://golf.shinh.org/p.rb?An+afaik+unnamed+involution) | [5646 bytes](an-afaik-unnamed-involution.mal) | 5646 | [Assembly](an-afaik-unnamed-involution.chasm) |
| [An ineffective skyscraper](http://golf.shinh.org/p.rb?An+ineffective+skyscraper) | [659 bytes](an-ineffective-skyscraper.mal) | 659 | [Assembly](an-ineffective-skyscraper.chasm) |
| [Angle difference](http://golf.shinh.org/p.rb?Angle+difference) | [1835 bytes](angle-difference.mal) | 1835 | [Assembly](angle-difference.chasm) |
| [Anno Satanae](http://golf.shinh.org/p.rb?Anno+Satanae) | [715 bytes](anno-satanae.mal) | 715 | [Assembly](anno-satanae.chasm) |
| [Another square root problem](http://golf.shinh.org/p.rb?Another+square+root+problem) | [92 bytes](square-root.mal) | 92 | [Assembly](square-root.chasm) |
| [Another Table](http://golf.shinh.org/p.rb?Another+Table) | [717 bytes](another-table.mal) | 717 | [Assembly](another-table.chasm) |
| [Anti_Kolakoski](http://golf.shinh.org/p.rb?Anti_Kolakoski) | [10907 bytes](anti-kolakoski.mal) | 10907 | [Assembly](anti-kolakoski.chasm) |
| [Antimatter Dimensions](http://golf.shinh.org/p.rb?Antimatter+Dimensions) | [2096 bytes](antimatter-dimensions.mal) | 2096 | [Assembly](antimatter-dimensions.chasm) |
| [antimatter explosion](http://golf.shinh.org/p.rb?antimatter+explosion) | [2004 bytes](antimatter-explosion.mal) | 2004 | [Assembly](antimatter-explosion.chasm) |
| [apery constant](http://golf.shinh.org/p.rb?apery+constant) | [503 bytes](apery.mal) | 503 | [Assembly](apery.chasm) |
| [Append Segment Time](http://golf.shinh.org/p.rb?Append+Segment+Time) | [5557 bytes](append-segment-time.mal) | 5557 | [Assembly](append-segment-time.chasm) |
| [apple lines](http://golf.shinh.org/p.rb?apple+lines) | [6087 bytes](apple-lines.mal) | 6087 | [Assembly](apple-lines.chasm) |
| [Apple tree](http://golf.shinh.org/p.rb?Apple+tree) | [6 bytes](apple-tree.mal) | 6 | [Assembly](apple-tree.chasm) |
| [area of triangle](http://golf.shinh.org/p.rb?area+of+triangle) | [1897 bytes](area-of-triangle.mal) | 1897 | [Assembly](area-of-triangle.chasm) |
| [Arithmetic derivative](http://golf.shinh.org/p.rb?Arithmetic+derivative) | [3639 bytes](arithmetic-derivative.mal) | 3639 | [Assembly](arithmetic-derivative.chasm) |
| [Arithmetic Numbers](http://golf.shinh.org/p.rb?Arithmetic+Numbers) | [51 bytes](arithmetic-numbers.mal) | 51 | [Assembly](arithmetic-numbers.chasm) |
| [arrays start at 1](http://golf.shinh.org/p.rb?arrays+start+at+1) | [339 bytes](arrays-start-at-1.mal) | 339 | [Assembly](arrays-start-at-1.chasm) |
| [arrays start at a](http://golf.shinh.org/p.rb?arrays+start+at+a) | [455 bytes](arrays-start-at-a.mal) | 455 | [Assembly](arrays-start-at-a.chasm) |
| [Arrow Travel](http://golf.shinh.org/p.rb?Arrow+Travel) | [4843 bytes](arrow-travel.mal) | 4843 | [Assembly](arrow-travel.chasm) |
| [Art Class](http://golf.shinh.org/p.rb?Art+Class) | [2399 bytes](art-class.mal) | 2399 | [Assembly](art-class.chasm) |
| [ascending chars](http://golf.shinh.org/p.rb?ascending+chars) | [14781 bytes](ascending-chars.mal) | 14781 | [Assembly](ascending-chars.chasm) |
| [Ascii decode](http://golf.shinh.org/p.rb?Ascii+decode) | [269 bytes](ascii-decode.mal) | 269 | [Assembly](ascii-decode.chasm) |
| [ascii diagonal](http://golf.shinh.org/p.rb?ascii+diagonal) | [374 bytes](ascii-diagonal.mal) | 374 | [Assembly](ascii-diagonal.chasm) |
| [ASCII GENERATOR](http://golf.shinh.org/p.rb?ASCII+GENERATOR) | [12950 bytes](ascii-generator.mal) | 12950 | [Assembly](ascii-generator.chasm) |
| [ASCII Pylon](http://golf.shinh.org/p.rb?ASCII+Pylon) | [13362 bytes](pylon.mal) | 13362 | [Assembly](pylon.chasm) |
| [ASCII Stars](http://golf.shinh.org/p.rb?ASCII+Stars) | [791 bytes](ascii-stars.mal) | 791 | [Assembly](ascii-stars.chasm) |
| [ASCII Table](http://golf.shinh.org/p.rb?ASCII+Table) | [994 bytes](ascii-table.mal) | 994 | [Assembly](ascii-table.chasm) |
| [ASCII value even or odd](http://golf.shinh.org/p.rb?ASCII+value+even+or+odd) | [484 bytes](ascii-value-even-or-odd.mal) | 484 | [Assembly](ascii-value-even-or-odd.chasm) |
| [asunder](http://golf.shinh.org/p.rb?asunder) | [5289 bytes](asunder.mal) | 5289 | [Assembly](asunder.chasm) |
| [atomic numbers](http://golf.shinh.org/p.rb?atomic+numbers) | [4309 bytes](atomic-numbers.mal) | 4309 | [Assembly](atomic-numbers.chasm) |
| [Average Character](http://golf.shinh.org/p.rb?Average+Character) | [4940 bytes](average-character.mal) | 4940 | [Assembly](average-character.chasm) |
| [Average Height of Michael Myers Actors](http://golf.shinh.org/p.rb?Average+Height+of+Michael+Myers+Actors) | [14 bytes](average-height-of-michael-myers-actors.mal) | 14 | [Assembly](average-height-of-michael-myers-actors.chasm) |
| [Average Height Rounded Up](http://golf.shinh.org/p.rb?Average+Height+Rounded+Up) | [179 bytes](average-height-rounded-up.mal) | 179 | [Assembly](average-height-rounded-up.chasm) |
| [Avogadro](http://golf.shinh.org/p.rb?Avogadro) | [61 bytes](avogadro.mal) | 61 | [Assembly](avogadro.chasm) |
| [AWK Golf](http://golf.shinh.org/p.rb?AWK+Golf) | [263 bytes](awk-golf.mal) | 263 | [Assembly](awk-golf.chasm) |
| [b ab](http://golf.shinh.org/p.rb?b+ab) | [3106 bytes](b-ab.mal) | 3106 | [Assembly](b-ab.chasm) |
| [Back and forth](http://golf.shinh.org/p.rb?Back+and+forth) | [4717 bytes](back-and-forth.mal) | 4717 | [Assembly](back-and-forth.chasm) |
| [backpack problem](http://golf.shinh.org/p.rb?backpack+problem) | [138 bytes](backpack-problem.mal) | 138 | [Assembly](backpack-problem.chasm) |
| [baker problem](http://golf.shinh.org/p.rb?baker+problem) | [86 bytes](baker-problem.mal) | 86 | [Assembly](baker-problem.chasm) |
| [Bankers rounding](http://golf.shinh.org/p.rb?Bankers+rounding) | [1633 bytes](bankers-rounding.mal) | 1633 | [Assembly](bankers-rounding.chasm) |
| [base 2 to 36](http://golf.shinh.org/p.rb?base+2+to+36) | [3731 bytes](base-2-to-36.mal) | 3731 | [Assembly](base-2-to-36.chasm) |
| [Base 37](http://golf.shinh.org/p.rb?Base+37) | [3295 bytes](base-37.mal) | 3295 | [Assembly](base-37.chasm) |
| [base convert](http://golf.shinh.org/p.rb?base+convert) | [2742 bytes](base-convert.mal) | 2742 | [Assembly](base-convert.chasm) |
| [base one to ten](http://golf.shinh.org/p.rb?base+one+to+ten) | [2273 bytes](base-one-to-ten.mal) | 2273 | [Assembly](base-one-to-ten.chasm) |
| [base64 encode](http://golf.shinh.org/p.rb?base64+encode) | [173 bytes](base64-encode.mal) | 173 | [Assembly](base64-encode.chasm) |
| [base_previous](http://golf.shinh.org/p.rb?base_previous) | [365 bytes](base-previous.mal) | 365 | [Assembly](base-previous.chasm) |
| [Basic Brainfuck Code Optimization](http://golf.shinh.org/p.rb?Basic+Brainfuck+Code+Optimization) | [7652 bytes](basic-brainfuck-code-optimization.mal) | 7652 | [Assembly](basic-brainfuck-code-optimization.chasm) |
| [Basic Code Golf](http://golf.shinh.org/p.rb?Basic+Code+Golf) | [917 bytes](basic-code-golf.mal) | 917 | [Assembly](basic-code-golf.chasm) |
| [BB5](http://golf.shinh.org/p.rb?BB5) | [287 bytes](bb5.mal) | 287 | [Assembly](bb5.chasm) |
| [Bead Sort](http://golf.shinh.org/p.rb?Bead+Sort) | [1199 bytes](bead-sort.mal) | 1199 | [Assembly](bead-sort.chasm) |
| [beekeeping](http://golf.shinh.org/p.rb?beekeeping) | [3253 bytes](beekeeping.mal) | 3253 | [Assembly](beekeeping.chasm) |
| [Belgian Numbers](http://golf.shinh.org/p.rb?Belgian+Numbers) | [3959 bytes](belgian-numbers.mal) | 3959 | [Assembly](belgian-numbers.chasm) |
| [Bezier Curve](http://golf.shinh.org/p.rb?Bezier+Curve) | [1610 bytes](bezier-curve.mal) | 1610 | [Assembly](bezier-curve.chasm) |
| [Big Fibonacci Number](http://golf.shinh.org/p.rb?Big+Fibonacci+Number) | [1022 bytes](big-fibonacci-number.mal) | 1022 | [Assembly](big-fibonacci-number.chasm) |
| [Big Number](http://golf.shinh.org/p.rb?Big+Number) | [427 bytes](big-number-283.mal) | 427 | [Assembly](big-number-283.chasm) |
| [big number arithmetic](http://golf.shinh.org/p.rb?big+number+arithmetic) | [122 bytes](big-number-arithmetic.mal) | 122 | [Assembly](big-number-arithmetic.chasm) |
| [Big primes](http://golf.shinh.org/p.rb?Big+primes) | [5792 bytes](big-primes.mal) | 5792 | [Assembly](big-primes.chasm) |
| [Bigger Number](http://golf.shinh.org/p.rb?Bigger+Number) | [1047 bytes](bigger-number.mal) | 1047 | [Assembly](bigger-number.chasm) |
| [Bigger power of two](http://golf.shinh.org/p.rb?Bigger+power+of+two) | [2429 bytes](bigger-power-of-two.mal) | 2429 | [Assembly](bigger-power-of-two.chasm) |
| [Biggest Number](http://golf.shinh.org/p.rb?Biggest+Number) | [24 bytes](biggest-number.mal) | 24 | [Assembly](biggest-number.chasm) |
| [Bijective base 10 add](http://golf.shinh.org/p.rb?Bijective+base+10+add) | [4514 bytes](bijective-base-10-add.mal) | 4514 | [Assembly](bijective-base-10-add.chasm) |
| [binary](http://golf.shinh.org/p.rb?binary) | [138 bytes](binary.mal) | 138 | [Assembly](binary.chasm) |
| [binary alnum symbol](http://golf.shinh.org/p.rb?binary+alnum+symbol) | [507 bytes](binary-alnum-symbol.mal) | 507 | [Assembly](binary-alnum-symbol.chasm) |
| [binary increment](http://golf.shinh.org/p.rb?binary+increment) | [5939 bytes](binary-increment.mal) | 5939 | [Assembly](binary-increment.chasm) |
| [Binary Multiplication](http://golf.shinh.org/p.rb?Binary+Multiplication) | [121 bytes](binary-multiplication.mal) | 121 | [Assembly](binary-multiplication.chasm) |
| [Birthday wishes generator](http://golf.shinh.org/p.rb?Birthday+wishes+generator) | [1885 bytes](birthday-wishes-generator.mal) | 1885 | [Assembly](birthday-wishes-generator.chasm) |
| [Bisection](http://golf.shinh.org/p.rb?Bisection) | [2215 bytes](bisection.mal) | 2215 | [Assembly](bisection.chasm) |
| [Bitwise Sequence](http://golf.shinh.org/p.rb?Bitwise+Sequence) | [8016 bytes](bitwise-sequence.mal) | 8016 | [Assembly](bitwise-sequence.chasm) |
| [BizzFuzz](http://golf.shinh.org/p.rb?BizzFuzz) | [1844 bytes](bizzfuzz.mal) | 1844 | [Assembly](bizzfuzz.chasm) |
| [Blackjack](http://golf.shinh.org/p.rb?Blackjack) | [2627 bytes](blackjack.mal) | 2627 | [Assembly](blackjack.chasm) |
| [Blood Type Compatibility](http://golf.shinh.org/p.rb?Blood+Type+Compatibility) | [550 bytes](blood-type-compatibility.mal) | 550 | [Assembly](blood-type-compatibility.chasm) |
| [Bloody Mary](http://golf.shinh.org/p.rb?Bloody+Mary) | [1867 bytes](bloody-mary.mal) | 1867 | [Assembly](bloody-mary.chasm) |
| [Boolean](http://golf.shinh.org/p.rb?Boolean) | [110 bytes](boolean.mal) | 110 | [Assembly](boolean.chasm) |
| [Borderizing Texts](http://golf.shinh.org/p.rb?Borderizing+Texts) | [4057 bytes](borderizing-texts.mal) | 4057 | [Assembly](borderizing-texts.chasm) |
| [Bounce on Trampolines](http://golf.shinh.org/p.rb?Bounce+on+Trampolines) | [3954 bytes](bounce-on-trampolines.mal) | 3954 | [Assembly](bounce-on-trampolines.chasm) |
| [Bowling again](http://golf.shinh.org/p.rb?Bowling+again) | [3949 bytes](bowling-again.mal) | 3949 | [Assembly](bowling-again.chasm) |
| [box aligning language](http://golf.shinh.org/p.rb?box+aligning+language) | [7004 bytes](box-aligning-language.mal) | 7004 | [Assembly](box-aligning-language.chasm) |
| [Box Coloring](http://golf.shinh.org/p.rb?Box+Coloring) | [5482 bytes](box-coloring.mal) | 5482 | [Assembly](box-coloring.chasm) |
| [box in box](http://golf.shinh.org/p.rb?box+in+box) | [9147 bytes](box-in-box.mal) | 9147 | [Assembly](box-in-box.chasm) |
| [box paint](http://golf.shinh.org/p.rb?box+paint) | [2955 bytes](box-paint.mal) | 2955 | [Assembly](box-paint.chasm) |
| [box world](http://golf.shinh.org/p.rb?box+world) | [1916 bytes](box-world.mal) | 1916 | [Assembly](box-world.chasm) |
| [Boxception](http://golf.shinh.org/p.rb?Boxception) | [8650 bytes](boxception.mal) | 8650 | [Assembly](boxception.chasm) |
| [Brain Fuck Really fixed](http://golf.shinh.org/p.rb?Brain+Fuck+Really+fixed) | [242 bytes](brain-fuck-really-fixed.mal) | 242 | [Assembly](brain-fuck-really-fixed.chasm) |
| [Brainfuck FIXED](http://golf.shinh.org/p.rb?Brainfuck+FIXED) | [5384 bytes](brainfuck-fixed.mal) | 5384 | [Assembly](brainfuck-fixed.chasm) |
| [Brainfuck FIXED FIXED](http://golf.shinh.org/p.rb?Brainfuck+FIXED+FIXED) | [59 bytes](brainfuck-fixed-fixed.mal) | 59 | [Assembly](brainfuck-fixed-fixed.chasm) |
| [Brainfuck interpreter](http://golf.shinh.org/p.rb?Brainfuck+interpreter) | [198 bytes](brainfuck-interpreter.mal) | 198 | [Assembly](brainfuck-interpreter.chasm) |
| [Branching Computations](http://golf.shinh.org/p.rb?Branching+Computations) | [4805 bytes](branching-computations.mal) | 4805 | [Assembly](branching-computations.chasm) |
| [Branching tree](http://golf.shinh.org/p.rb?Branching+tree) | [12908 bytes](branching-tree.mal) | 12908 | [Assembly](branching-tree.chasm) |
| [Break Lorem Ipsum](http://golf.shinh.org/p.rb?Break+Lorem+Ipsum) | [4270 bytes](break-lorem-ipsum.mal) | 4270 | [Assembly](break-lorem-ipsum.chasm) |
| [Break Lorem Ipsum fixed](http://golf.shinh.org/p.rb?Break+Lorem+Ipsum+fixed) | [4270 bytes](break-lorem-ipsum-fixed.mal) | 4270 | [Assembly](break-lorem-ipsum-fixed.chasm) |
| [bridge](http://golf.shinh.org/p.rb?bridge) | [4521 bytes](bridge.mal) | 4521 | [Assembly](bridge.chasm) |
| [Broken Line](http://golf.shinh.org/p.rb?Broken+Line) | [2226 bytes](broken-line.mal) | 2226 | [Assembly](broken-line.chasm) |
| [bruh sort](http://golf.shinh.org/p.rb?bruh+sort) | [3410 bytes](bruh-sort.mal) | 3410 | [Assembly](bruh-sort.chasm) |
| [Bs problem](http://golf.shinh.org/p.rb?Bs+problem) | [6 bytes](bs-problem.mal) | 6 | [Assembly](bs-problem.chasm) |
| [BSD license determination](http://golf.shinh.org/p.rb?BSD+license+determination) | [1427 bytes](bsd-license-determination.mal) | 1427 | [Assembly](bsd-license-determination.chasm) |
| [Buffalo](http://golf.shinh.org/p.rb?Buffalo) | [310 bytes](buffalo.mal) | 310 | [Assembly](buffalo.chasm) |
| [build a Hill](http://golf.shinh.org/p.rb?build+a+Hill) | [190 bytes](build-a-hill.mal) | 190 | [Assembly](build-a-hill.chasm) |
| [BWT](http://golf.shinh.org/p.rb?BWT) | [3436 bytes](bwt.mal) | 3436 | [Assembly](bwt.chasm) |
| [bye](http://golf.shinh.org/p.rb?bye) | [1492 bytes](bye-1452.mal) | 1492 | [Assembly](bye-1452.chasm) |
| [C code errored](http://golf.shinh.org/p.rb?C+code+errored) | [313 bytes](c-code-errored.mal) | 313 | [Assembly](c-code-errored.chasm) |
| [C Quine](http://golf.shinh.org/p.rb?C+Quine) | [324 bytes](c-quine.mal) | 324 | [Assembly](c-quine.chasm) |
| [C style constants](http://golf.shinh.org/p.rb?C+style+constants) | [12876 bytes](c-style-constants.mal) | 12876 | [Assembly](c-style-constants.chasm) |
| [C to Perl converter](http://golf.shinh.org/p.rb?C+to+Perl+converter) | [1608 bytes](c-to-perl-converter.mal) | 1608 | [Assembly](c-to-perl-converter.chasm) |
| [CahartcreS awppnig with more tests](http://golf.shinh.org/p.rb?CahartcreS+awppnig+with+more+tests) | [7676 bytes](cahartcres-awppnig-with-more-tests.mal) | 7676 | [Assembly](cahartcres-awppnig-with-more-tests.chasm) |
| [Cake](http://golf.shinh.org/p.rb?Cake) | [2326 bytes](cake.mal) | 2326 | [Assembly](cake.chasm) |
| [cal](http://golf.shinh.org/p.rb?cal) | [11949 bytes](cal.mal) | 11949 | [Assembly](cal.chasm) |
| [calc equation](http://golf.shinh.org/p.rb?calc+equation) | [2323 bytes](calc-equation.mal) | 2323 | [Assembly](calc-equation.chasm) |
| [Calculate the formula](http://golf.shinh.org/p.rb?Calculate+the+formula) | [11125 bytes](calculate-the-formula.mal) | 11125 | [Assembly](calculate-the-formula.chasm) |
| [calculation of decimal](http://golf.shinh.org/p.rb?calculation+of+decimal) | [16630 bytes](calculation-of-decimal.mal) | 16630 | [Assembly](calculation-of-decimal.chasm) |
| [Calculator](http://golf.shinh.org/p.rb?Calculator) | [93 bytes](calculator.mal) | 93 | [Assembly](calculator.chasm) |
| [camelCase](http://golf.shinh.org/p.rb?camelCase) | [1617 bytes](camelcase.mal) | 1617 | [Assembly](camelcase.chasm) |
| [Can I Print Today](http://golf.shinh.org/p.rb?Can+I+Print+Today) | [6094 bytes](can-i-print-today.mal) | 6094 | [Assembly](can-i-print-today.chasm) |
| [cantor set](http://golf.shinh.org/p.rb?cantor+set) | [700 bytes](cantor-set.mal) | 700 | [Assembly](cantor-set.chasm) |
| [capital and small letters](http://golf.shinh.org/p.rb?capital+and+small+letters) | [14277 bytes](capital-and-small-letters.mal) | 14277 | [Assembly](capital-and-small-letters.chasm) |
| [Cardinal to ordinal](http://golf.shinh.org/p.rb?Cardinal+to+ordinal) | [1315 bytes](cardinal-to-ordinal.mal) | 1315 | [Assembly](cardinal-to-ordinal.chasm) |
| [Carriage no return](http://golf.shinh.org/p.rb?Carriage+no+return) | [17590 bytes](carriage-no-return.mal) | 17590 | [Assembly](carriage-no-return.chasm) |
| [Casual Quaternions](http://golf.shinh.org/p.rb?Casual+Quaternions) | [871 bytes](casual-quaternions.mal) | 871 | [Assembly](casual-quaternions.chasm) |
| [Cat program](http://golf.shinh.org/p.rb?Cat+program) | [496 bytes](cat-program.mal) | 496 | [Assembly](cat-program.chasm) |
| [CBT](http://golf.shinh.org/p.rb?CBT) | [1046 bytes](cbt.mal) | 1046 | [Assembly](cbt.chasm) |
| [Center text](http://golf.shinh.org/p.rb?Center+text) | [2882 bytes](center-text.mal) | 2882 | [Assembly](center-text.chasm) |
| [Central binomial coefficient](http://golf.shinh.org/p.rb?Central+binomial+coefficient) | [303 bytes](central-binomial-coefficient.mal) | 303 | [Assembly](central-binomial-coefficient.chasm) |
| [Central binomial coefficient 2](http://golf.shinh.org/p.rb?Central+binomial+coefficient+2) | [444 bytes](central-binomial-coefficient-2.mal) | 444 | [Assembly](central-binomial-coefficient-2.chasm) |
| [certain numbers will make you print a string of 2s](http://golf.shinh.org/p.rb?certain+numbers+will+make+you+print+a+string+of+2s) | [2026 bytes](certain-numbers-will-make-you-print-a-string-of-2s.mal) | 2026 | [Assembly](certain-numbers-will-make-you-print-a-string-of-2s.chasm) |
| [CGA Palette](http://golf.shinh.org/p.rb?CGA+Palette) | [324 bytes](cga-palette.mal) | 324 | [Assembly](cga-palette.chasm) |
| [Champernowne Verification](http://golf.shinh.org/p.rb?Champernowne+Verification) | [594 bytes](champernowne-verification.mal) | 594 | [Assembly](champernowne-verification.chasm) |
| [char pyramid](http://golf.shinh.org/p.rb?char+pyramid) | [1469 bytes](char-pyramid.mal) | 1469 | [Assembly](char-pyramid.chasm) |
| [Character distance](http://golf.shinh.org/p.rb?Character+distance) | [3329 bytes](character-distance.mal) | 3329 | [Assembly](character-distance.chasm) |
| [character subsets](http://golf.shinh.org/p.rb?character+subsets) | [2084 bytes](character-subsets.mal) | 2084 | [Assembly](character-subsets.chasm) |
| [check digit of CAS registration number](http://golf.shinh.org/p.rb?check+digit+of+CAS+registration+number) | [1277 bytes](check-digit-of-cas-registration-number.mal) | 1277 | [Assembly](check-digit-of-cas-registration-number.chasm) |
| [Check for brainwave activity](http://golf.shinh.org/p.rb?Check+for+brainwave+activity) | [229 bytes](check-for-brainwave-activity.mal) | 229 | [Assembly](check-for-brainwave-activity.chasm) |
| [checkers pattern](http://golf.shinh.org/p.rb?checkers+pattern) | [7727 bytes](checkers-pattern.mal) | 7727 | [Assembly](checkers-pattern.chasm) |
| [chemical equation](http://golf.shinh.org/p.rb?chemical+equation) | [358 bytes](chemical-equation.mal) | 358 | [Assembly](chemical-equation.chasm) |
| [Chess960](http://golf.shinh.org/p.rb?Chess960) | [6976 bytes](chess960.mal) | 6976 | [Assembly](chess960.chasm) |
| [Chicken wings prices](http://golf.shinh.org/p.rb?Chicken+wings+prices) | [3625 bytes](chicken-wings-prices.mal) | 3625 | [Assembly](chicken-wings-prices.chasm) |
| [Chinese Chess](http://golf.shinh.org/p.rb?Chinese+Chess) | [19 bytes](chinese-chess.mal) | 19 | [Assembly](chinese-chess.chasm) |
| [Chinese Chess Revised](http://golf.shinh.org/p.rb?Chinese+Chess+Revised) | [2617 bytes](chinese-chess-revised.mal) | 2617 | [Assembly](chinese-chess-revised.chasm) |
| [Chinese remainder theorem](http://golf.shinh.org/p.rb?Chinese+remainder+theorem) | [4496 bytes](chinese-remainder-theorem.mal) | 4496 | [Assembly](chinese-remainder-theorem.chasm) |
| [Christmas Tree](http://golf.shinh.org/p.rb?Christmas+Tree) | [2095 bytes](christmas-tree.mal) | 2095 | [Assembly](christmas-tree.chasm) |
| [Christmas tree](http://golf.shinh.org/p.rb?Christmas+tree) | [3805 bytes](christmas-tree-362.mal) | 3805 | [Assembly](christmas-tree-362.chasm) |
| [Christmas Tree 2](http://golf.shinh.org/p.rb?Christmas+Tree+2) | [962 bytes](christmas-tree-2.mal) | 962 | [Assembly](christmas-tree-2.chasm) |
| [Chunked Transfer Encoding](http://golf.shinh.org/p.rb?Chunked+Transfer+Encoding) | [15905 bytes](chunked-transfer-encoding.mal) | 15905 | [Assembly](chunked-transfer-encoding.chasm) |
| [Circle radius](http://golf.shinh.org/p.rb?Circle+radius) | [1838 bytes](circle-radius.mal) | 1838 | [Assembly](circle-radius.chasm) |
| [Circumference of circle](http://golf.shinh.org/p.rb?Circumference+of+circle) | [334 bytes](circumference-of-circle.mal) | 334 | [Assembly](circumference-of-circle.chasm) |
| [cksum to two digits](http://golf.shinh.org/p.rb?cksum+to+two+digits) | [508 bytes](cksum-to-two-digits.mal) | 508 | [Assembly](cksum-to-two-digits.chasm) |
| [clbuttic mistake](http://golf.shinh.org/p.rb?clbuttic+mistake) | [6985 bytes](clbuttic-mistake.mal) | 6985 | [Assembly](clbuttic-mistake.chasm) |
| [Coasters](http://golf.shinh.org/p.rb?Coasters) | [999 bytes](coasters.mal) | 999 | [Assembly](coasters.chasm) |
| [CobolTree](http://golf.shinh.org/p.rb?CobolTree) | [3836 bytes](coboltree.mal) | 3836 | [Assembly](coboltree.chasm) |
| [code dot golf sample code](http://golf.shinh.org/p.rb?code+dot+golf+sample+code) | [501 bytes](code-dot-golf-sample-code.mal) | 501 | [Assembly](code-dot-golf-sample-code.chasm) |
| [Code Festival A If you cannot solve this](http://golf.shinh.org/p.rb?Code+Festival+A+If+you+cannot+solve+this) | [5238 bytes](code-festival-a-if-you-cannot-solve-this.mal) | 5238 | [Assembly](code-festival-a-if-you-cannot-solve-this.chasm) |
| [Code Festival C Div and Add](http://golf.shinh.org/p.rb?Code+Festival+C+Div+and+Add) | [1200 bytes](code-festival-c-div-and-add.mal) | 1200 | [Assembly](code-festival-c-div-and-add.chasm) |
| [Code Festival D Compress numbers](http://golf.shinh.org/p.rb?Code+Festival+D+Compress+numbers) | [16892 bytes](compress-numbers.mal) | 16892 | [Assembly](compress-numbers.chasm) |
| [code golf meetup](http://golf.shinh.org/p.rb?code+golf+meetup) | [205 bytes](code-golf-meetup.mal) | 205 | [Assembly](code-golf-meetup.chasm) |
| [code golf meetup 2025](http://golf.shinh.org/p.rb?code+golf+meetup+2025) | [233 bytes](code-golf-meetup-2025.mal) | 233 | [Assembly](code-golf-meetup-2025.chasm) |
| [Code Golfers](http://golf.shinh.org/p.rb?Code+Golfers) | [3678 bytes](code-golfers.mal) | 3678 | [Assembly](code-golfers.chasm) |
| [code make pee pee](http://golf.shinh.org/p.rb?code+make+pee+pee) | [2254 bytes](code-make-pee-pee.mal) | 2254 | [Assembly](code-make-pee-pee.chasm) |
| [Code Statistics](http://golf.shinh.org/p.rb?Code+Statistics) | [4743 bytes](code-statistics.mal) | 4743 | [Assembly](code-statistics.chasm) |
| [Collatz Problem](http://golf.shinh.org/p.rb?Collatz+Problem) | [2800 bytes](collatz-problem.mal) | 2800 | [Assembly](collatz-problem.chasm) |
| [Color Inversion](http://golf.shinh.org/p.rb?Color+Inversion) | [472 bytes](color-inversion.mal) | 472 | [Assembly](color-inversion.chasm) |
| [Colosseum Sequence](http://golf.shinh.org/p.rb?Colosseum+Sequence) | [931 bytes](colosseum-sequence.mal) | 931 | [Assembly](colosseum-sequence.chasm) |
| [combination](http://golf.shinh.org/p.rb?combination) | [2696 bytes](combination.mal) | 2696 | [Assembly](combination.chasm) |
| [Combination Lock](http://golf.shinh.org/p.rb?Combination+Lock) | [1755 bytes](combination-lock.mal) | 1755 | [Assembly](combination-lock.chasm) |
| [Combine](http://golf.shinh.org/p.rb?Combine) | [1397 bytes](combine.mal) | 1397 | [Assembly](combine.chasm) |
| [comma format](http://golf.shinh.org/p.rb?comma+format) | [2074 bytes](comma-format.mal) | 2074 | [Assembly](comma-format.chasm) |
| [comparing numbers](http://golf.shinh.org/p.rb?comparing+numbers) | [685 bytes](comparing-numbers.mal) | 685 | [Assembly](comparing-numbers.chasm) |
| [Comparing two numbers](http://golf.shinh.org/p.rb?Comparing+two+numbers) | [3017 bytes](comparing-two-numbers.mal) | 3017 | [Assembly](comparing-two-numbers.chasm) |
| [Compose Functions](http://golf.shinh.org/p.rb?Compose+Functions) | [668 bytes](compose-functions.mal) | 668 | [Assembly](compose-functions.chasm) |
| [Composition Calculus](http://golf.shinh.org/p.rb?Composition+Calculus) | [3726 bytes](composition-calculus.mal) | 3726 | [Assembly](composition-calculus.chasm) |
| [Compound interest](http://golf.shinh.org/p.rb?Compound+interest) | [5494 bytes](compound-interest.mal) | 5494 | [Assembly](compound-interest.chasm) |
| [compress letter rectangles](http://golf.shinh.org/p.rb?compress+letter+rectangles) | [1437 bytes](compress-letter-rectangles.mal) | 1437 | [Assembly](compress-letter-rectangles.chasm) |
| [compression challenge but not in the way you think](http://golf.shinh.org/p.rb?compression+challenge+but+not+in+the+way+you+think) | [4303 bytes](compression-challenge-but-not-in-the-way-you-think.mal) | 4303 | [Assembly](compression-challenge-but-not-in-the-way-you-think.chasm) |
| [concat all signed bytes](http://golf.shinh.org/p.rb?concat+all+signed+bytes) | [2825 bytes](concat-all-signed-bytes.mal) | 2825 | [Assembly](concat-all-signed-bytes.chasm) |
| [Concentric Circles](http://golf.shinh.org/p.rb?Concentric+Circles) | [13716 bytes](concentric-circles.mal) | 13716 | [Assembly](concentric-circles.chasm) |
| [Connect Digits](http://golf.shinh.org/p.rb?Connect+Digits) | [3193 bytes](connect-digits.mal) | 3193 | [Assembly](connect-digits.chasm) |
| [Connected](http://golf.shinh.org/p.rb?Connected) | [1300 bytes](connected.mal) | 1300 | [Assembly](connected.chasm) |
| [Control the con con editor](http://golf.shinh.org/p.rb?Control+the+con+con+editor) | [1543 bytes](control-the-con-con-editor.mal) | 1543 | [Assembly](control-the-con-con-editor.chasm) |
| [Convert hex to decimal](http://golf.shinh.org/p.rb?Convert+hex+to+decimal) | [1210 bytes](convert-hex-to-decimal.mal) | 1210 | [Assembly](convert-hex-to-decimal.chasm) |
| [Convert Radians to Degrees](http://golf.shinh.org/p.rb?Convert+Radians+to+Degrees) | [6394 bytes](convert-radians-to-degrees.mal) | 6394 | [Assembly](convert-radians-to-degrees.chasm) |
| [Convert to hex](http://golf.shinh.org/p.rb?Convert+to+hex) | [3877 bytes](convert-to-hex.mal) | 3877 | [Assembly](convert-to-hex.chasm) |
| [Convert to roman](http://golf.shinh.org/p.rb?Convert+to+roman) | [14866 bytes](convert-to-roman.mal) | 14866 | [Assembly](convert-to-roman.chasm) |
| [Cool S](http://golf.shinh.org/p.rb?Cool+S) | [8006 bytes](cool-s.mal) | 8006 | [Assembly](cool-s.chasm) |
| [Count asterisks](http://golf.shinh.org/p.rb?Count+asterisks+) | [86 bytes](count-asterisks.mal) | 86 | [Assembly](count-asterisks.chasm) |
| [Count diamonds level 1](http://golf.shinh.org/p.rb?Count+diamonds+level+1) | [1296 bytes](count-diamonds-level-1.mal) | 1296 | [Assembly](count-diamonds-level-1.chasm) |
| [Count diamonds level 2](http://golf.shinh.org/p.rb?Count+diamonds+level+2) | [1321 bytes](count-diamonds-level-2.mal) | 1321 | [Assembly](count-diamonds-level-2.chasm) |
| [Count diamonds level 3](http://golf.shinh.org/p.rb?Count+diamonds+level+3) | [1295 bytes](count-diamonds-level-3.mal) | 1295 | [Assembly](count-diamonds-level-3.chasm) |
| [count down](http://golf.shinh.org/p.rb?count+down) | [1957 bytes](count-down.mal) | 1957 | [Assembly](count-down.chasm) |
| [Count in Base 10](http://golf.shinh.org/p.rb?Count+in+Base+10) | [2381 bytes](count-in-base-10.mal) | 2381 | [Assembly](count-in-base-10.chasm) |
| [Count in Base 2](http://golf.shinh.org/p.rb?Count+in+Base+2) | [1950 bytes](count-in-base-2.mal) | 1950 | [Assembly](count-in-base-2.chasm) |
| [Count in French](http://golf.shinh.org/p.rb?Count+in+French) | [2494 bytes](count-in-french.mal) | 2494 | [Assembly](count-in-french.chasm) |
| [count lattice](http://golf.shinh.org/p.rb?count+lattice) | [1998 bytes](count-lattice.mal) | 1998 | [Assembly](count-lattice.chasm) |
| [count lattice2](http://golf.shinh.org/p.rb?count+lattice2) | [1370 bytes](count-lattice2.mal) | 1370 | [Assembly](count-lattice2.chasm) |
| [Count of circles in a number aka 2581](http://golf.shinh.org/p.rb?Count+of+circles+in+a+number+aka+2581) | [438 bytes](count-of-circles-in-a-number-aka-2581.mal) | 438 | [Assembly](count-of-circles-in-a-number-aka-2581.chasm) |
| [Count the Overlap](http://golf.shinh.org/p.rb?Count+the+Overlap) | [3149 bytes](count-the-overlap.mal) | 3149 | [Assembly](count-the-overlap.chasm) |
| [count to 12](http://golf.shinh.org/p.rb?count+to+12) | [756 bytes](count-to-12.mal) | 756 | [Assembly](count-to-12.chasm) |
| [count trailing LFs](http://golf.shinh.org/p.rb?count+trailing+LFs) | [270 bytes](count-trailing-lfs.mal) | 270 | [Assembly](count-trailing-lfs.chasm) |
| [count up digits](http://golf.shinh.org/p.rb?count+up+digits) | [6727 bytes](count-up-digits.mal) | 6727 | [Assembly](count-up-digits.chasm) |
| [Counting Adventure 10](http://golf.shinh.org/p.rb?Counting+Adventure+10) | [672 bytes](counting-adventure-10.mal) | 672 | [Assembly](counting-adventure-10.chasm) |
| [Cover Array With Restricted Operations](http://golf.shinh.org/p.rb?Cover+Array+With+Restricted+Operations) | [6507 bytes](cover-array-with-restricted-operations.mal) | 6507 | [Assembly](cover-array-with-restricted-operations.chasm) |
| [Crazy operation in Malbolge EASY](http://golf.shinh.org/p.rb?Crazy+operation+in+Malbolge+EASY) | [13617 bytes](crazy-operation-in-malbolge-easy.mal) | 13617 | [Assembly](crazy-operation-in-malbolge-easy.chasm) |
| [create table](http://golf.shinh.org/p.rb?create+table) | [12040 bytes](create-table.mal) | 12040 | [Assembly](create-table.chasm) |
| [css](http://golf.shinh.org/p.rb?css) | [8111 bytes](css.mal) | 8111 | [Assembly](css.chasm) |
| [Cube Nets](http://golf.shinh.org/p.rb?Cube+Nets) | [815 bytes](cube-nets.mal) | 815 | [Assembly](cube-nets.chasm) |
| [cube root](http://golf.shinh.org/p.rb?cube+root) | [95 bytes](cube-root.mal) | 95 | [Assembly](cube-root.chasm) |
| [cumulative max folding](http://golf.shinh.org/p.rb?cumulative+max+folding) | [2714 bytes](cumulative-max-folding.mal) | 2714 | [Assembly](cumulative-max-folding.chasm) |
| [Cup size magic](http://golf.shinh.org/p.rb?Cup+size+magic) | [1684 bytes](cup-size-magic.mal) | 1684 | [Assembly](cup-size-magic.chasm) |
| [Cut Down](http://golf.shinh.org/p.rb?Cut+Down) | [1510 bytes](cut-down.mal) | 1510 | [Assembly](cut-down.chasm) |
| [Cut Down FIXED](http://golf.shinh.org/p.rb?Cut+Down+FIXED) | [1519 bytes](cut-down-fixed.mal) | 1519 | [Assembly](cut-down-fixed.chasm) |
| [cut string](http://golf.shinh.org/p.rb?cut+string) | [297 bytes](cut-string.mal) | 297 | [Assembly](cut-string.chasm) |
| [data order](http://golf.shinh.org/p.rb?data+order) | [4929 bytes](data-order.mal) | 4929 | [Assembly](data-order.chasm) |
| [Day of the Week](http://golf.shinh.org/p.rb?Day+of+the+Week) | [2035 bytes](day-of-the-week.mal) | 2035 | [Assembly](day-of-the-week.chasm) |
| [day of the week of 2018](http://golf.shinh.org/p.rb?day+of+the+week+of+2018) | [3489 bytes](day-of-the-week-of-2018.mal) | 3489 | [Assembly](day-of-the-week-of-2018.chasm) |
| [Deadfish](http://golf.shinh.org/p.rb?Deadfish) | [863 bytes](deadfish-452.mal) | 863 | [Assembly](deadfish-452.chasm) |
| [DECimal number to BINary](http://golf.shinh.org/p.rb?DECimal+number+to+BINary) | [244 bytes](decimal-number-to-binary.mal) | 244 | [Assembly](decimal-number-to-binary.chasm) |
| [Decimal Point](http://golf.shinh.org/p.rb?Decimal+Point) | [6107 bytes](decimal-point.mal) | 6107 | [Assembly](decimal-point.chasm) |
| [Decimal Point Fixed](http://golf.shinh.org/p.rb?Decimal+Point+Fixed) | [6106 bytes](decimal-point-fixed.mal) | 6106 | [Assembly](decimal-point-fixed.chasm) |
| [Decimation](http://golf.shinh.org/p.rb?Decimation) | [5931 bytes](decimation.mal) | 5931 | [Assembly](decimation.chasm) |
| [Decompose integer into sum of squares](http://golf.shinh.org/p.rb?Decompose+integer+into+sum+of+squares) | [15848 bytes](decompose-integer-into-sum-of-squares.mal) | 15848 | [Assembly](decompose-integer-into-sum-of-squares.chasm) |
| [decorate the tree](http://golf.shinh.org/p.rb?decorate+the+tree) | [2924 bytes](decorate-the-tree.mal) | 2924 | [Assembly](decorate-the-tree.chasm) |
| [Definitely not Pascal Triangle](http://golf.shinh.org/p.rb?Definitely+not+Pascal+Triangle) | [1590 bytes](definitely-not-pascal-triangle.mal) | 1590 | [Assembly](definitely-not-pascal-triangle.chasm) |
| [Degree of Booleans](http://golf.shinh.org/p.rb?Degree+of+Booleans) | [4186 bytes](degree-of-booleans.mal) | 4186 | [Assembly](degree-of-booleans.chasm) |
| [delayed echo](http://golf.shinh.org/p.rb?delayed+echo) | [2725 bytes](delayed-echo.mal) | 2725 | [Assembly](delayed-echo.chasm) |
| [delete words](http://golf.shinh.org/p.rb?delete+words) | [1326 bytes](delete-words.mal) | 1326 | [Assembly](delete-words.chasm) |
| [Derangements](http://golf.shinh.org/p.rb?Derangements) | [9432 bytes](derangements.mal) | 9432 | [Assembly](derangements.chasm) |
| [Derivative](http://golf.shinh.org/p.rb?Derivative) | [1771 bytes](derivative.mal) | 1771 | [Assembly](derivative.chasm) |
| [Diamond cards](http://golf.shinh.org/p.rb?Diamond+cards) | [16986 bytes](diamond-cards.mal) | 16986 | [Assembly](diamond-cards.chasm) |
| [Diamond Knockout](http://golf.shinh.org/p.rb?Diamond+Knockout) | [3261 bytes](diamond-knockout.mal) | 3261 | [Assembly](diamond-knockout.chasm) |
| [Diamond Matrix](http://golf.shinh.org/p.rb?Diamond+Matrix) | [1913 bytes](diamond-matrix.mal) | 1913 | [Assembly](diamond-matrix.chasm) |
| [DiCaprio Sequence](http://golf.shinh.org/p.rb?DiCaprio+Sequence) | [366 bytes](dicaprio-sequence.mal) | 366 | [Assembly](dicaprio-sequence.chasm) |
| [Dice Antipodes](http://golf.shinh.org/p.rb?Dice+Antipodes) | [2976 bytes](dice-antipodes.mal) | 2976 | [Assembly](dice-antipodes.chasm) |
| [Difference of](http://golf.shinh.org/p.rb?Difference+of) | [962 bytes](difference-of.mal) | 962 | [Assembly](difference-of.chasm) |
| [different letters parity](http://golf.shinh.org/p.rb?different+letters+parity) | [286 bytes](different-letters-parity.mal) | 286 | [Assembly](different-letters-parity.chasm) |
| [differentiation](http://golf.shinh.org/p.rb?differentiation) | [16734 bytes](differentiation.mal) | 16734 | [Assembly](differentiation.chasm) |
| [Digit depth](http://golf.shinh.org/p.rb?Digit+depth) | [852 bytes](digit-depth.mal) | 852 | [Assembly](digit-depth.chasm) |
| [Digit disjoint Numbers](http://golf.shinh.org/p.rb?Digit+disjoint+Numbers) | [1448 bytes](digit-disjoint-numbers.mal) | 1448 | [Assembly](digit-disjoint-numbers.chasm) |
| [Digit Octagon](http://golf.shinh.org/p.rb?Digit+Octagon) | [1450 bytes](digit-octagon.mal) | 1450 | [Assembly](digit-octagon.chasm) |
| [Digit Pyramid](http://golf.shinh.org/p.rb?Digit+Pyramid) | [1193 bytes](digit-pyramid.mal) | 1193 | [Assembly](digit-pyramid.chasm) |
| [digit square](http://golf.shinh.org/p.rb?digit+square) | [685 bytes](digit-square.mal) | 685 | [Assembly](digit-square.chasm) |
| [Digital root 2](http://golf.shinh.org/p.rb?Digital+root+2) | [3771 bytes](digital-root-2.mal) | 3771 | [Assembly](digital-root-2.chasm) |
| [Directions of the star road](http://golf.shinh.org/p.rb?Directions+of+the+star+road) | [614 bytes](directions-of-the-star-road.mal) | 614 | [Assembly](directions-of-the-star-road.chasm) |
| [Disagree](http://golf.shinh.org/p.rb?Disagree) | [86 bytes](disagree.mal) | 86 | [Assembly](disagree.chasm) |
| [Distance from x](http://golf.shinh.org/p.rb?Distance+from+x) | [2383 bytes](distance-from-x.mal) | 2383 | [Assembly](distance-from-x.chasm) |
| [Distance from x 2](http://golf.shinh.org/p.rb?Distance+from+x+2) | [2097 bytes](distance-from-x-2.mal) | 2097 | [Assembly](distance-from-x-2.chasm) |
| [Distribute](http://golf.shinh.org/p.rb?Distribute) | [13025 bytes](distribute.mal) | 13025 | [Assembly](distribute.chasm) |
| [Distributing the balls](http://golf.shinh.org/p.rb?Distributing+the+balls) | [3055 bytes](distributing-the-balls.mal) | 3055 | [Assembly](distributing-the-balls.chasm) |
| [divide rectangles](http://golf.shinh.org/p.rb?divide+rectangles) | [10853 bytes](divide-rectangles.mal) | 10853 | [Assembly](divide-rectangles.chasm) |
| [Divide section](http://golf.shinh.org/p.rb?Divide+section) | [2471 bytes](divide-section.mal) | 2471 | [Assembly](divide-section.chasm) |
| [Divide the rectangle](http://golf.shinh.org/p.rb?Divide+the+rectangle) | [11475 bytes](divide-the-rectangle.mal) | 11475 | [Assembly](divide-the-rectangle.chasm) |
| [DNA](http://golf.shinh.org/p.rb?DNA) | [457 bytes](dna.mal) | 457 | [Assembly](dna.chasm) |
| [do a bunch of stuff to a number](http://golf.shinh.org/p.rb?do+a+bunch+of+stuff+to+a+number) | [438 bytes](do-a-bunch-of-stuff-to-a-number.mal) | 438 | [Assembly](do-a-bunch-of-stuff-to-a-number.chasm) |
| [Do it](http://golf.shinh.org/p.rb?Do+it) | [776 bytes](do-it.mal) | 776 | [Assembly](do-it.chasm) |
| [Do it ANOTHER](http://golf.shinh.org/p.rb?Do+it+ANOTHER) | [809 bytes](do-it-another.mal) | 809 | [Assembly](do-it-another.chasm) |
| [Do it BLACK ANOTHER](http://golf.shinh.org/p.rb?Do+it+BLACK+ANOTHER) | [1027 bytes](do-it-black-another.mal) | 1027 | [Assembly](do-it-black-another.chasm) |
| [Do it HYPER](http://golf.shinh.org/p.rb?Do+it+HYPER) | [1560 bytes](do-it-hyper.mal) | 1560 | [Assembly](do-it-hyper.chasm) |
| [Do you like waffles](http://golf.shinh.org/p.rb?Do+you+like+waffles) | [839 bytes](do-you-like-waffles.mal) | 839 | [Assembly](do-you-like-waffles.chasm) |
| [dominoes](http://golf.shinh.org/p.rb?dominoes) | [742 bytes](dominoes.mal) | 742 | [Assembly](dominoes.chasm) |
| [Dominosa Small](http://golf.shinh.org/p.rb?Dominosa+Small) | [1320 bytes](dominosa-small.mal) | 1320 | [Assembly](dominosa-small.chasm) |
| [dot arithmetic](http://golf.shinh.org/p.rb?dot+arithmetic) | [4795 bytes](dot-arithmetic.mal) | 4795 | [Assembly](dot-arithmetic.chasm) |
| [Double even indexed characters](http://golf.shinh.org/p.rb?Double+even+indexed+characters) | [140 bytes](double-even-indexed-characters.mal) | 140 | [Assembly](double-even-indexed-characters.chasm) |
| [Double Parity Vertical Redundancy Check](http://golf.shinh.org/p.rb?Double+Parity+Vertical+Redundancy+Check) | [1570 bytes](double-parity-vertical-redundancy-check.mal) | 1570 | [Assembly](double-parity-vertical-redundancy-check.chasm) |
| [Double Period](http://golf.shinh.org/p.rb?Double+Period) | [6483 bytes](double-period.mal) | 6483 | [Assembly](double-period.chasm) |
| [Double quote](http://golf.shinh.org/p.rb?Double+quote) | [342 bytes](double-quote.mal) | 342 | [Assembly](double-quote.chasm) |
| [double quotes](http://golf.shinh.org/p.rb?double+quotes) | [707 bytes](double-quotes.mal) | 707 | [Assembly](double-quotes.chasm) |
| [Doubly Triangular Numbers](http://golf.shinh.org/p.rb?Doubly+Triangular+Numbers) | [1328 bytes](doubly-triangular-numbers.mal) | 1328 | [Assembly](doubly-triangular-numbers.chasm) |
| [DozzFizzBuzz](http://golf.shinh.org/p.rb?DozzFizzBuzz) | [3321 bytes](dozzfizzbuzz.mal) | 3321 | [Assembly](dozzfizzbuzz.chasm) |
| [Dragon curve](http://golf.shinh.org/p.rb?Dragon+curve) | [10488 bytes](dragon-curve.mal) | 10488 | [Assembly](dragon-curve.chasm) |
| [Draw fences](http://golf.shinh.org/p.rb?Draw+fences) | [5512 bytes](draw-fences.mal) | 5512 | [Assembly](draw-fences.chasm) |
| [Driveways](http://golf.shinh.org/p.rb?Driveways) | [1634 bytes](driveways.mal) | 1634 | [Assembly](driveways.chasm) |
| [Drop first line](http://golf.shinh.org/p.rb?Drop+first+line) | [107 bytes](drop-first-line.mal) | 107 | [Assembly](drop-first-line.chasm) |
| [Dumping all the way](http://golf.shinh.org/p.rb?Dumping+all+the+way) | [3143 bytes](dumping-all-the-way.mal) | 3143 | [Assembly](dumping-all-the-way.chasm) |
| [Duplicate characters](http://golf.shinh.org/p.rb?Duplicate+characters) | [1037 bytes](duplicate-characters.mal) | 1037 | [Assembly](duplicate-characters.chasm) |
| [duplicate lines](http://golf.shinh.org/p.rb?duplicate+lines) | [13143 bytes](duplicate-lines.mal) | 13143 | [Assembly](duplicate-lines.chasm) |
| [duplicates](http://golf.shinh.org/p.rb?duplicates) | [3756 bytes](duplicates.mal) | 3756 | [Assembly](duplicates.chasm) |
| [e or x](http://golf.shinh.org/p.rb?e+or+x) | [2431 bytes](e-or-x.mal) | 2431 | [Assembly](e-or-x.chasm) |
| [e2](http://golf.shinh.org/p.rb?e2) | [952 bytes](e2.mal) | 952 | [Assembly](e2.chasm) |
| [Earnharder Numbers](http://golf.shinh.org/p.rb?Earnharder+Numbers) | [758 bytes](earnharder-numbers.mal) | 758 | [Assembly](earnharder-numbers.chasm) |
| [Earnhardt Numbers](http://golf.shinh.org/p.rb?Earnhardt+Numbers) | [132 bytes](earnhardt-numbers.mal) | 132 | [Assembly](earnhardt-numbers.chasm) |
| [Easy function](http://golf.shinh.org/p.rb?Easy+function) | [1312 bytes](easy-function.mal) | 1312 | [Assembly](easy-function.chasm) |
| [Easy JS problem](http://golf.shinh.org/p.rb?Easy+JS+problem) | [183 bytes](easy-js-problem.mal) | 183 | [Assembly](easy-js-problem.chasm) |
| [easy regexp](http://golf.shinh.org/p.rb?easy+regexp) | [3142 bytes](easy-regexp.mal) | 3142 | [Assembly](easy-regexp.chasm) |
| [edge of cuboid](http://golf.shinh.org/p.rb?edge+of+cuboid) | [3252 bytes](edge-of-cuboid.mal) | 3252 | [Assembly](edge-of-cuboid.chasm) |
| [edlin](http://golf.shinh.org/p.rb?edlin) | [3060 bytes](edlin.mal) | 3060 | [Assembly](edlin.chasm) |
| [eeevil numbers](http://golf.shinh.org/p.rb?eeevil+numbers) | [10023 bytes](eeevil-numbers.mal) | 10023 | [Assembly](eeevil-numbers.chasm) |
| [Egyptian fractions eaiser](http://golf.shinh.org/p.rb?Egyptian+fractions+eaiser) | [1285 bytes](egyptian-fractions-eaiser.mal) | 1285 | [Assembly](egyptian-fractions-eaiser.chasm) |
| [Egyptian fractions eaiser fixed](http://golf.shinh.org/p.rb?Egyptian+fractions+eaiser+fixed) | [1275 bytes](egyptian-fractions-eaiser-fixed.mal) | 1275 | [Assembly](egyptian-fractions-eaiser-fixed.chasm) |
| [ehangc](http://golf.shinh.org/p.rb?ehangc) | [2231 bytes](ehangc.mal) | 2231 | [Assembly](ehangc.chasm) |
| [eight hundred](http://golf.shinh.org/p.rb?eight+hundred) | [1247 bytes](eight-hundred.mal) | 1247 | [Assembly](eight-hundred.chasm) |
| [Ejection](http://golf.shinh.org/p.rb?Ejection) | [1200 bytes](ejection.mal) | 1200 | [Assembly](ejection.chasm) |
| [Ejection simplified](http://golf.shinh.org/p.rb?Ejection+simplified) | [952 bytes](ejection-simplified.mal) | 952 | [Assembly](ejection-simplified.chasm) |
| [EKG Sequence](http://golf.shinh.org/p.rb?EKG+Sequence) | [1467 bytes](ekg-sequence.mal) | 1467 | [Assembly](ekg-sequence.chasm) |
| [electronic dice](http://golf.shinh.org/p.rb?electronic+dice) | [9931 bytes](electronic-dice.mal) | 9931 | [Assembly](electronic-dice.chasm) |
| [Elias delta to Fibonacci](http://golf.shinh.org/p.rb?Elias+delta+to+Fibonacci) | [7452 bytes](elias-delta-to-fibonacci.mal) | 7452 | [Assembly](elias-delta-to-fibonacci.chasm) |
| [Ellipse circumference](http://golf.shinh.org/p.rb?Ellipse+circumference) | [5643 bytes](ellipse-circumference.mal) | 5643 | [Assembly](ellipse-circumference.chasm) |
| [embed](http://golf.shinh.org/p.rb?embed) | [4298 bytes](embed.mal) | 4298 | [Assembly](embed.chasm) |
| [Encoder decoder](http://golf.shinh.org/p.rb?Encoder+decoder) | [16772 bytes](encoder-decoder.mal) | 16772 | [Assembly](encoder-decoder.chasm) |
| [Engineering notation](http://golf.shinh.org/p.rb?Engineering+notation) | [662 bytes](engineering-notation.mal) | 662 | [Assembly](engineering-notation.chasm) |
| [Equal Temperament](http://golf.shinh.org/p.rb?Equal+Temperament) | [644 bytes](equal-temperament.mal) | 644 | [Assembly](equal-temperament.chasm) |
| [Equation](http://golf.shinh.org/p.rb?Equation) | [390 bytes](equation.mal) | 390 | [Assembly](equation.chasm) |
| [Equation Pyramid](http://golf.shinh.org/p.rb?Equation+Pyramid) | [1465 bytes](equation-pyramid.mal) | 1465 | [Assembly](equation-pyramid.chasm) |
| [Equation Ziggurat](http://golf.shinh.org/p.rb?Equation+Ziggurat) | [1139 bytes](equation-ziggurat.mal) | 1139 | [Assembly](equation-ziggurat.chasm) |
| [Equations](http://golf.shinh.org/p.rb?Equations) | [356 bytes](equations.mal) | 356 | [Assembly](equations.chasm) |
| [Error result](http://golf.shinh.org/p.rb?Error+result) | [54 bytes](error-result.mal) | 54 | [Assembly](error-result.chasm) |
| [euler constant](http://golf.shinh.org/p.rb?euler+constant) | [2023 bytes](euler-constant.mal) | 2023 | [Assembly](euler-constant.chasm) |
| [euro denominations](http://golf.shinh.org/p.rb?euro+denominations) | [15239 bytes](euro-denominations.mal) | 15239 | [Assembly](euro-denominations.chasm) |
| [Eval teh einput](http://golf.shinh.org/p.rb?Eval+teh+einput) | [77 bytes](eval-teh-einput.mal) | 77 | [Assembly](eval-teh-einput.chasm) |
| [Evaluate as Python II](http://golf.shinh.org/p.rb?Evaluate+as+Python+II) | [3523 bytes](evaluate-as-python-ii.mal) | 3523 | [Assembly](evaluate-as-python-ii.chasm) |
| [Evaluate formula](http://golf.shinh.org/p.rb?Evaluate+formula) | [436 bytes](evaluate-formula.mal) | 436 | [Assembly](evaluate-formula.chasm) |
| [even 2](http://golf.shinh.org/p.rb?even+2) | [116 bytes](even-2.mal) | 116 | [Assembly](even-2.chasm) |
| [Even Odd Decision](http://golf.shinh.org/p.rb?Even+Odd+Decision) | [198 bytes](even-odd-decision.mal) | 198 | [Assembly](even-odd-decision.chasm) |
| [evil triangle](http://golf.shinh.org/p.rb?evil+triangle) | [2032 bytes](evil-triangle.mal) | 2032 | [Assembly](evil-triangle.chasm) |
| [Excess3](http://golf.shinh.org/p.rb?Excess3) | [3053 bytes](excess3.mal) | 3053 | [Assembly](excess3.chasm) |
| [Exclamation Point](http://golf.shinh.org/p.rb?Exclamation+Point) | [7 bytes](exclamation-point.mal) | 7 | [Assembly](exclamation-point.chasm) · **Tie** |
| [exec](http://golf.shinh.org/p.rb?exec) | [449 bytes](exec.mal) | 449 | [Assembly](exec.chasm) |
| [Expand number ranges](http://golf.shinh.org/p.rb?Expand+number+ranges) | [5417 bytes](expand-number-ranges.mal) | 5417 | [Assembly](expand-number-ranges.chasm) |
| [Expand number ranges FIXED](http://golf.shinh.org/p.rb?Expand+number+ranges+FIXED) | [5250 bytes](expand-number-ranges-fixed.mal) | 5250 | [Assembly](expand-number-ranges-fixed.chasm) |
| [expand text](http://golf.shinh.org/p.rb?expand+text) | [11006 bytes](expand-text.mal) | 11006 | [Assembly](expand-text.chasm) |
| [Expression for appreciation](http://golf.shinh.org/p.rb?Expression+for+appreciation) | [928 bytes](expression-for-appreciation.mal) | 928 | [Assembly](expression-for-appreciation.chasm) |
| [Extract Data](http://golf.shinh.org/p.rb?Extract+Data) | [5151 bytes](extract-data.mal) | 5151 | [Assembly](extract-data.chasm) |
| [f 0](http://golf.shinh.org/p.rb?f+0) | [3516 bytes](f-0.mal) | 3516 | [Assembly](f-0.chasm) |
| [Face mark](http://golf.shinh.org/p.rb?Face+mark) | [7201 bytes](face-mark.mal) | 7201 | [Assembly](face-mark.chasm) |
| [Factoradic Decoder](http://golf.shinh.org/p.rb?Factoradic+Decoder) | [3076 bytes](factoradic-decoder.mal) | 3076 | [Assembly](factoradic-decoder.chasm) |
| [Factoradic Encoder](http://golf.shinh.org/p.rb?Factoradic+Encoder) | [6389 bytes](factoradic-encoder.mal) | 6389 | [Assembly](factoradic-encoder.chasm) |
| [Factorial](http://golf.shinh.org/p.rb?Factorial) | [2109 bytes](factorial.mal) | 2109 | [Assembly](factorial.chasm) |
| [Factorial1000](http://golf.shinh.org/p.rb?Factorial1000) | [10881 bytes](factorial1000.mal) | 10881 | [Assembly](factorial1000.chasm) |
| [falling number](http://golf.shinh.org/p.rb?falling+number) | [8742 bytes](falling-number.mal) | 8742 | [Assembly](falling-number.chasm) |
| [Fancy doubler](http://golf.shinh.org/p.rb?Fancy+doubler) | [715 bytes](fancy-doubler.mal) | 715 | [Assembly](fancy-doubler.chasm) |
| [Farey sequence](http://golf.shinh.org/p.rb?Farey+sequence) | [967 bytes](farey-sequence.mal) | 967 | [Assembly](farey-sequence.chasm) |
| [fibonacci](http://golf.shinh.org/p.rb?fibonacci) | [332 bytes](fibonacci-1798.mal) | 332 | [Assembly](fibonacci-1798.chasm) |
| [Fibonacci](http://golf.shinh.org/p.rb?Fibonacci) | [3093 bytes](fibonacci-1262.mal) | 3093 | [Assembly](fibonacci-1262.chasm) |
| [Fibonacci Block Spiral](http://golf.shinh.org/p.rb?Fibonacci+Block+Spiral) | [6184 bytes](fibonacci-block-spiral.mal) | 6184 | [Assembly](fibonacci-block-spiral.chasm) |
| [Fibonacci Numbers Censored](http://golf.shinh.org/p.rb?Fibonacci+Numbers+Censored) | [684 bytes](fibonacci-numbers-censored.mal) | 684 | [Assembly](fibonacci-numbers-censored.chasm) |
| [Fibonacci Spiral](http://golf.shinh.org/p.rb?Fibonacci+Spiral) | [5482 bytes](fibonacci-spiral.mal) | 5482 | [Assembly](fibonacci-spiral.chasm) |
| [Fibonacci Spiral Fixed](http://golf.shinh.org/p.rb?Fibonacci+Spiral+Fixed) | [5454 bytes](fibonacci-spiral-fixed.mal) | 5454 | [Assembly](fibonacci-spiral-fixed.chasm) |
| [Fifth Identity](http://golf.shinh.org/p.rb?Fifth+Identity) | [234 bytes](fifth-identity.mal) | 234 | [Assembly](fifth-identity.chasm) |
| [Fill Alternating Layers](http://golf.shinh.org/p.rb?Fill+Alternating+Layers) | [1297 bytes](fill-alternating-layers.mal) | 1297 | [Assembly](fill-alternating-layers.chasm) |
| [Fill in the blanks](http://golf.shinh.org/p.rb?Fill+in+the+blanks) | [2793 bytes](fill-in-the-blanks.mal) | 2793 | [Assembly](fill-in-the-blanks.chasm) |
| [fill oparators](http://golf.shinh.org/p.rb?fill+oparators) | [1462 bytes](fill-oparators.mal) | 1462 | [Assembly](fill-oparators.chasm) |
| [find anagrams](http://golf.shinh.org/p.rb?find+anagrams) | [973 bytes](find-anagrams.mal) | 973 | [Assembly](find-anagrams.chasm) |
| [find minimum cyclic parts](http://golf.shinh.org/p.rb?find+minimum+cyclic+parts) | [1075 bytes](find-minimum-cyclic-parts.mal) | 1075 | [Assembly](find-minimum-cyclic-parts.chasm) |
| [Find the impostors](http://golf.shinh.org/p.rb?Find+the+impostors) | [5833 bytes](find-the-impostors.mal) | 5833 | [Assembly](find-the-impostors.chasm) |
| [Find the nearest Prime](http://golf.shinh.org/p.rb?Find+the+nearest+Prime) | [8829 bytes](find-the-nearest-prime.mal) | 8829 | [Assembly](find-the-nearest-prime.chasm) |
| [Fire Emblem 4 RNG](http://golf.shinh.org/p.rb?Fire+Emblem+4+RNG) | [10659 bytes](fire-emblem-4-rng.mal) | 10659 | [Assembly](fire-emblem-4-rng.chasm) |
| [First Derangement](http://golf.shinh.org/p.rb?First+Derangement) | [7394 bytes](first-derangement.mal) | 7394 | [Assembly](first-derangement.chasm) |
| [fish simulation](http://golf.shinh.org/p.rb?fish+simulation) | [506 bytes](fish-simulation.mal) | 506 | [Assembly](fish-simulation.chasm) |
| [fix Hollerith encoding](http://golf.shinh.org/p.rb?fix+Hollerith+encoding) | [591 bytes](fix-hollerith-encoding.mal) | 591 | [Assembly](fix-hollerith-encoding.chasm) |
| [Fixed Print O](http://golf.shinh.org/p.rb?Fixed+Print+O) | [17 bytes](print-o.mal) | 17 | [Assembly](print-o.chasm) |
| [FIXED4 Maths Guessing Game 3IN1](http://golf.shinh.org/p.rb?FIXED4+Maths+Guessing+Game+3IN1) | [2710 bytes](fixed4-maths-guessing-game-3in1.mal) | 2710 | [Assembly](fixed4-maths-guessing-game-3in1.chasm) |
| [FizzFizz](http://golf.shinh.org/p.rb?FizzFizz) | [2158 bytes](fizzfizz.mal) | 2158 | [Assembly](fizzfizz.chasm) |
| [FizzFizzBuzzBuzz](http://golf.shinh.org/p.rb?FizzFizzBuzzBuzz) | [2158 bytes](fizzfizzbuzzbuzz.mal) | 2158 | [Assembly](fizzfizzbuzzbuzz.chasm) |
| [flipped chessboard](http://golf.shinh.org/p.rb?flipped+chessboard) | [897 bytes](flipped.mal) | 897 | [Assembly](flipped.chasm) |
| [floor log2](http://golf.shinh.org/p.rb?floor+log2) | [8303 bytes](floor-log2.mal) | 8303 | [Assembly](floor-log2.chasm) |
| [flower](http://golf.shinh.org/p.rb?flower) | [1629 bytes](flower.mal) | 1629 | [Assembly](flower.chasm) |
| [FM radio dial](http://golf.shinh.org/p.rb?FM+radio+dial) | [6798 bytes](fm-radio-dial.mal) | 6798 | [Assembly](fm-radio-dial.chasm) |
| [football league standings](http://golf.shinh.org/p.rb?football+league+standings) | [2126 bytes](football-league-standings.mal) | 2126 | [Assembly](football-league-standings.chasm) |
| [For Loop](http://golf.shinh.org/p.rb?For+Loop) | [1591 bytes](for-loop.mal) | 1591 | [Assembly](for-loop.chasm) |
| [format me](http://golf.shinh.org/p.rb?format+me) | [681 bytes](format-me.mal) | 681 | [Assembly](format-me.chasm) |
| [Fractal X](http://golf.shinh.org/p.rb?Fractal+X) | [12338 bytes](fractal-x.mal) | 12338 | [Assembly](fractal-x.chasm) |
| [FRACTRAN](http://golf.shinh.org/p.rb?FRACTRAN) | [6542 bytes](fractran.mal) | 6542 | [Assembly](fractran.chasm) |
| [FRACTRAN fixed](http://golf.shinh.org/p.rb?FRACTRAN+fixed) | [6602 bytes](fractran-fixed.mal) | 6602 | [Assembly](fractran-fixed.chasm) |
| [french sport climbing scale](http://golf.shinh.org/p.rb?french+sport+climbing+scale) | [519 bytes](french-sport-climbing-scale.mal) | 519 | [Assembly](french-sport-climbing-scale.chasm) |
| [friend of a friend](http://golf.shinh.org/p.rb?friend+of+a+friend) | [1249 bytes](friend-of-a-friend.mal) | 1249 | [Assembly](friend-of-a-friend.chasm) |
| [from UNIX time](http://golf.shinh.org/p.rb?from+UNIX+time) | [915 bytes](from-unix-time.mal) | 915 | [Assembly](from-unix-time.chasm) |
| [frowny or smiley](http://golf.shinh.org/p.rb?frowny+or+smiley) | [3509 bytes](frowny-or-smiley.mal) | 3509 | [Assembly](frowny-or-smiley.chasm) |
| [Function call expression](http://golf.shinh.org/p.rb?Function+call+expression) | [7921 bytes](function-call-expression.mal) | 7921 | [Assembly](function-call-expression.chasm) |
| [Funge spiral](http://golf.shinh.org/p.rb?Funge+spiral) | [1502 bytes](funge-spiral.mal) | 1502 | [Assembly](funge-spiral.chasm) |
| [fuzzy logic](http://golf.shinh.org/p.rb?fuzzy+logic) | [518 bytes](fuzzy-logic.mal) | 518 | [Assembly](fuzzy-logic.chasm) |
| [GA BU ZO MEU](http://golf.shinh.org/p.rb?GA+BU+ZO+MEU) | [2762 bytes](ga-bu-zo-meu.mal) | 2762 | [Assembly](ga-bu-zo-meu.chasm) |
| [Gaussian Prime](http://golf.shinh.org/p.rb?Gaussian+Prime) | [11619 bytes](gaussian-prime.mal) | 11619 | [Assembly](gaussian-prime.chasm) |
| [GCD Again](http://golf.shinh.org/p.rb?GCD+Again) | [621 bytes](gcd-again.mal) | 621 | [Assembly](gcd-again.chasm) |
| [GCD of 1 to n](http://golf.shinh.org/p.rb?GCD+of+1+to+n) | [94 bytes](gcd-of-1-to-n.mal) | 94 | [Assembly](gcd-of-1-to-n.chasm) |
| [General Number Field Sieve](http://golf.shinh.org/p.rb?General+Number+Field+Sieve) | [13 bytes](gnfs.mal) | 13 | [Assembly](gnfs.chasm) · **Tie** |
| [Getting a zero](http://golf.shinh.org/p.rb?Getting+a+zero) | [545 bytes](getting-a-zero.mal) | 545 | [Assembly](getting-a-zero.chasm) |
| [Ghost leg solver](http://golf.shinh.org/p.rb?Ghost+leg+solver) | [1241 bytes](ghost-leg-solver.mal) | 1241 | [Assembly](ghost-leg-solver.chasm) |
| [Ginormous number](http://golf.shinh.org/p.rb?Ginormous+number) | [6154 bytes](ginormous-number.mal) | 6154 | [Assembly](ginormous-number.chasm) |
| [Gizoogle](http://golf.shinh.org/p.rb?Gizoogle) | [6895 bytes](gizoogle.mal) | 6895 | [Assembly](gizoogle.chasm) |
| [gleitkommafreunde](http://golf.shinh.org/p.rb?gleitkommafreunde) | [3831 bytes](gleitkommafreunde.mal) | 3831 | [Assembly](gleitkommafreunde.chasm) |
| [gleitkommafreundefixed](http://golf.shinh.org/p.rb?gleitkommafreundefixed) | [3831 bytes](gleitkommafreundefixed.mal) | 3831 | [Assembly](gleitkommafreundefixed.chasm) |
| [Go capture](http://golf.shinh.org/p.rb?Go+capture) | [708 bytes](go-capture.mal) | 708 | [Assembly](go-capture.chasm) |
| [go outside](http://golf.shinh.org/p.rb?go+outside) | [591 bytes](go-outside.mal) | 591 | [Assembly](go-outside.chasm) |
| [go outside 2](http://golf.shinh.org/p.rb?go+outside+2) | [293 bytes](go-outside-2.mal) | 293 | [Assembly](go-outside-2.chasm) |
| [Golf ball pyramid](http://golf.shinh.org/p.rb?Golf+ball+pyramid) | [2965 bytes](golf-ball-pyramid.mal) | 2965 | [Assembly](golf-ball-pyramid.chasm) |
| [Googol division](http://golf.shinh.org/p.rb?Googol+division) | [844 bytes](googol-division.mal) | 844 | [Assembly](googol-division.chasm) |
| [Googol mod N](http://golf.shinh.org/p.rb?Googol+mod+N) | [17738 bytes](googol-mod-n.mal) | 17738 | [Assembly](googol-mod-n.chasm) |
| [Googolplex Mod N](http://golf.shinh.org/p.rb?Googolplex+Mod+N) | [17738 bytes](googolplex-mod-n.mal) | 17738 | [Assembly](googolplex-mod-n.chasm) |
| [Googolth fibonacci mod googol to ten](http://golf.shinh.org/p.rb?Googolth+fibonacci+mod+googol+to+ten) | [4514 bytes](googolth-fibonacci-mod-googol-to-ten.mal) | 4514 | [Assembly](googolth-fibonacci-mod-googol-to-ten.chasm) |
| [gooooooooooolf](http://golf.shinh.org/p.rb?gooooooooooolf) | [2593 bytes](gooooooooooolf.mal) | 2593 | [Assembly](gooooooooooolf.chasm) |
| [Gottfried Sequence](http://golf.shinh.org/p.rb?+Gottfried+Sequence) | [9093 bytes](gottfried-sequence.mal) | 9093 | [Assembly](gottfried-sequence.chasm) |
| [GPF in Binary](http://golf.shinh.org/p.rb?GPF+in+Binary) | [104 bytes](gpf-in-binary.mal) | 104 | [Assembly](gpf-in-binary.chasm) |
| [Graph](http://golf.shinh.org/p.rb?Graph) | [512 bytes](graph.mal) | 512 | [Assembly](graph.chasm) |
| [Graph Statistic](http://golf.shinh.org/p.rb?Graph+Statistic) | [10300 bytes](graph-statistic.mal) | 10300 | [Assembly](graph-statistic.chasm) |
| [Gray code](http://golf.shinh.org/p.rb?Gray+code) | [4638 bytes](gray-code.mal) | 4638 | [Assembly](gray-code.chasm) |
| [greater than N](http://golf.shinh.org/p.rb?greater+than+N) | [241 bytes](greater-than-n.mal) | 241 | [Assembly](greater-than-n.chasm) |
| [Greeting Animals](http://golf.shinh.org/p.rb?Greeting+Animals) | [10524 bytes](greeting-animals.mal) | 10524 | [Assembly](greeting-animals.chasm) |
| [grep golfing technique](http://golf.shinh.org/p.rb?grep+golfing+technique) | [667 bytes](grep-golfing-technique.mal) | 667 | [Assembly](grep-golfing-technique.chasm) |
| [grep leafs](http://golf.shinh.org/p.rb?grep+leafs) | [337 bytes](grep-leafs.mal) | 337 | [Assembly](grep-leafs.chasm) |
| [group elements](http://golf.shinh.org/p.rb?group+elements) | [3852 bytes](group-elements.mal) | 3852 | [Assembly](group-elements.chasm) |
| [Grouping](http://golf.shinh.org/p.rb?Grouping) | [4132 bytes](grouping.mal) | 4132 | [Assembly](grouping.chasm) |
| [grow letter rectangles](http://golf.shinh.org/p.rb?grow+letter+rectangles) | [1654 bytes](grow-letter-rectangles.mal) | 1654 | [Assembly](grow-letter-rectangles.chasm) |
| [Growing alphabet](http://golf.shinh.org/p.rb?Growing+alphabet) | [2055 bytes](growing.mal) | 2055 | [Assembly](growing.chasm) |
| [Growing Vines](http://golf.shinh.org/p.rb?Growing+Vines) | [3065 bytes](growing-vines.mal) | 3065 | [Assembly](growing-vines.chasm) |
| [gs2 example](http://golf.shinh.org/p.rb?gs2+example) | [509 bytes](gs2-example.mal) | 509 | [Assembly](gs2-example.chasm) |
| [GS2 hf](http://golf.shinh.org/p.rb?GS2+hf) | [2045 bytes](gs2-hf.mal) | 2045 | [Assembly](gs2-hf.chasm) |
| [GS2 hf FIXED](http://golf.shinh.org/p.rb?GS2+hf+FIXED) | [2045 bytes](gs2-hf-fixed.mal) | 2045 | [Assembly](gs2-hf-fixed.chasm) |
| [guess Base N](http://golf.shinh.org/p.rb?guess+Base+N) | [792 bytes](guess-base-n.mal) | 792 | [Assembly](guess-base-n.chasm) |
| [guess harder](http://golf.shinh.org/p.rb?guess+harder) | [792 bytes](guess-harder.mal) | 792 | [Assembly](guess-harder.chasm) |
| [Guess what it does](http://golf.shinh.org/p.rb?Guess+what+it+does) | [8339 bytes](guess-what-it-does.mal) | 8339 | [Assembly](guess-what-it-does.chasm) |
| [guess what it does extreme](http://golf.shinh.org/p.rb?guess+what+it+does+extreme) | [9650 bytes](guess-what-it-does-extreme.mal) | 9650 | [Assembly](guess-what-it-does-extreme.chasm) |
| [Half Catalan triangle](http://golf.shinh.org/p.rb?Half+Catalan+triangle) | [6829 bytes](half-catalan-triangle.mal) | 6829 | [Assembly](half-catalan-triangle.chasm) |
| [half integer](http://golf.shinh.org/p.rb?half+integer) | [4085 bytes](half-integer.mal) | 4085 | [Assembly](half-integer.chasm) |
| [half not](http://golf.shinh.org/p.rb?half+not) | [1060 bytes](half-not.mal) | 1060 | [Assembly](half-not.chasm) |
| [half reverse input](http://golf.shinh.org/p.rb?half+reverse+input) | [513 bytes](half-reverse-input.mal) | 513 | [Assembly](half-reverse-input.chasm) |
| [Half Sierpinski](http://golf.shinh.org/p.rb?Half+Sierpinski) | [1583 bytes](half-sierpinski.mal) | 1583 | [Assembly](half-sierpinski.chasm) |
| [Half Tree](http://golf.shinh.org/p.rb?Half+Tree) | [2324 bytes](half-tree.mal) | 2324 | [Assembly](half-tree.chasm) |
| [halting problem](http://golf.shinh.org/p.rb?halting+problem) | [110 bytes](halting-problem.mal) | 110 | [Assembly](halting-problem.chasm) |
| [Hamming distance of list](http://golf.shinh.org/p.rb?Hamming+distance+of+list) | [8664 bytes](hamming-distance-of-list.mal) | 8664 | [Assembly](hamming-distance-of-list.chasm) |
| [Hamming distance of list fixed](http://golf.shinh.org/p.rb?Hamming+distance+of+list+fixed) | [8712 bytes](hamming-distance-of-list-fixed.mal) | 8712 | [Assembly](hamming-distance-of-list-fixed.chasm) |
| [happy new year](http://golf.shinh.org/p.rb?happy+new+year) | [486 bytes](happy-new-year.mal) | 486 | [Assembly](happy-new-year.chasm) |
| [happy number](http://golf.shinh.org/p.rb?happy+number) | [6648 bytes](happy-number.mal) | 6648 | [Assembly](happy-number.chasm) |
| [HAPPY TWOSDAY](http://golf.shinh.org/p.rb?HAPPY+TWOSDAY) | [312 bytes](happy-twosday.mal) | 312 | [Assembly](happy-twosday.chasm) |
| [hard exercise](http://golf.shinh.org/p.rb?hard+exercise) | [421 bytes](hard-exercise.mal) | 421 | [Assembly](hard-exercise.chasm) |
| [Hard Exercise](http://golf.shinh.org/p.rb?Hard+Exercise) | [429 bytes](hard-exercise-1433.mal) | 429 | [Assembly](hard-exercise-1433.chasm) |
| [hardcode or not](http://golf.shinh.org/p.rb?hardcode+or+not) | [232 bytes](hardcode-or-not.mal) | 232 | [Assembly](hardcode-or-not.chasm) |
| [Hashbrown Sequence](http://golf.shinh.org/p.rb?Hashbrown+Sequence) | [1255 bytes](hashbrown-sequence.mal) | 1255 | [Assembly](hashbrown-sequence.chasm) |
| [HCPC points on this side of a line](http://golf.shinh.org/p.rb?HCPC+points+on+this+side+of+a+line) | [95 bytes](hcpc-points-on-this-side-of-a-line.mal) | 95 | [Assembly](hcpc-points-on-this-side-of-a-line.chasm) |
| [HCPC Print ASCII building](http://golf.shinh.org/p.rb?HCPC+Print+ASCII+building) | [257 bytes](building.mal) | 257 | [Assembly](building.chasm) |
| [Heavy Rotation](http://golf.shinh.org/p.rb?Heavy+Rotation) | [10864 bytes](heavy-rotation.mal) | 10864 | [Assembly](heavy-rotation.chasm) |
| [Hello broken keyboard](http://golf.shinh.org/p.rb?Hello+broken+keyboard) | [79 bytes](hello-keyboard.mal) | 44.079 | [Assembly](hello-keyboard.chasm) · [Weights](keyboard.cost) |
| [hello golfers](http://golf.shinh.org/p.rb?hello+golfers) | [399 bytes](hello-golfers.mal) | 399 | [Assembly](hello-golfers.chasm) |
| [hello hello world](http://golf.shinh.org/p.rb?hello+hello+world) | [12278 bytes](hello-hello.mal) | 12278 | [Assembly](hello-hello.chasm) |
| [Hello OCaml](http://golf.shinh.org/p.rb?Hello+OCaml) | [143 bytes](hello-ocaml.mal) | 143 | [Assembly](hello-ocaml.chasm) |
| [Hello transposable world](http://golf.shinh.org/p.rb?Hello+transposable+world) | [1721 bytes](transpose.mal) | 1721 | [Assembly](transpose.chasm) |
| [Hello World](http://golf.shinh.org/p.rb?Hello+World) | [55 bytes](hello-world.mal) | 55 | [Assembly](hello-world.chasm) |
| [hello WORLD](http://golf.shinh.org/p.rb?hello+WORLD) | [2185 bytes](hello-caps.mal) | 2185 | [Assembly](hello-caps.chasm) |
| [helloWorld](http://golf.shinh.org/p.rb?helloWorld) | [66 bytes](restricted.mal) | 66 | [Assembly](restricted.chasm) · [Weights](restricted.cost) |
| [helloworld](http://golf.shinh.org/p.rb?helloworld) | [66 bytes](helloworld.mal) | 66 | [Assembly](helloworld.chasm) |
| [Helloworld](http://golf.shinh.org/p.rb?Helloworld) | [19150 bytes](long-hello-record.mal) | 19150 | [Assembly](long-hello.chasm) · [Schedule](long-hello-record.cost) · [66 bytes](long-hello.mal) |
| [Helloworldless Hello world](http://golf.shinh.org/p.rb?Helloworldless+Hello+world) | [89 bytes](helloworldless.mal) | 89 | [Assembly](helloworldless.chasm) |
| [Hex offender](http://golf.shinh.org/p.rb?Hex+offender) | [2625 bytes](hex-offender.mal) | 2625 | [Assembly](hex-offender.chasm) |
| [hex table](http://golf.shinh.org/p.rb?hex+table) | [1293 bytes](hex-table.mal) | 1293 | [Assembly](hex-table.chasm) |
| [hexagon 2nd fixed](http://golf.shinh.org/p.rb?hexagon+2nd+fixed) | [4696 bytes](hexagon-2nd-fixed.mal) | 4696 | [Assembly](hexagon-2nd-fixed.chasm) |
| [Hexdraw](http://golf.shinh.org/p.rb?Hexdraw) | [693 bytes](hexdraw.mal) | 693 | [Assembly](hexdraw.chasm) |
| [Hiff Numbers](http://golf.shinh.org/p.rb?Hiff+Numbers) | [1323 bytes](hiff-numbers.mal) | 1323 | [Assembly](hiff-numbers.chasm) |
| [Hilbert Curve FIXED](http://golf.shinh.org/p.rb?Hilbert+Curve+FIXED) | [9034 bytes](hilbert-curve-fixed.mal) | 9034 | [Assembly](hilbert-curve-fixed.chasm) |
| [hkl](http://golf.shinh.org/p.rb?hkl) | [9533 bytes](hkl.mal) | 9533 | [Assembly](hkl.chasm) |
| [Hofstadter Q sequence](http://golf.shinh.org/p.rb?Hofstadter+Q+sequence) | [5124 bytes](hofstadter-q-sequence.mal) | 5124 | [Assembly](hofstadter-q-sequence.chasm) |
| [Hog Rider](http://golf.shinh.org/p.rb?Hog+Rider) | [76 bytes](hog-rider.mal) | 76 | [Assembly](hog-rider.chasm) |
| [holey rectangles](http://golf.shinh.org/p.rb?holey+rectangles) | [2563 bytes](holey-rectangles.mal) | 2563 | [Assembly](holey-rectangles.chasm) |
| [hopping number](http://golf.shinh.org/p.rb?hopping+number) | [1655 bytes](hopping-number.mal) | 1655 | [Assembly](hopping-number.chasm) |
| [hopping number fixed](http://golf.shinh.org/p.rb?hopping+number+fixed) | [1589 bytes](hopping-number-fixed.mal) | 1589 | [Assembly](hopping-number-fixed.chasm) |
| [horsegun numbers](http://golf.shinh.org/p.rb?horsegun+numbers) | [6787 bytes](horsegun-numbers.mal) | 6787 | [Assembly](horsegun-numbers.chasm) |
| [House of Santa Claus](http://golf.shinh.org/p.rb?House+of+Santa+Claus) | [2950 bytes](house-of-santa-claus.mal) | 2950 | [Assembly](house-of-santa-claus.chasm) |
| [How did youtube film you](http://golf.shinh.org/p.rb?How+did+youtube+film+you) | [8234 bytes](how-did-youtube-film-you.mal) | 8234 | [Assembly](how-did-youtube-film-you.chasm) |
| [How many langs](http://golf.shinh.org/p.rb?How+many+langs) | [6 bytes](how-many-langs.mal) | 6 | [Assembly](how-many-langs.chasm) · **Minimum** |
| [Hraogreining](http://golf.shinh.org/p.rb?Hraogreining) | [3222 bytes](hraogreining.mal) | 3222 | [Assembly](hraogreining.chasm) |
| [HTML paragraph](http://golf.shinh.org/p.rb?HTML+paragraph) | [1646 bytes](html-paragraph.mal) | 1646 | [Assembly](html-paragraph.chasm) |
| [Hypotenuse length](http://golf.shinh.org/p.rb?Hypotenuse+length) | [1314 bytes](hypotenuse-length.mal) | 1314 | [Assembly](hypotenuse-length.chasm) |
| [i had an idea for a golfing problem last night](http://golf.shinh.org/p.rb?i+had+an+idea+for+a+golfing+problem+last+night) | [117 bytes](forgot.mal) | 117 | [Assembly](forgot.chasm) |
| [I like unit fractions](http://golf.shinh.org/p.rb?I+like+unit+fractions) | [2008 bytes](i-like-unit-fractions.mal) | 2008 | [Assembly](i-like-unit-fractions.chasm) |
| [I love haskell](http://golf.shinh.org/p.rb?I+love+haskell) | [5724 bytes](i-love-haskell.mal) | 5724 | [Assembly](i-love-haskell.chasm) |
| [I Smoke Two Joints When I  Play Video Games](http://golf.shinh.org/p.rb?I+Smoke+Two+Joints+When+I++Play+Video+Games) | [1880 bytes](i-smoke-two-joints-when-i-play-video-games.mal) | 1880 | [Assembly](i-smoke-two-joints-when-i-play-video-games.chasm) |
| [I Smoke Two Joints When I  Play Video Games FIXED](http://golf.shinh.org/p.rb?I+Smoke+Two+Joints+When+I++Play+Video+Games+FIXED) | [1942 bytes](i-smoke-two-joints-when-i-play-video-games-fixed.mal) | 1942 | [Assembly](i-smoke-two-joints-when-i-play-video-games-fixed.chasm) |
| [i wrote this on my phone at the airport](http://golf.shinh.org/p.rb?i+wrote+this+on+my+phone+at+the+airport) | [799 bytes](i-wrote-this-on-my-phone-at-the-airport.mal) | 799 | [Assembly](i-wrote-this-on-my-phone-at-the-airport.chasm) |
| [ieee754](http://golf.shinh.org/p.rb?ieee754) | [3754 bytes](ieee754.mal) | 3754 | [Assembly](ieee754.chasm) |
| [If youre happy and you know it](http://golf.shinh.org/p.rb?If+youre+happy+and+you+know+it) | [1136 bytes](if-youre-happy-and-you-know-it.mal) | 1136 | [Assembly](if-youre-happy-and-you-know-it.chasm) |
| [Immediately Falling Odds](http://golf.shinh.org/p.rb?Immediately+Falling+Odds) | [1083 bytes](falling-odds.mal) | 1083 | [Assembly](falling-odds.chasm) |
| [Implement MiniStringFuck](http://golf.shinh.org/p.rb?Implement+MiniStringFuck) | [489 bytes](implement-ministringfuck.mal) | 489 | [Assembly](implement-ministringfuck.chasm) |
| [Implement Pluso](http://golf.shinh.org/p.rb?Implement+Pluso) | [436 bytes](implement-pluso.mal) | 436 | [Assembly](implement-pluso.chasm) |
| [Included in Circle](http://golf.shinh.org/p.rb?Included+in+Circle) | [5589 bytes](included-in-circle.mal) | 5589 | [Assembly](included-in-circle.chasm) |
| [Incremental Search](http://golf.shinh.org/p.rb?Incremental+Search) | [3525 bytes](incremental-search.mal) | 3525 | [Assembly](incremental-search.chasm) |
| [Incremental Search Backward](http://golf.shinh.org/p.rb?Incremental+Search+Backward) | [3525 bytes](incremental-search-backward.mal) | 3525 | [Assembly](incremental-search-backward.chasm) |
| [Indent Space Alignment](http://golf.shinh.org/p.rb?Indent+Space+Alignment) | [9807 bytes](indent-space-alignment.mal) | 9807 | [Assembly](indent-space-alignment.chasm) |
| [infinite vortex](http://golf.shinh.org/p.rb?infinite+vortex) | [1135 bytes](infinite-vortex.mal) | 1135 | [Assembly](infinite-vortex.chasm) |
| [Insert Dots Between All Date Parts](http://golf.shinh.org/p.rb?Insert+Dots+Between+All+Date+Parts) | [13827 bytes](insert-dots-between-all-date-parts.mal) | 13827 | [Assembly](insert-dots-between-all-date-parts.chasm) |
| [insert word length](http://golf.shinh.org/p.rb?insert+word+length) | [343 bytes](insert-word-length.mal) | 343 | [Assembly](insert-word-length.chasm) |
| [Instant sudoku maker](http://golf.shinh.org/p.rb?Instant+sudoku+maker) | [849 bytes](instant-sudoku-maker.mal) | 849 | [Assembly](instant-sudoku-maker.chasm) |
| [integer concatenation](http://golf.shinh.org/p.rb?integer+concatenation) | [462 bytes](integer-concatenation.mal) | 462 | [Assembly](integer-concatenation.chasm) |
| [Integer Ranges](http://golf.shinh.org/p.rb?Integer+Ranges) | [7359 bytes](integer-ranges.mal) | 7359 | [Assembly](integer-ranges.chasm) |
| [INTERCAL unary operators](http://golf.shinh.org/p.rb?INTERCAL+unary+operators) | [8532 bytes](intercal-unary-operators.mal) | 8532 | [Assembly](intercal-unary-operators.chasm) |
| [interleave first every third](http://golf.shinh.org/p.rb?interleave+first+every+third) | [1053 bytes](interleave-first-every-third.mal) | 1053 | [Assembly](interleave-first-every-third.chasm) |
| [international anarchy golf tournament](http://golf.shinh.org/p.rb?international+anarchy+golf+tournament) | [2526 bytes](international-anarchy-golf-tournament.mal) | 2526 | [Assembly](international-anarchy-golf-tournament.chasm) |
| [International Radiotelephony Spelling Alphabet](http://golf.shinh.org/p.rb?International+Radiotelephony+Spelling+Alphabet) | [14062 bytes](international-radiotelephony-spelling-alphabet.mal) | 14062 | [Assembly](international-radiotelephony-spelling-alphabet.chasm) |
| [International Radiotelephony Spelling Alphabet II](http://golf.shinh.org/p.rb?International+Radiotelephony+Spelling+Alphabet+II) | [2682 bytes](international-radiotelephony-spelling-alphabet-ii.mal) | 2682 | [Assembly](international-radiotelephony-spelling-alphabet-ii.chasm) |
| [Interpret Perl Code](http://golf.shinh.org/p.rb?Interpret+Perl+Code) | [146 bytes](interpret-perl-code.mal) | 146 | [Assembly](interpret-perl-code.chasm) |
| [inverse matrix](http://golf.shinh.org/p.rb?inverse+matrix) | [4850 bytes](inverse-matrix.mal) | 4850 | [Assembly](inverse-matrix.chasm) |
| [Inverse problem](http://golf.shinh.org/p.rb?Inverse+problem) | [654 bytes](inverse-problem.mal) | 654 | [Assembly](inverse-problem.chasm) |
| [Inverse Quine](http://golf.shinh.org/p.rb?Inverse+Quine) | [126 bytes](inverse.mal) | 126 | [Assembly](inverse.chasm) |
| [Invert FizzBuzz](http://golf.shinh.org/p.rb?Invert+FizzBuzz) | [1469 bytes](invert-fizzbuzz.mal) | 1469 | [Assembly](invert-fizzbuzz.chasm) |
| [IPv6 Compress](http://golf.shinh.org/p.rb?IPv6+Compress) | [298 bytes](ipv6-compress.mal) | 298 | [Assembly](ipv6-compress.chasm) |
| [IPv6 prefix representation](http://golf.shinh.org/p.rb?IPv6+prefix+representation) | [1234 bytes](ipv6-prefix-representation.mal) | 1234 | [Assembly](ipv6-prefix-representation.chasm) |
| [IQ Test](http://golf.shinh.org/p.rb?IQ+Test) | [5412 bytes](iq-test.mal) | 5412 | [Assembly](iq-test.chasm) |
| [irc](http://golf.shinh.org/p.rb?irc) | [576 bytes](irc.mal) | 576 | [Assembly](irc.chasm) |
| [is it a roman numeral](http://golf.shinh.org/p.rb?is+it+a+roman+numeral) | [4964 bytes](is-it-a-roman-numeral.mal) | 4964 | [Assembly](is-it-a-roman-numeral.chasm) |
| [is prime easy](http://golf.shinh.org/p.rb?is+prime+easy) | [145 bytes](is-prime-easy.mal) | 145 | [Assembly](is-prime-easy.chasm) |
| [Is Trivia Done Yet](http://golf.shinh.org/p.rb?Is+Trivia+Done+Yet) | [7708 bytes](is-trivia-done-yet.mal) | 7708 | [Assembly](is-trivia-done-yet.chasm) |
| [ISBN2](http://golf.shinh.org/p.rb?ISBN2) | [9081 bytes](isbn2.mal) | 9081 | [Assembly](isbn2.chasm) |
| [It is almost my brithday so here is a series of numbers](http://golf.shinh.org/p.rb?It+is+almost+my+brithday+so+here+is+a+series+of+numbers) | [1658 bytes](it-is-almost-my-brithday-so-here-is-a-series-of-number.mal) | 1658 | [Assembly](it-is-almost-my-brithday-so-here-is-a-series-of-number.chasm) |
| [Iterative Root](http://golf.shinh.org/p.rb?Iterative+Root) | [745 bytes](iterative-root.mal) | 745 | [Assembly](iterative-root.chasm) |
| [its raining cats and dogs](http://golf.shinh.org/p.rb?its+raining+cats+and+dogs) | [638 bytes](its-raining-cats-and-dogs.mal) | 638 | [Assembly](its-raining-cats-and-dogs.chasm) |
| [Jack o lantern generator](http://golf.shinh.org/p.rb?Jack+o+lantern+generator) | [3244 bytes](jack-o-lantern-generator.mal) | 3244 | [Assembly](jack-o-lantern-generator.chasm) |
| [japan coins](http://golf.shinh.org/p.rb?japan+coins) | [2408 bytes](japan-coins.mal) | 2408 | [Assembly](japan-coins.chasm) |
| [Japanese numeral for Ruby kaigi](http://golf.shinh.org/p.rb?Japanese+numeral+for+Ruby+kaigi) | [4600 bytes](japanese-numeral-for-ruby-kaigi.mal) | 4600 | [Assembly](japanese-numeral-for-ruby-kaigi.chasm) |
| [join lines](http://golf.shinh.org/p.rb?join+lines) | [3221 bytes](join-lines.mal) | 3221 | [Assembly](join-lines.chasm) |
| [JS golf 2](http://golf.shinh.org/p.rb?JS+golf+2) | [6134 bytes](js-golf-2.mal) | 6134 | [Assembly](js-golf-2.chasm) |
| [Jump Letters](http://golf.shinh.org/p.rb?Jump+Letters) | [13545 bytes](jump-letters.mal) | 13545 | [Assembly](jump-letters.chasm) |
| [Jumping all the way](http://golf.shinh.org/p.rb?Jumping+all+the+way) | [769 bytes](jumping-all-the-way.mal) | 769 | [Assembly](jumping-all-the-way.chasm) |
| [Just Checking II](http://golf.shinh.org/p.rb?Just+Checking+II) | [2242 bytes](just-checking-ii.mal) | 2242 | [Assembly](just-checking-ii.chasm) |
| [Just Filter 1](http://golf.shinh.org/p.rb?Just+Filter+1) | [297 bytes](just-filter-1.mal) | 297 | [Assembly](just-filter-1.chasm) |
| [kaggle cg scoring](http://golf.shinh.org/p.rb?kaggle+cg+scoring) | [1839 bytes](kaggle-cg-scoring.mal) | 1839 | [Assembly](kaggle-cg-scoring.chasm) |
| [Kaprekar numbers](http://golf.shinh.org/p.rb?Kaprekar+numbers) | [1816 bytes](kaprekar-numbers.mal) | 1816 | [Assembly](kaprekar-numbers.chasm) |
| [kaprekars constant](http://golf.shinh.org/p.rb?kaprekars+constant) | [19 bytes](kaprekars-constant.mal) | 19 | [Assembly](kaprekars-constant.chasm) |
| [kaprekars routine](http://golf.shinh.org/p.rb?kaprekars+routine) | [501 bytes](kaprekars-routine.mal) | 501 | [Assembly](kaprekars-routine.chasm) |
| [kibou to zetsu](http://golf.shinh.org/p.rb?kibou+to+zetsu) | [152 bytes](kibou-to-zetsu.mal) | 152 | [Assembly](kibou-to-zetsu.chasm) |
| [Kimariji](http://golf.shinh.org/p.rb?Kimariji) | [2409 bytes](kimariji.mal) | 2409 | [Assembly](kimariji.chasm) |
| [Knight Move](http://golf.shinh.org/p.rb?Knight+Move) | [993 bytes](knight-move.mal) | 993 | [Assembly](knight-move.chasm) |
| [Knight move sorted](http://golf.shinh.org/p.rb?Knight+move+sorted) | [6348 bytes](knight-move-sorted.mal) | 6348 | [Assembly](knight-move-sorted.chasm) |
| [Knight Moves](http://golf.shinh.org/p.rb?Knight+Moves) | [1821 bytes](knight-moves.mal) | 1821 | [Assembly](knight-moves.chasm) |
| [Knight Travel Speed](http://golf.shinh.org/p.rb?Knight+Travel+Speed) | [123 bytes](knight-travel-speed.mal) | 123 | [Assembly](knight-travel-speed.chasm) |
| [Kronecker product](http://golf.shinh.org/p.rb?Kronecker+product) | [8546 bytes](kronecker-product.mal) | 8546 | [Assembly](kronecker-product.chasm) |
| [Ladder corner problem](http://golf.shinh.org/p.rb?Ladder+corner+problem) | [2266 bytes](ladder-corner-problem.mal) | 2266 | [Assembly](ladder-corner-problem.chasm) |
| [Lambda](http://golf.shinh.org/p.rb?Lambda) | [1117 bytes](lambda.mal) | 1117 | [Assembly](lambda.chasm) |
| [Langtons Ant](http://golf.shinh.org/p.rb?Langtons+Ant) | [8670 bytes](langtons-ant.mal) | 8670 | [Assembly](langtons-ant.chasm) |
| [Language type](http://golf.shinh.org/p.rb?Language+type) | [2158 bytes](language-type.mal) | 2158 | [Assembly](language-type.chasm) |
| [Large Number Unknown Edition](http://golf.shinh.org/p.rb?Large+Number+Unknown+Edition) | [1241 bytes](large-number-unknown-edition.mal) | 1241 | [Assembly](large-number-unknown-edition.chasm) |
| [last non zero](http://golf.shinh.org/p.rb?last+non+zero) | [698 bytes](last-non-zero.mal) | 698 | [Assembly](last-non-zero.chasm) |
| [LASTDIGIT2](http://golf.shinh.org/p.rb?LASTDIGIT2) | [926 bytes](lastdigit2.mal) | 926 | [Assembly](lastdigit2.chasm) |
| [LASTDIGIT2 fixed and remixed](http://golf.shinh.org/p.rb?LASTDIGIT2+fixed+and+remixed) | [1821 bytes](lastdigit2-fixed-and-remixed.mal) | 1821 | [Assembly](lastdigit2-fixed-and-remixed.chasm) |
| [Late Christmas tree](http://golf.shinh.org/p.rb?Late+Christmas+tree) | [2068 bytes](late-christmas-tree.mal) | 2068 | [Assembly](late-christmas-tree.chasm) |
| [layout puzzle](http://golf.shinh.org/p.rb?layout+puzzle) | [7986 bytes](layout-puzzle.mal) | 7986 | [Assembly](layout-puzzle.chasm) |
| [LCM of 1 to n](http://golf.shinh.org/p.rb?LCM+of+1+to+n) | [2472 bytes](lcm-of-1-to-n.mal) | 2472 | [Assembly](lcm-of-1-to-n.chasm) |
| [Leap Year](http://golf.shinh.org/p.rb?Leap+Year) | [2182 bytes](leap-year.mal) | 2182 | [Assembly](leap-year.chasm) |
| [leap year](http://golf.shinh.org/p.rb?leap+year) | [14466 bytes](leap-year-101.mal) | 14466 | [Assembly](leap-year-101.chasm) |
| [Leap Years Long](http://golf.shinh.org/p.rb?Leap+Years+Long) | [3642 bytes](leap-years-long.mal) | 3642 | [Assembly](leap-years-long.chasm) |
| [Leapfrogging](http://golf.shinh.org/p.rb?Leapfrogging) | [1126 bytes](leapfrogging.mal) | 1126 | [Assembly](leapfrogging.chasm) |
| [LED recognition](http://golf.shinh.org/p.rb?LED+recognition) | [3387 bytes](led-recognition.mal) | 3387 | [Assembly](led-recognition.chasm) |
| [left pad](http://golf.shinh.org/p.rb?left+pad) | [17817 bytes](left-pad.mal) | 17817 | [Assembly](left-pad.chasm) |
| [left to right](http://golf.shinh.org/p.rb?left+to+right) | [5835 bytes](left-to-right.mal) | 5835 | [Assembly](left-to-right.chasm) |
| [Legendre constant](http://golf.shinh.org/p.rb?Legendre+constant) | [1030 bytes](legendre.mal) | 1030 | [Assembly](legendre.chasm) |
| [Length and first digit](http://golf.shinh.org/p.rb?Length+and+first+digit) | [283 bytes](length-and-first-digit.mal) | 283 | [Assembly](length-and-first-digit.chasm) |
| [Length of FizzBuzz](http://golf.shinh.org/p.rb?Length+of+FizzBuzz) | [934 bytes](length-of-fizzbuzz.mal) | 934 | [Assembly](length-of-fizzbuzz.chasm) |
| [Less than chain](http://golf.shinh.org/p.rb?Less+than+chain) | [2593 bytes](less-than-chain.mal) | 2593 | [Assembly](less-than-chain.chasm) |
| [Letter Primes](http://golf.shinh.org/p.rb?Letter+Primes) | [1053 bytes](letter-primes.mal) | 1053 | [Assembly](letter-primes.chasm) |
| [Letterbox Sequence](http://golf.shinh.org/p.rb?Letterbox+Sequence) | [1357 bytes](letterbox-sequence.mal) | 1357 | [Assembly](letterbox-sequence.chasm) |
| [Levenshtein Distance](http://golf.shinh.org/p.rb?Levenshtein+Distance) | [98 bytes](levenshtein-distance.mal) | 98 | [Assembly](levenshtein-distance.chasm) |
| [Leyland numbers](http://golf.shinh.org/p.rb?Leyland+numbers) | [2588 bytes](leyland-numbers.mal) | 2588 | [Assembly](leyland-numbers.chasm) |
| [Life game](http://golf.shinh.org/p.rb?Life+game) | [344 bytes](life-game.mal) | 344 | [Assembly](life-game.chasm) |
| [Life Liberty and Property](http://golf.shinh.org/p.rb?Life+Liberty+and+Property) | [1454 bytes](life-liberty-and-property.mal) | 1454 | [Assembly](life-liberty-and-property.chasm) |
| [Light bulb reset](http://golf.shinh.org/p.rb?Light+bulb+reset) | [309 bytes](light-bulb-reset.mal) | 309 | [Assembly](light-bulb-reset.chasm) |
| [Line counter](http://golf.shinh.org/p.rb?Line+counter) | [87 bytes](line-counter.mal) | 87 | [Assembly](line-counter.chasm) |
| [Linear Congruences](http://golf.shinh.org/p.rb?Linear+Congruences) | [4508 bytes](linear-congruences.mal) | 4508 | [Assembly](linear-congruences.chasm) |
| [Linus Sequence](http://golf.shinh.org/p.rb?Linus+Sequence) | [3041 bytes](linus-sequence.mal) | 3041 | [Assembly](linus-sequence.chasm) |
| [Linux words](http://golf.shinh.org/p.rb?Linux+words) | [1059 bytes](linux-words.mal) | 1059 | [Assembly](linux-words.chasm) |
| [List of IPhones by release date](http://golf.shinh.org/p.rb?List+of+IPhones+by+release+date) | [2953 bytes](list-of-iphones-by-release-date.mal) | 2953 | [Assembly](list-of-iphones-by-release-date.chasm) |
| [List of numbers to factor](http://golf.shinh.org/p.rb?List+of+numbers+to+factor) | [3859 bytes](list-of-numbers-to-factor.mal) | 3859 | [Assembly](list-of-numbers-to-factor.chasm) |
| [literate C](http://golf.shinh.org/p.rb?literate+C) | [10553 bytes](literate-c.mal) | 10553 | [Assembly](literate-c.chasm) |
| [log](http://golf.shinh.org/p.rb?log) | [1764 bytes](log.mal) | 1764 | [Assembly](log.chasm) |
| [Log Rider](http://golf.shinh.org/p.rb?Log+Rider) | [1230 bytes](log-rider.mal) | 1230 | [Assembly](log-rider.chasm) |
| [Logolygon](http://golf.shinh.org/p.rb?Logolygon) | [702 bytes](logolygon.mal) | 702 | [Assembly](logolygon.chasm) |
| [Lollipop](http://golf.shinh.org/p.rb?Lollipop) | [557 bytes](lollipop.mal) | 557 | [Assembly](lollipop.chasm) |
| [Long Division](http://golf.shinh.org/p.rb?Long+Division) | [2387 bytes](long-division.mal) | 2387 | [Assembly](long-division.chasm) |
| [Long Division FIXED](http://golf.shinh.org/p.rb?Long+Division+FIXED) | [2124 bytes](long-division-fixed.mal) | 2124 | [Assembly](long-division-fixed.chasm) |
| [Long Evils](http://golf.shinh.org/p.rb?Long+Evils) | [10015 bytes](long-evils.mal) | 10015 | [Assembly](long-evils.chasm) |
| [Long FizzBuzz](http://golf.shinh.org/p.rb?Long+FizzBuzz) | [1808 bytes](long-fizzbuzz.mal) | 1808 | [Assembly](long-fizzbuzz.chasm) |
| [Long Niven Numbers](http://golf.shinh.org/p.rb?Long+Niven+Numbers) | [4044 bytes](long-niven-numbers.mal) | 4044 | [Assembly](long-niven-numbers.chasm) |
| [Long Pi](http://golf.shinh.org/p.rb?Long+Pi) | [4602 bytes](long-pi-1811.mal) | 4602 | [Assembly](long-pi-1811.chasm) |
| [Long Pi 2](http://golf.shinh.org/p.rb?Long+Pi+2) | [4602 bytes](long-pi.mal) | 4602 | [Assembly](long-pi.chasm) |
| [Long sqrt2](http://golf.shinh.org/p.rb?Long+sqrt2) | [4552 bytes](long-sqrt2.mal) | 4552 | [Assembly](long-sqrt2.chasm) |
| [Longest Palindrome](http://golf.shinh.org/p.rb?Longest+Palindrome) | [2214 bytes](longest-palindrome.mal) | 2214 | [Assembly](longest-palindrome.chasm) |
| [Longest Repeated Substring FIXED](http://golf.shinh.org/p.rb?Longest+Repeated+Substring+FIXED) | [1522 bytes](longest-repeated-substring-fixed.mal) | 1522 | [Assembly](longest-repeated-substring-fixed.chasm) |
| [Looped grid](http://golf.shinh.org/p.rb?Looped+grid) | [1759 bytes](looped-grid.mal) | 1759 | [Assembly](looped-grid.chasm) |
| [Lower ASCII value](http://golf.shinh.org/p.rb?Lower+ASCII+value) | [2561 bytes](lower-ascii-value.mal) | 2561 | [Assembly](lower-ascii-value.chasm) |
| [lower bounds for acceptable dating](http://golf.shinh.org/p.rb?lower+bounds+for+acceptable+dating) | [2202 bytes](lower-bounds-for-acceptable-dating.mal) | 2202 | [Assembly](lower-bounds-for-acceptable-dating.chasm) |
| [Lucky Numbers](http://golf.shinh.org/p.rb?Lucky+Numbers) | [2374 bytes](lucky-numbers.mal) | 2374 | [Assembly](lucky-numbers.chasm) |
| [Luhn Algorithm FIXED](http://golf.shinh.org/p.rb?Luhn+Algorithm+FIXED) | [6852 bytes](luhn-algorithm-fixed.mal) | 6852 | [Assembly](luhn-algorithm-fixed.chasm) |
| [Luhn Sum](http://golf.shinh.org/p.rb?Luhn+Sum) | [3496 bytes](luhn-sum.mal) | 3496 | [Assembly](luhn-sum.chasm) |
| [Luke Two](http://golf.shinh.org/p.rb?Luke+Two) | [13285 bytes](luke-two.mal) | 13285 | [Assembly](luke-two.chasm) |
| [M plus D equals Y](http://golf.shinh.org/p.rb?M+plus+D+equals+Y) | [1437 bytes](m-plus-d-equals-y.mal) | 1437 | [Assembly](m-plus-d-equals-y.chasm) |
| [M plus D equals Y FIXED](http://golf.shinh.org/p.rb?M+plus+D+equals+Y+FIXED) | [1498 bytes](m-plus-d-equals-y-fixed.mal) | 1498 | [Assembly](m-plus-d-equals-y-fixed.chasm) |
| [main](http://golf.shinh.org/p.rb?main) | [21 bytes](main.mal) | 21 | [Assembly](main.chasm) · **Tie** |
| [Major Scales](http://golf.shinh.org/p.rb?Major+Scales) | [13069 bytes](major-scales.mal) | 13069 | [Assembly](major-scales.chasm) |
| [make 100](http://golf.shinh.org/p.rb?make+100) | [142 bytes](make-100.mal) | 142 | [Assembly](make-100.chasm) |
| [make 100 FIXED](http://golf.shinh.org/p.rb?make+100+FIXED) | [142 bytes](make-100-fixed.mal) | 142 | [Assembly](make-100-fixed.chasm) |
| [make 100 ver2](http://golf.shinh.org/p.rb?make+100+ver2) | [489 bytes](make-100-ver2.mal) | 489 | [Assembly](make-100-ver2.chasm) |
| [Make 24](http://golf.shinh.org/p.rb?Make+24) | [2254 bytes](make-24.mal) | 2254 | [Assembly](make-24.chasm) |
| [Make a bf interpreter changed](http://golf.shinh.org/p.rb?Make+a+bf+interpreter+changed) | [167 bytes](make-a-brainfuck-interpreter.mal) | 167 | [Assembly](make-a-brainfuck-interpreter.chasm) |
| [Make menu](http://golf.shinh.org/p.rb?Make+menu) | [471 bytes](make-menu.mal) | 471 | [Assembly](make-menu.chasm) |
| [Malbolge golf](http://golf.shinh.org/p.rb?Malbolge+golf) | [22 bytes](malbolge-golf.mal) | 22 | [Assembly](malbolge-golf.chasm) · **Tie** |
| [Mandelbrot](http://golf.shinh.org/p.rb?Mandelbrot) | [13296 bytes](mandelbrot.mal) | 13296 | [Assembly](mandelbrot.chasm) |
| [Mariko from above](http://golf.shinh.org/p.rb?Mariko+from+above) | [1213 bytes](mariko-from-above.mal) | 1213 | [Assembly](mariko-from-above.chasm) |
| [math slop](http://golf.shinh.org/p.rb?math+slop) | [108 bytes](math-slop.mal) | 108 | [Assembly](math-slop.chasm) |
| [MatriXOR](http://golf.shinh.org/p.rb?MatriXOR) | [993 bytes](matrixor.mal) | 993 | [Assembly](matrixor.chasm) |
| [Maximum Cyclic Segment Sum](http://golf.shinh.org/p.rb?Maximum+Cyclic+Segment+Sum) | [2187 bytes](maximum-cyclic-segment-sum.mal) | 2187 | [Assembly](maximum-cyclic-segment-sum.chasm) |
| [maximum word](http://golf.shinh.org/p.rb?maximum+word) | [2550 bytes](maximum-word.mal) | 2550 | [Assembly](maximum-word.chasm) |
| [MaxMinSwap](http://golf.shinh.org/p.rb?MaxMinSwap) | [9605 bytes](maxminswap.mal) | 9605 | [Assembly](maxminswap.chasm) |
| [McCarthy 91 function](http://golf.shinh.org/p.rb?McCarthy+91+function) | [18020 bytes](mccarthy-91-function.mal) | 18020 | [Assembly](mccarthy-91-function.chasm) |
| [meanwhile](http://golf.shinh.org/p.rb?meanwhile) | [638 bytes](meanwhile.mal) | 638 | [Assembly](meanwhile.chasm) |
| [Medal Rankings](http://golf.shinh.org/p.rb?Medal+Rankings) | [3576 bytes](medal-rankings.mal) | 3576 | [Assembly](medal-rankings.chasm) |
| [Mental calculation](http://golf.shinh.org/p.rb?Mental+calculation) | [3136 bytes](mental-calculation.mal) | 3136 | [Assembly](mental-calculation.chasm) |
| [Merge Digits](http://golf.shinh.org/p.rb?Merge+Digits) | [4654 bytes](merge-digits.mal) | 4654 | [Assembly](merge-digits.chasm) |
| [Merry Christmas 2021](http://golf.shinh.org/p.rb?Merry+Christmas+2021) | [1014 bytes](merry-christmas-2021.mal) | 1014 | [Assembly](merry-christmas-2021.chasm) |
| [Merry Christmas 2022](http://golf.shinh.org/p.rb?Merry+Christmas+2022) | [1353 bytes](merry-christmas-2022.mal) | 1353 | [Assembly](merry-christmas-2022.chasm) |
| [Merry Christmas 2023](http://golf.shinh.org/p.rb?Merry+Christmas+2023) | [531 bytes](merry-christmas-2023.mal) | 531 | [Assembly](merry-christmas-2023.chasm) |
| [Mersenne](http://golf.shinh.org/p.rb?Mersenne) | [710 bytes](mersenne.mal) | 710 | [Assembly](mersenne.chasm) |
| [Mersenne Prime Exponents](http://golf.shinh.org/p.rb?Mersenne+Prime+Exponents) | [138 bytes](mersenne-prime-exponents.mal) | 138 | [Assembly](mersenne-prime-exponents.chasm) |
| [middle lines](http://golf.shinh.org/p.rb?middle+lines) | [976 bytes](middle-lines.mal) | 976 | [Assembly](middle-lines.chasm) |
| [MIDI note number to frequency](http://golf.shinh.org/p.rb?MIDI+note+number+to+frequency) | [2656 bytes](midi-note-number-to-frequency.mal) | 2656 | [Assembly](midi-note-number-to-frequency.chasm) |
| [Minesweeper](http://golf.shinh.org/p.rb?Minesweeper) | [2890 bytes](minesweeper.mal) | 2890 | [Assembly](minesweeper.chasm) |
| [minesweeper](http://golf.shinh.org/p.rb?minesweeper) | [6593 bytes](minesweeper-1278.mal) | 6593 | [Assembly](minesweeper-1278.chasm) |
| [Minify month_day](http://golf.shinh.org/p.rb?Minify+month_day) | [3313 bytes](minify-month-day.mal) | 3313 | [Assembly](minify-month-day.chasm) |
| [minimal PostScript interpreter](http://golf.shinh.org/p.rb?minimal+PostScript+interpreter) | [18481 bytes](minimal-postscript.mal) | 18481 | [Assembly](minimal-postscript.chasm) |
| [Minimal scheme interpreter](http://golf.shinh.org/p.rb?Minimal+scheme+interpreter) | [115 bytes](minimal-scheme-interpreter.mal) | 115 | [Assembly](minimal-scheme-interpreter.chasm) |
| [Minimum Spanning Tree](http://golf.shinh.org/p.rb?Minimum+Spanning+Tree) | [7931 bytes](minimum-spanning-tree.mal) | 7931 | [Assembly](minimum-spanning-tree.chasm) |
| [Minkowski Bower constant](http://golf.shinh.org/p.rb?Minkowski+Bower+constant) | [4592 bytes](minkowski-bower-constant.mal) | 4592 | [Assembly](minkowski-bower-constant.chasm) |
| [minus infinity](http://golf.shinh.org/p.rb?minus+infinity) | [28 bytes](minus-infinity.mal) | 28 | [Assembly](minus-infinity.chasm) |
| [Missing Digit](http://golf.shinh.org/p.rb?Missing+Digit) | [901 bytes](missing-digit.mal) | 901 | [Assembly](missing-digit.chasm) |
| [Missing Number](http://golf.shinh.org/p.rb?Missing+Number) | [365 bytes](missing-number.mal) | 365 | [Assembly](missing-number.chasm) |
| [Missing Pieces](http://golf.shinh.org/p.rb?Missing+Pieces) | [4489 bytes](missing-pieces.mal) | 4489 | [Assembly](missing-pieces.chasm) |
| [mix lines](http://golf.shinh.org/p.rb?mix+lines) | [2589 bytes](mix-lines.mal) | 2589 | [Assembly](mix-lines.chasm) |
| [mix lines verbose](http://golf.shinh.org/p.rb?mix+lines+verbose) | [1116 bytes](mix-lines-verbose.mal) | 1116 | [Assembly](mix-lines-verbose.chasm) |
| [Mod 2 equals mod 3](http://golf.shinh.org/p.rb?Mod+2+equals+mod+3) | [476 bytes](mod-2-equals-mod-3.mal) | 476 | [Assembly](mod-2-equals-mod-3.chasm) |
| [Mod 2833812](http://golf.shinh.org/p.rb?Mod+2833812) | [183 bytes](mod-2833812.mal) | 183 | [Assembly](mod-2833812.chasm) |
| [modern art](http://golf.shinh.org/p.rb?modern+art) | [167 bytes](modern-art.mal) | 167 | [Assembly](modern-art.chasm) |
| [Modular Exponentiation](http://golf.shinh.org/p.rb?Modular+Exponentiation) | [4531 bytes](modular-exponentiation.mal) | 4531 | [Assembly](modular-exponentiation.chasm) |
| [Modular Exponentiation 2](http://golf.shinh.org/p.rb?Modular+Exponentiation+2) | [1354 bytes](modular-exponentiation-2.mal) | 1354 | [Assembly](modular-exponentiation-2.chasm) |
| [Modular Inverse](http://golf.shinh.org/p.rb?Modular+Inverse) | [3339 bytes](modular-inverse.mal) | 3339 | [Assembly](modular-inverse.chasm) |
| [Mold Sort](http://golf.shinh.org/p.rb?Mold+Sort) | [6343 bytes](mold-sort.mal) | 6343 | [Assembly](mold-sort.chasm) |
| [momomo](http://golf.shinh.org/p.rb?momomo) | [10236 bytes](momomo.mal) | 10236 | [Assembly](momomo.chasm) |
| [Monster group](http://golf.shinh.org/p.rb?Monster+group) | [220 bytes](monster.mal) | 220 | [Assembly](monster.chasm) |
| [Month Name](http://golf.shinh.org/p.rb?Month+Name) | [1439 bytes](month-name.mal) | 1439 | [Assembly](month-name.chasm) |
| [Monthly Calendar](http://golf.shinh.org/p.rb?Monthly+Calendar) | [8889 bytes](monthly-calendar.mal) | 8889 | [Assembly](monthly-calendar.chasm) |
| [moo FIXED](http://golf.shinh.org/p.rb?moo+FIXED) | [418 bytes](moo-fixed.mal) | 418 | [Assembly](moo-fixed.chasm) |
| [More restricted  Helloworld](http://golf.shinh.org/p.rb?More+restricted++Helloworld) | [66 bytes](more-restricted.mal) | 66 | [Assembly](more-restricted.chasm) |
| [Morse decode](http://golf.shinh.org/p.rb?Morse+decode) | [3001 bytes](morse-decode.mal) | 3001 | [Assembly](morse-decode.chasm) |
| [Move To Front Decode](http://golf.shinh.org/p.rb?Move+To+Front+Decode) | [1246 bytes](move-to-front-decode.mal) | 1246 | [Assembly](move-to-front-decode.chasm) |
| [Move To Front Encode](http://golf.shinh.org/p.rb?Move+To+Front+Encode) | [1044 bytes](move-to-front-encode.mal) | 1044 | [Assembly](move-to-front-encode.chasm) |
| [MRMCD12 deutsche zahlen](http://golf.shinh.org/p.rb?MRMCD12+deutsche+zahlen) | [486 bytes](mrmcd12-deutsche-zahlen.mal) | 486 | [Assembly](mrmcd12-deutsche-zahlen.chasm) |
| [MRMCD12 every other char](http://golf.shinh.org/p.rb?MRMCD12+every+other+char) | [841 bytes](mrmcd12-every-other-char.mal) | 841 | [Assembly](mrmcd12-every-other-char.chasm) |
| [MRMCD12 write squared](http://golf.shinh.org/p.rb?MRMCD12+write+squared) | [407 bytes](mrmcd12-write-squared.mal) | 407 | [Assembly](mrmcd12-write-squared.chasm) |
| [Multifactorials](http://golf.shinh.org/p.rb?Multifactorials) | [4111 bytes](multifactorials.mal) | 4111 | [Assembly](multifactorials.chasm) |
| [multiples](http://golf.shinh.org/p.rb?multiples) | [6793 bytes](multiples.mal) | 6793 | [Assembly](multiples.chasm) |
| [Multiplication Table](http://golf.shinh.org/p.rb?Multiplication+Table) | [2184 bytes](multiplication-table.mal) | 2184 | [Assembly](multiplication-table.chasm) |
| [Multiplication table](http://golf.shinh.org/p.rb?Multiplication+table) | [8031 bytes](multiplication-table-742.mal) | 8031 | [Assembly](multiplication-table-742.chasm) |
| [Multiply](http://golf.shinh.org/p.rb?Multiply) | [141 bytes](multiply.mal) | 141 | [Assembly](multiply.chasm) |
| [Multiply long version](http://golf.shinh.org/p.rb?Multiply+long+version) | [2901 bytes](multiply-long-version.mal) | 2901 | [Assembly](multiply-long-version.chasm) |
| [multiply SI units](http://golf.shinh.org/p.rb?multiply+SI+units) | [4293 bytes](multiply-si-units.mal) | 4293 | [Assembly](multiply-si-units.chasm) |
| [Multiplying Polynomials](http://golf.shinh.org/p.rb?Multiplying+Polynomials) | [1161 bytes](multiplying-polynomials.mal) | 1161 | [Assembly](multiplying-polynomials.chasm) |
| [Multiset FizzBuzz](http://golf.shinh.org/p.rb?Multiset+FizzBuzz) | [1946 bytes](multiset-fizzbuzz.mal) | 1946 | [Assembly](multiset-fizzbuzz.chasm) |
| [Multiset FizzBuzz FIXED](http://golf.shinh.org/p.rb?Multiset+FizzBuzz+FIXED) | [1750 bytes](multiset-fizzbuzz-fixed.mal) | 1750 | [Assembly](multiset-fizzbuzz-fixed.chasm) |
| [Multisource grid solving](http://golf.shinh.org/p.rb?Multisource+grid+solving) | [6765 bytes](multisource-grid-solving.mal) | 6765 | [Assembly](multisource-grid-solving.chasm) |
| [Multitap Input](http://golf.shinh.org/p.rb?Multitap+Input) | [82 bytes](multitap-input.mal) | 82 | [Assembly](multitap-input.chasm) |
| [Mustachify](http://golf.shinh.org/p.rb?Mustachify) | [472 bytes](mustachify.mal) | 472 | [Assembly](mustachify.chasm) |
| [mysterious binary sequence](http://golf.shinh.org/p.rb?mysterious+binary+sequence) | [946 bytes](mysterious-binary-sequence.mal) | 946 | [Assembly](mysterious-binary-sequence.chasm) |
| [Mysterious number](http://golf.shinh.org/p.rb?Mysterious+number) | [17635 bytes](mysterious-number.mal) | 17635 | [Assembly](mysterious-number.chasm) |
| [mysterious numbers](http://golf.shinh.org/p.rb?mysterious+numbers) | [2099 bytes](mysterious-numbers.mal) | 2099 | [Assembly](mysterious-numbers.chasm) |
| [mysterious parentheses](http://golf.shinh.org/p.rb?mysterious+parentheses) | [17268 bytes](mysterious-parentheses.mal) | 17268 | [Assembly](mysterious-parentheses.chasm) |
| [Mysterious thue morse ish string](http://golf.shinh.org/p.rb?Mysterious+thue+morse+ish+string) | [1803 bytes](mysterious-thue-morse.mal) | 1803 | [Assembly](mysterious-thue-morse.chasm) |
| [n in a row](http://golf.shinh.org/p.rb?n+in+a+row) | [43 bytes](n-in-a-row.mal) | 43 | [Assembly](n-in-a-row.chasm) |
| [N Queens](http://golf.shinh.org/p.rb?N+Queens) | [10866 bytes](n-queens.mal) | 10866 | [Assembly](n-queens.chasm) |
| [N rows of pascal triangle](http://golf.shinh.org/p.rb?N+rows+of+pascal+triangle) | [19242 bytes](pascal.mal) | 19242 | [Assembly](pascal.chasm) |
| [N rows of pascal triangle FIXED](http://golf.shinh.org/p.rb?N+rows+of+pascal+triangle+FIXED) | [19430 bytes](pascal-fixed.mal) | 19430 | [Assembly](pascal-fixed.chasm) |
| [n section](http://golf.shinh.org/p.rb?n+section) | [6857 bytes](n-section.mal) | 6857 | [Assembly](n-section.chasm) |
| [NABEATSU of the world](http://golf.shinh.org/p.rb?NABEATSU+of+the+world) | [6187 bytes](nabeatsu-of-the-world.mal) | 6187 | [Assembly](nabeatsu-of-the-world.chasm) |
| [name of alkanes](http://golf.shinh.org/p.rb?name+of+alkanes) | [6803 bytes](name-of-alkanes.mal) | 6803 | [Assembly](name-of-alkanes.chasm) |
| [Negative Number](http://golf.shinh.org/p.rb?Negative+Number) | [47 bytes](negative.mal) | 47 | [Assembly](negative.chasm) |
| [Neighbours on a Numpad](http://golf.shinh.org/p.rb?Neighbours+on+a+Numpad) | [396 bytes](neighbours-on-a-numpad.mal) | 396 | [Assembly](neighbours-on-a-numpad.chasm) |
| [NERD SNIPE PROBLEM](http://golf.shinh.org/p.rb?NERD+SNIPE+PROBLEM) | [3985 bytes](nerd-snipe-problem.mal) | 3985 | [Assembly](nerd-snipe-problem.chasm) |
| [Nest function](http://golf.shinh.org/p.rb?Nest+function) | [3874 bytes](nest-function.mal) | 3874 | [Assembly](nest-function.chasm) |
| [Nest the 0](http://golf.shinh.org/p.rb?Nest+the+0) | [160 bytes](nest-the-0.mal) | 160 | [Assembly](nest-the-0.chasm) |
| [Network mask](http://golf.shinh.org/p.rb?Network+mask) | [114 bytes](network-mask.mal) | 114 | [Assembly](network-mask.chasm) |
| [Network mask v2](http://golf.shinh.org/p.rb?Network+mask+v2) | [1762 bytes](network-mask-v2.mal) | 1762 | [Assembly](network-mask-v2.chasm) |
| [new range syntax](http://golf.shinh.org/p.rb?new+range+syntax) | [2493 bytes](range-syntax.mal) | 2493 | [Assembly](range-syntax.chasm) |
| [next odd number](http://golf.shinh.org/p.rb?next+odd+number) | [1464 bytes](next-odd-number.mal) | 1464 | [Assembly](next-odd-number.chasm) |
| [Nice Numbers](http://golf.shinh.org/p.rb?Nice+Numbers) | [9 bytes](nice-numbers.mal) | 9 | [Assembly](nice-numbers.chasm) · **Tie** |
| [nightmare problem](http://golf.shinh.org/p.rb?nightmare+problem) | [2032 bytes](nightmare-problem.mal) | 2032 | [Assembly](nightmare-problem.chasm) |
| [nine thirteen](http://golf.shinh.org/p.rb?nine+thirteen) | [467 bytes](nine-thirteen.mal) | 467 | [Assembly](nine-thirteen.chasm) |
| [No](http://golf.shinh.org/p.rb?No) | [8 bytes](no.mal) | 8 | [Assembly](no.chasm) · **Tie** |
| [no seventeen](http://golf.shinh.org/p.rb?no+seventeen) | [2262 bytes](no-seventeen.mal) | 2262 | [Assembly](no-seventeen.chasm) |
| [Non Decreasing Digits](http://golf.shinh.org/p.rb?Non+Decreasing+Digits) | [3013 bytes](non-decreasing-digits.mal) | 3013 | [Assembly](non-decreasing-digits.chasm) |
| [non increasing subsequence](http://golf.shinh.org/p.rb?non+increasing+subsequence) | [421 bytes](non-increasing-subsequence.mal) | 421 | [Assembly](non-increasing-subsequence.chasm) |
| [NoNumberBuzz](http://golf.shinh.org/p.rb?NoNumberBuzz) | [1030 bytes](nonumberbuzz.mal) | 1030 | [Assembly](nonumberbuzz.chasm) |
| [nop](http://golf.shinh.org/p.rb?nop) | [2 bytes](nop.mal) | 2 | [Assembly](nop.chasm) · **Minimum** |
| [Normal Distribution Table](http://golf.shinh.org/p.rb?Normal+Distribution+Table) | [11499 bytes](normal-distribution-table.mal) | 11499 | [Assembly](normal-distribution-table.chasm) |
| [Normalise path](http://golf.shinh.org/p.rb?Normalise+path) | [5653 bytes](normalise-path.mal) | 5653 | [Assembly](normalise-path.chasm) |
| [not echo](http://golf.shinh.org/p.rb?not+echo) | [283 bytes](not-echo.mal) | 283 | [Assembly](not-echo.chasm) |
| [Not FizzBuzz](http://golf.shinh.org/p.rb?Not+FizzBuzz) | [2569 bytes](not-fizzbuzz.mal) | 2569 | [Assembly](not-fizzbuzz.chasm) |
| [NOT gate](http://golf.shinh.org/p.rb?NOT+gate) | [53 bytes](not.mal) | 53 | [Assembly](not.chasm) |
| [Not Pascal Triangle](http://golf.shinh.org/p.rb?Not+Pascal+Triangle) | [3937 bytes](not-pascal-triangle.mal) | 3937 | [Assembly](not-pascal-triangle.chasm) |
| [Not Random](http://golf.shinh.org/p.rb?Not+Random) | [1298 bytes](not-random.mal) | 1298 | [Assembly](not-random.chasm) |
| [Not sum of three squares](http://golf.shinh.org/p.rb?Not+sum+of+three+squares) | [3286 bytes](not-sum-of-three-squares.mal) | 3286 | [Assembly](not-sum-of-three-squares.chasm) |
| [Nothing](http://golf.shinh.org/p.rb?Nothing) | [19 bytes](nothing.mal) | 19 | [Assembly](nothing.chasm) · **Tie** |
| [Nth FizzBuzz](http://golf.shinh.org/p.rb?Nth+FizzBuzz) | [6317 bytes](nth-fizzbuzz.mal) | 6317 | [Assembly](nth-fizzbuzz.chasm) |
| [Nth prime](http://golf.shinh.org/p.rb?Nth+prime) | [5942 bytes](nth-prime.mal) | 5942 | [Assembly](nth-prime.chasm) |
| [nth root of v](http://golf.shinh.org/p.rb?nth+root+of+v) | [1764 bytes](nth-root-of-v.mal) | 1764 | [Assembly](nth-root-of-v.chasm) |
| [nth words](http://golf.shinh.org/p.rb?nth+words) | [4291 bytes](nth-words.mal) | 4291 | [Assembly](nth-words.chasm) |
| [Number Compression](http://golf.shinh.org/p.rb?Number+Compression) | [205 bytes](number-compression.mal) | 205 | [Assembly](number-compression.chasm) |
| [Number Compression 2](http://golf.shinh.org/p.rb?Number+Compression+2) | [205 bytes](number-compression.mal) | 205 | [Assembly](number-compression.chasm) |
| [Number Compression 3](http://golf.shinh.org/p.rb?Number+Compression+3) | [9143 bytes](number-compression-3.mal) | 9143 | [Assembly](number-compression-3.chasm) |
| [Number in number](http://golf.shinh.org/p.rb?Number+in+number) | [14140 bytes](number-in-number.mal) | 14140 | [Assembly](number-in-number.chasm) |
| [Number Sequence](http://golf.shinh.org/p.rb?Number+Sequence) | [7847 bytes](number-sequence.mal) | 7847 | [Assembly](number-sequence.chasm) |
| [Number Sequence MEDIUM](http://golf.shinh.org/p.rb?Number+Sequence+MEDIUM) | [4229 bytes](number-sequence-medium.mal) | 4229 | [Assembly](number-sequence-medium.chasm) |
| [Number Sign](http://golf.shinh.org/p.rb?Number+Sign) | [2124 bytes](number-sign.mal) | 2124 | [Assembly](number-sign.chasm) |
| [number slide](http://golf.shinh.org/p.rb?number+slide) | [4261 bytes](number-slide.mal) | 4261 | [Assembly](number-slide.chasm) |
| [number stairs](http://golf.shinh.org/p.rb?number+stairs) | [272 bytes](number-stairs.mal) | 272 | [Assembly](number-stairs.chasm) |
| [Number Triangle](http://golf.shinh.org/p.rb?Number+Triangle) | [1495 bytes](number-triangle.mal) | 1495 | [Assembly](number-triangle.chasm) |
| [Numbering](http://golf.shinh.org/p.rb?Numbering) | [1906 bytes](numbering.mal) | 1906 | [Assembly](numbering.chasm) |
| [Numbers Cap](http://golf.shinh.org/p.rb?Numbers+Cap) | [456 bytes](numbers-cap.mal) | 456 | [Assembly](numbers-cap.chasm) |
| [numeros 1 to 324](http://golf.shinh.org/p.rb?numeros+1+to+324) | [6126 bytes](numeros-1-to-324.mal) | 6126 | [Assembly](numeros-1-to-324.chasm) |
| [numof 1 bits in 0 to 255](http://golf.shinh.org/p.rb?numof+1+bits+in+0+to+255) | [994 bytes](numof-1-bits-in-0-to-255.mal) | 994 | [Assembly](numof-1-bits-in-0-to-255.chasm) |
| [numwarp](http://golf.shinh.org/p.rb?numwarp) | [2450 bytes](numwarp.mal) | 2450 | [Assembly](numwarp.chasm) |
| [odd lines](http://golf.shinh.org/p.rb?odd+lines) | [2043 bytes](odd-lines.mal) | 2043 | [Assembly](odd-lines.chasm) |
| [Odd Three Digit Numbers Divisible By Three](http://golf.shinh.org/p.rb?Odd+Three+Digit+Numbers+Divisible+By+Three) | [3100 bytes](odd-three-digit-numbers-divisible-by-three.mal) | 3100 | [Assembly](odd-three-digit-numbers-divisible-by-three.chasm) |
| [Odious Numbers](http://golf.shinh.org/p.rb?Odious+Numbers) | [7942 bytes](odious-numbers.mal) | 7942 | [Assembly](odious-numbers.chasm) |
| [Odious Numbers With Bad BO](http://golf.shinh.org/p.rb?Odious+Numbers+With+Bad+BO) | [9005 bytes](odious-numbers-with-bad-bo.mal) | 9005 | [Assembly](odious-numbers-with-bad-bo.chasm) |
| [One char CAT](http://golf.shinh.org/p.rb?One+char+CAT) | [3 bytes](one-char-cat.mal) | 3 | [Assembly](one-char-cat.chasm) · **Tie** |
| [One Pass of Bubble Sort](http://golf.shinh.org/p.rb?One+Pass+of+Bubble+Sort) | [832 bytes](one-pass-of-bubble-sort.mal) | 832 | [Assembly](one-pass-of-bubble-sort.chasm) |
| [Order 666](http://golf.shinh.org/p.rb?Order+666) | [2070 bytes](order-666.mal) | 2070 | [Assembly](order-666.chasm) |
| [Ordered text permutations](http://golf.shinh.org/p.rb?Ordered+text+permutations) | [6887 bytes](ordered-text-permutations.mal) | 6887 | [Assembly](ordered-text-permutations.chasm) |
| [outer product](http://golf.shinh.org/p.rb?outer+product) | [4015 bytes](outer-product.mal) | 4015 | [Assembly](outer-product.chasm) |
| [Outline](http://golf.shinh.org/p.rb?Outline) | [2432 bytes](outline.mal) | 2432 | [Assembly](outline.chasm) |
| [Output 2015](http://golf.shinh.org/p.rb?Output+2015) | [15388 bytes](output-2015.mal) | 15388 | [Assembly](output-2015.chasm) |
| [output dollars](http://golf.shinh.org/p.rb?output+dollars) | [2437 bytes](output-dollars.mal) | 2437 | [Assembly](output-dollars.chasm) |
| [Output Sequence](http://golf.shinh.org/p.rb?Output+Sequence) | [2519 bytes](output-sequence.mal) | 2519 | [Assembly](output-sequence.chasm) |
| [Over print](http://golf.shinh.org/p.rb?Over+print) | [2622 bytes](over-print.mal) | 2622 | [Assembly](over-print.chasm) |
| [Oyster](http://golf.shinh.org/p.rb?Oyster) | [1064 bytes](oyster.mal) | 1064 | [Assembly](oyster.chasm) |
| [Oyster2](http://golf.shinh.org/p.rb?Oyster2) | [2577 bytes](oyster2.mal) | 2577 | [Assembly](oyster2.chasm) |
| [PalindromemordnilaP](http://golf.shinh.org/p.rb?PalindromemordnilaP) | [231 bytes](palindromemordnilap.mal) | 231 | [Assembly](palindromemordnilap.chasm) |
| [Palindromic prime](http://golf.shinh.org/p.rb?Palindromic+prime) | [1006 bytes](palindromic-prime.mal) | 1006 | [Assembly](palindromic-prime.chasm) |
| [Pandigital Roman Numerals](http://golf.shinh.org/p.rb?Pandigital+Roman+Numerals) | [300 bytes](pandigital-roman-numerals.mal) | 300 | [Assembly](pandigital-roman-numerals.chasm) |
| [paper sizes](http://golf.shinh.org/p.rb?paper+sizes) | [793 bytes](paper-sizes.mal) | 793 | [Assembly](paper-sizes.chasm) |
| [paren matching](http://golf.shinh.org/p.rb?paren+matching) | [917 bytes](paren-matching.mal) | 917 | [Assembly](paren-matching.chasm) |
| [parity of numbers](http://golf.shinh.org/p.rb?parity+of+numbers) | [908 bytes](parity-of-numbers.mal) | 908 | [Assembly](parity-of-numbers.chasm) |
| [parsrcDOTsh Revised](http://golf.shinh.org/p.rb?parsrcDOTsh+Revised) | [905 bytes](parsrcdotsh-revised.mal) | 905 | [Assembly](parsrcdotsh-revised.chasm) |
| [partition by parity](http://golf.shinh.org/p.rb?partition+by+parity) | [1197 bytes](partition-by-parity.mal) | 1197 | [Assembly](partition-by-parity.chasm) |
| [Partition function](http://golf.shinh.org/p.rb?Partition+function) | [6293 bytes](partition-function.mal) | 6293 | [Assembly](partition-function.chasm) |
| [pascal golf](http://golf.shinh.org/p.rb?pascal+golf) | [2243 bytes](pascal-golf.mal) | 2243 | [Assembly](pascal-golf.chasm) |
| [PATH](http://golf.shinh.org/p.rb?PATH) | [155 bytes](path.mal) | 155 | [Assembly](path.chasm) |
| [Paying in Pennies](http://golf.shinh.org/p.rb?Paying+in+Pennies) | [3694 bytes](paying-in-pennies.mal) | 3694 | [Assembly](paying-in-pennies.chasm) |
| [Peak Detection](http://golf.shinh.org/p.rb?Peak+Detection) | [1194 bytes](peak-detection.mal) | 1194 | [Assembly](peak-detection.chasm) |
| [Peano arithmetic](http://golf.shinh.org/p.rb?Peano+arithmetic) | [402 bytes](peano-arithmetic.mal) | 402 | [Assembly](peano-arithmetic.chasm) |
| [Peculiar Prime Printer](http://golf.shinh.org/p.rb?Peculiar+Prime+Printer) | [2005 bytes](peculiar-prime-printer.mal) | 2005 | [Assembly](peculiar-prime-printer.chasm) |
| [Pendulum](http://golf.shinh.org/p.rb?Pendulum) | [1401 bytes](pendulum.mal) | 1401 | [Assembly](pendulum.chasm) |
| [Perfect power logarithms](http://golf.shinh.org/p.rb?Perfect+power+logarithms) | [4252 bytes](perfect-power-logarithms.mal) | 4252 | [Assembly](perfect-power-logarithms.chasm) |
| [perfect square free](http://golf.shinh.org/p.rb?perfect+square+free) | [1577 bytes](perfect-square-free.mal) | 1577 | [Assembly](perfect-square-free.chasm) |
| [Period of first differences](http://golf.shinh.org/p.rb?Period+of+first+differences) | [1340 bytes](period-of-first-differences.mal) | 1340 | [Assembly](period-of-first-differences.chasm) |
| [Perl Special Variables](http://golf.shinh.org/p.rb?Perl+Special+Variables) | [1190 bytes](perl-special-variables.mal) | 1190 | [Assembly](perl-special-variables.chasm) |
| [Pernicious Numbers EASY](http://golf.shinh.org/p.rb?Pernicious+Numbers+EASY) | [486 bytes](pernicious-numbers-easy.mal) | 486 | [Assembly](pernicious-numbers-easy.chasm) |
| [PHP Array Addition](http://golf.shinh.org/p.rb?PHP+Array+Addition) | [1335 bytes](php-array-addition.mal) | 1335 | [Assembly](php-array-addition.chasm) |
| [PHP golf](http://golf.shinh.org/p.rb?PHP+golf) | [10 bytes](php-golf.mal) | 10 | [Assembly](php-golf.chasm) · **Tie** |
| [Pi Day 2026](http://golf.shinh.org/p.rb?Pi+Day+2026) | [9266 bytes](pi-day-2026.mal) | 9266 | [Assembly](pi-day-2026.chasm) |
| [Pi Day 2026 FIXED](http://golf.shinh.org/p.rb?Pi+Day+2026+FIXED) | [9301 bytes](pi-day-2026-fixed.mal) | 9301 | [Assembly](pi-day-2026-fixed.chasm) |
| [Pi forest](http://golf.shinh.org/p.rb?Pi+forest) | [5282 bytes](pi-forest.mal) | 5282 | [Assembly](pi-forest.chasm) |
| [Pi inside Pi](http://golf.shinh.org/p.rb?Pi+inside+Pi) | [486 bytes](pi-inside-pi.mal) | 486 | [Assembly](pi-inside-pi.chasm) |
| [picket fence](http://golf.shinh.org/p.rb?picket+fence) | [1108 bytes](picket-fence.mal) | 1108 | [Assembly](picket-fence.chasm) |
| [picket fence amidakuji](http://golf.shinh.org/p.rb?picket+fence+amidakuji) | [2758 bytes](picket-fence-amidakuji.mal) | 2758 | [Assembly](picket-fence-amidakuji.chasm) |
| [picket fence v2](http://golf.shinh.org/p.rb?picket+fence+v2) | [3815 bytes](picket-fence-v2.mal) | 3815 | [Assembly](picket-fence-v2.chasm) |
| [pig latin](http://golf.shinh.org/p.rb?pig+latin) | [496 bytes](pig-latin.mal) | 496 | [Assembly](pig-latin.chasm) |
| [Pileup](http://golf.shinh.org/p.rb?Pileup) | [4338 bytes](pileup.mal) | 4338 | [Assembly](pileup.chasm) |
| [plastic constant](http://golf.shinh.org/p.rb?plastic+constant) | [496 bytes](plastic.mal) | 496 | [Assembly](plastic.chasm) |
| [plexplexplex](http://golf.shinh.org/p.rb?plexplexplex) | [315 bytes](plexplexplex.mal) | 315 | [Assembly](plexplexplex.chasm) |
| [plot letter grid](http://golf.shinh.org/p.rb?plot+letter+grid) | [3785 bytes](plot-letter-grid.mal) | 3785 | [Assembly](plot-letter-grid.chasm) |
| [Plus](http://golf.shinh.org/p.rb?Plus) | [450 bytes](plus.mal) | 450 | [Assembly](plus.chasm) |
| [plus before times](http://golf.shinh.org/p.rb?plus+before+times) | [6359 bytes](plus-before-times.mal) | 6359 | [Assembly](plus-before-times.chasm) |
| [Plus insert](http://golf.shinh.org/p.rb?Plus+insert) | [4763 bytes](plus-insert.mal) | 4763 | [Assembly](plus-insert.chasm) |
| [point](http://golf.shinh.org/p.rb?point) | [3 bytes](point.mal) | 3 | [Assembly](point.chasm) · **Tie** |
| [polarised political climate](http://golf.shinh.org/p.rb?polarised+political+climate) | [2736 bytes](polarised-political-climate.mal) | 2736 | [Assembly](polarised-political-climate.chasm) |
| [Polynomial interpolation](http://golf.shinh.org/p.rb?Polynomial+interpolation) | [1634 bytes](polynomial-interpolation.mal) | 1634 | [Assembly](polynomial-interpolation.chasm) |
| [Polynomial Sequences](http://golf.shinh.org/p.rb?Polynomial+Sequences) | [951 bytes](polynomial-sequences.mal) | 951 | [Assembly](polynomial-sequences.chasm) |
| [Polynomial Sequences part 2](http://golf.shinh.org/p.rb?Polynomial+Sequences+part+2) | [3048 bytes](polynomial-sequences-part-2.mal) | 3048 | [Assembly](polynomial-sequences-part-2.chasm) |
| [Population count](http://golf.shinh.org/p.rb?Population+count) | [7600 bytes](population-count.mal) | 7600 | [Assembly](population-count.chasm) |
| [postfix to infix](http://golf.shinh.org/p.rb?postfix+to+infix) | [4231 bytes](postfix-to-infix.mal) | 4231 | [Assembly](postfix-to-infix.chasm) |
| [Power Set](http://golf.shinh.org/p.rb?Power+Set) | [1348 bytes](power-set.mal) | 1348 | [Assembly](power-set.chasm) |
| [Power Tree](http://golf.shinh.org/p.rb?Power+Tree) | [2115 bytes](power-tree.mal) | 2115 | [Assembly](power-tree.chasm) |
| [Power Tree slow](http://golf.shinh.org/p.rb?Power+Tree+slow) | [1905 bytes](power-tree-slow.mal) | 1905 | [Assembly](power-tree-slow.chasm) |
| [Power Type](http://golf.shinh.org/p.rb?Power+Type) | [14729 bytes](power-type.mal) | 14729 | [Assembly](power-type.chasm) |
| [PowerBuzz](http://golf.shinh.org/p.rb?PowerBuzz) | [1563 bytes](powerbuzz.mal) | 1563 | [Assembly](powerbuzz.chasm) |
| [PPAP](http://golf.shinh.org/p.rb?PPAP) | [493 bytes](ppap.mal) | 493 | [Assembly](ppap.chasm) |
| [Practical Numbers](http://golf.shinh.org/p.rb?Practical+Numbers) | [1895 bytes](practical-numbers.mal) | 1895 | [Assembly](practical-numbers.chasm) |
| [Pragraph counter](http://golf.shinh.org/p.rb?Pragraph+counter) | [94 bytes](pragraph-counter.mal) | 94 | [Assembly](pragraph-counter.chasm) |
| [prefectual capitals](http://golf.shinh.org/p.rb?prefectual+capitals) | [4433 bytes](prefectual-capitals.mal) | 4433 | [Assembly](prefectual-capitals.chasm) |
| [prefix to postfix](http://golf.shinh.org/p.rb?prefix+to+postfix) | [6947 bytes](prefix-to-postfix.mal) | 6947 | [Assembly](prefix-to-postfix.chasm) |
| [premium friday](http://golf.shinh.org/p.rb?premium+friday) | [1138 bytes](premium-friday.mal) | 1138 | [Assembly](premium-friday.chasm) |
| [prepared statement](http://golf.shinh.org/p.rb?prepared+statement) | [247 bytes](prepared-statement.mal) | 247 | [Assembly](prepared-statement.chasm) |
| [press row](http://golf.shinh.org/p.rb?press+row) | [1924 bytes](press-row.mal) | 1924 | [Assembly](press-row.chasm) |
| [Pretty Fractions](http://golf.shinh.org/p.rb?Pretty+Fractions) | [1668 bytes](pretty-fractions.mal) | 1668 | [Assembly](pretty-fractions.chasm) |
| [Primarily Prime Primes](http://golf.shinh.org/p.rb?Primarily+Prime+Primes) | [1117 bytes](primarily-prime-primes.mal) | 1117 | [Assembly](primarily-prime-primes.chasm) |
| [Prime differences](http://golf.shinh.org/p.rb?Prime+differences) | [1244 bytes](prime-differences.mal) | 1244 | [Assembly](prime-differences.chasm) |
| [Prime Digit Sum](http://golf.shinh.org/p.rb?Prime+Digit+Sum) | [69 bytes](prime-digit-sum.mal) | 69 | [Assembly](prime-digit-sum.chasm) |
| [Prime Knot](http://golf.shinh.org/p.rb?Prime+Knot) | [272 bytes](prime-knot.mal) | 272 | [Assembly](prime-knot.chasm) |
| [Prime Modular Inverse](http://golf.shinh.org/p.rb?Prime+Modular+Inverse) | [3243 bytes](prime-modular-inverse.mal) | 3243 | [Assembly](prime-modular-inverse.chasm) |
| [Prime Numbers](http://golf.shinh.org/p.rb?Prime+Numbers) | [1195 bytes](prime-numbers-1261.mal) | 1195 | [Assembly](prime-numbers-1261.chasm) |
| [prime powers](http://golf.shinh.org/p.rb?prime+powers) | [3725 bytes](prime-powers.mal) | 3725 | [Assembly](prime-powers.chasm) |
| [primitive brainfuck code](http://golf.shinh.org/p.rb?primitive+brainfuck+code) | [394 bytes](primitive-brainfuck-code.mal) | 394 | [Assembly](primitive-brainfuck-code.chasm) |
| [Print  ERROR](http://golf.shinh.org/p.rb?Print++ERROR) | [21 bytes](print-error.mal) | 21 | [Assembly](print-error.chasm) |
| [Print a difficult string](http://golf.shinh.org/p.rb?Print+a+difficult+string) | [50 bytes](difficult.mal) | 50 | [Assembly](difficult.chasm) |
| [Print a quine](http://golf.shinh.org/p.rb?Print+a+quine) | [2557 bytes](print-a-quine.mal) | 2557 | [Assembly](print-a-quine.chasm) |
| [Print a teapot](http://golf.shinh.org/p.rb?Print+a+teapot) | [138 bytes](teapot.mal) | 138 | [Assembly](teapot.chasm) |
| [print asdf hello world](http://golf.shinh.org/p.rb?print+asdf+hello+world) | [1486 bytes](asdf.mal) | 1486 | [Assembly](asdf.chasm) |
| [Print at](http://golf.shinh.org/p.rb?Print+at) | [7 bytes](print-at.mal) | 7 | [Assembly](print-at.chasm) · **Tie** |
| [Print below](http://golf.shinh.org/p.rb?Print+below) | [261 bytes](print-below.mal) | 261 | [Assembly](print-below.chasm) |
| [Print boop ten times](http://golf.shinh.org/p.rb?Print+boop+ten+times) | [348 bytes](boop.mal) | 348 | [Assembly](boop.chasm) |
| [Print bottle](http://golf.shinh.org/p.rb?Print+bottle) | [12681 bytes](print-bottle-unlimited-time.mal) | 12681 | [Assembly](print-bottle-unlimited-time.chasm) |
| [Print challenge EASY](http://golf.shinh.org/p.rb?Print+challenge+EASY) | [5 bytes](print-challenge-easy.mal) | 5 | [Assembly](print-challenge-easy.chasm) · **Tie** |
| [print current date](http://golf.shinh.org/p.rb?print+current+date) | [58 bytes](print-current-date.mal) | 58 | [Assembly](print-current-date.chasm) |
| [Print curve](http://golf.shinh.org/p.rb?Print+curve) | [7 bytes](print-curve.mal) | 7 | [Assembly](print-curve.chasm) · **Tie** |
| [Print Fractions](http://golf.shinh.org/p.rb?Print+Fractions) | [1693 bytes](print-fractions.mal) | 1693 | [Assembly](print-fractions.chasm) |
| [Print Fractions 2 Electric Telugu](http://golf.shinh.org/p.rb?Print+Fractions+2+Electric+Telugu) | [4263 bytes](print-fractions-2-electric-telugu.mal) | 4263 | [Assembly](print-fractions-2-electric-telugu.chasm) |
| [Print HhX](http://golf.shinh.org/p.rb?Print+HhX+) | [17 bytes](print-hhx.mal) | 17 | [Assembly](print-hhx.chasm) · **Tie** |
| [Print line number prefix](http://golf.shinh.org/p.rb?Print+line+number+prefix) | [920 bytes](print-line-number-prefix.mal) | 920 | [Assembly](print-line-number-prefix.chasm) |
| [Print Nothing](http://golf.shinh.org/p.rb?Print+Nothing) | [17 bytes](literal-zero.mal) | 17 | [Assembly](literal-zero.chasm) · **Minimum** |
| [Print nothing 2](http://golf.shinh.org/p.rb?Print+nothing+2) | [44 bytes](nothing-two.mal) | 44 | [Assembly](nothing-two.chasm) |
| [Print Nothing 3](http://golf.shinh.org/p.rb?Print+Nothing+3) | [2 bytes](print-nothing-3.mal) | 2 | [Assembly](print-nothing-3.chasm) · **Minimum** |
| [Print numbers  _Revised_](http://golf.shinh.org/p.rb?Print+numbers++_Revised_) | [244 bytes](print-numbers-revised.mal) | 244 | [Assembly](print-numbers-revised.chasm) |
| [Print O](http://golf.shinh.org/p.rb?Print+O) | [17 bytes](print-o.mal) | 17 | [Assembly](print-o.chasm) |
| [Print Our Code](http://golf.shinh.org/p.rb?Print+Our+Code) | [72 bytes](print-our-code.mal) | 72 | [Assembly](print-our-code.chasm) |
| [Print parenthases](http://golf.shinh.org/p.rb?Print+parenthases) | [5 bytes](brace.mal) | 5 | [Assembly](brace.chasm) · **Minimum** |
| [Print reversed ASCII](http://golf.shinh.org/p.rb?Print+reversed+ASCII) | [2676 bytes](reversed-ascii.mal) | 2676 | [Assembly](reversed-ascii.chasm) |
| [Print sequence ten](http://golf.shinh.org/p.rb?Print+sequence+ten) | [114 bytes](ten.mal) | 114 | [Assembly](ten.chasm) |
| [print the 2nd](http://golf.shinh.org/p.rb?print+the+2nd) | [1484 bytes](print-the-2nd.mal) | 1484 | [Assembly](print-the-2nd.chasm) |
| [print the numbers _ v1](http://golf.shinh.org/p.rb?print+the+numbers+_+v1) | [480 bytes](numbers-v1.mal) | 480 | [Assembly](numbers-v1.chasm) |
| [print the numbers _ v2](http://golf.shinh.org/p.rb?print+the+numbers+_+v2) | [537 bytes](numbers-v2.mal) | 537 | [Assembly](numbers-v2.chasm) |
| [print the numeros 1 to 100](http://golf.shinh.org/p.rb?print+the+numeros+1+to+100) | [1401 bytes](numeros.mal) | 1401 | [Assembly](numeros.chasm) |
| [print this text v5](http://golf.shinh.org/p.rb?print+this+text+v5) | [4884 bytes](print-text-v5.mal) | 4884 | [Assembly](print-text-v5.chasm) |
| [PrinterOriented Banner](http://golf.shinh.org/p.rb?PrinterOriented+Banner) | [16986 bytes](printeroriented-banner.mal) | 16986 | [Assembly](printeroriented-banner.chasm) |
| [private key generation](http://golf.shinh.org/p.rb?private+key+generation) | [6 bytes](private-key-generation.mal) | 6 | [Assembly](private-key-generation.chasm) · **Minimum** |
| [Product](http://golf.shinh.org/p.rb?Product) | [149 bytes](product.mal) | 149 | [Assembly](product.chasm) |
| [Programming language or IKEA furniture](http://golf.shinh.org/p.rb?Programming+language+or+IKEA+furniture) | [6026 bytes](programming-language-or-ikea-furniture.mal) | 6026 | [Assembly](programming-language-or-ikea-furniture.chasm) |
| [Prove the Equation](http://golf.shinh.org/p.rb?Prove+the+Equation) | [200 bytes](prove-the-equation.mal) | 200 | [Assembly](prove-the-equation.chasm) |
| [Pt100 thermometer](http://golf.shinh.org/p.rb?Pt100+thermometer) | [13543 bytes](pt100-thermometer.mal) | 13543 | [Assembly](pt100-thermometer.chasm) |
| [PTR](http://golf.shinh.org/p.rb?PTR) | [6247 bytes](ptr.mal) | 6247 | [Assembly](ptr.chasm) |
| [PubSubHubbub](http://golf.shinh.org/p.rb?PubSubHubbub) | [65 bytes](pubsubhubbub.mal) | 65 | [Assembly](pubsubhubbub.chasm) |
| [putter golf for Ruby kaigi](http://golf.shinh.org/p.rb?putter+golf+for+Ruby+kaigi) | [22 bytes](hello.mal) | 22 | [Assembly](hello.chasm) |
| [Puyo Puyo](http://golf.shinh.org/p.rb?Puyo+Puyo) | [1476 bytes](puyo-puyo.mal) | 1476 | [Assembly](puyo-puyo.chasm) |
| [Pythagorean Days](http://golf.shinh.org/p.rb?Pythagorean+Days) | [470 bytes](pythagorean-days.mal) | 470 | [Assembly](pythagorean-days.chasm) |
| [Pythagorean triple](http://golf.shinh.org/p.rb?Pythagorean+triple) | [17391 bytes](pythagorean-triple.mal) | 17391 | [Assembly](pythagorean-triple.chasm) |
| [Pythagorean triple fixed](http://golf.shinh.org/p.rb?Pythagorean+triple+fixed) | [17391 bytes](pythagorean-triple.mal) | 17391 | [Assembly](pythagorean-triple.chasm) |
| [python formatting tragedy](http://golf.shinh.org/p.rb?python+formatting+tragedy) | [1440 bytes](python-formatting-tragedy.mal) | 1440 | [Assembly](python-formatting-tragedy.chasm) |
| [Python interpreter](http://golf.shinh.org/p.rb?Python+interpreter) | [157 bytes](python-interpreter.mal) | 157 | [Assembly](python-interpreter.chasm) |
| [pythons new not function](http://golf.shinh.org/p.rb?pythons+new+not+function) | [1240 bytes](pythons-new-not-function.mal) | 1240 | [Assembly](pythons-new-not-function.chasm) |
| [QRRBBNNpppppppp](http://golf.shinh.org/p.rb?QRRBBNNpppppppp) | [4026 bytes](qrrbbnnpppppppp.mal) | 4026 | [Assembly](qrrbbnnpppppppp.chasm) |
| [Quaternion Multiplication](http://golf.shinh.org/p.rb?Quaternion+Multiplication) | [395 bytes](quaternion-multiplication.mal) | 395 | [Assembly](quaternion-multiplication.chasm) |
| [Quixey Challenge](http://golf.shinh.org/p.rb?Quixey+Challenge) | [732 bytes](quixey-challenge.mal) | 732 | [Assembly](quixey-challenge.chasm) |
| [Quote](http://golf.shinh.org/p.rb?Quote) | [6 bytes](quote.mal) | 6 | [Assembly](quote.chasm) · **Minimum** |
| [quote box](http://golf.shinh.org/p.rb?quote+box) | [3455 bytes](quote-box.mal) | 3455 | [Assembly](quote-box.chasm) |
| [Quote Mine](http://golf.shinh.org/p.rb?Quote+Mine) | [831 bytes](quote-mine.mal) | 831 | [Assembly](quote-mine.chasm) |
| [Quote Mine fixed](http://golf.shinh.org/p.rb?Quote+Mine+fixed) | [825 bytes](quote-mine-fixed.mal) | 825 | [Assembly](quote-mine-fixed.chasm) |
| [rad math](http://golf.shinh.org/p.rb?rad+math) | [4454 bytes](rad-math.mal) | 4454 | [Assembly](rad-math.chasm) |
| [Range Analysis](http://golf.shinh.org/p.rb?Range+Analysis) | [3147 bytes](range-analysis.mal) | 3147 | [Assembly](range-analysis.chasm) |
| [Ranking](http://golf.shinh.org/p.rb?Ranking) | [4254 bytes](ranking.mal) | 4254 | [Assembly](ranking.chasm) |
| [Ranking __REVENGE__](http://golf.shinh.org/p.rb?Ranking+__REVENGE__) | [5052 bytes](ranking-revenge.mal) | 5052 | [Assembly](ranking-revenge.chasm) |
| [Raus Sequence](http://golf.shinh.org/p.rb?Raus+Sequence) | [837 bytes](raus-sequence.mal) | 837 | [Assembly](raus-sequence.chasm) |
| [read calculator words](http://golf.shinh.org/p.rb?read+calculator+words) | [2876 bytes](read-calculator-words.mal) | 2876 | [Assembly](read-calculator-words.chasm) |
| [Read Diagonally](http://golf.shinh.org/p.rb?Read+Diagonally) | [3449 bytes](read-diagonally.mal) | 3449 | [Assembly](read-diagonally.chasm) |
| [Read EAN13 barcodes](http://golf.shinh.org/p.rb?Read+EAN13+barcodes) | [5847 bytes](read-ean13-barcodes.mal) | 5847 | [Assembly](read-ean13-barcodes.chasm) |
| [read english numbers](http://golf.shinh.org/p.rb?read+english+numbers) | [97 bytes](read-english-numbers.mal) | 97 | [Assembly](read-english-numbers.chasm) |
| [Read Time](http://golf.shinh.org/p.rb?Read+Time) | [15798 bytes](read-time.mal) | 15798 | [Assembly](read-time.chasm) |
| [Real Zero](http://golf.shinh.org/p.rb?Real+Zero) | [14 bytes](real-zero.mal) | 14 | [Assembly](real-zero.chasm) · **Minimum** |
| [Reapeated Printing](http://golf.shinh.org/p.rb?Reapeated+Printing) | [341 bytes](reapeated-printing.mal) | 341 | [Assembly](reapeated-printing.chasm) |
| [Recamans sequence](http://golf.shinh.org/p.rb?Recamans+sequence) | [1319 bytes](recamans-sequence.mal) | 1319 | [Assembly](recamans-sequence.chasm) |
| [Recamans sequence FIXED](http://golf.shinh.org/p.rb?Recamans+sequence+FIXED) | [1010 bytes](recamans-sequence-fixed.mal) | 1010 | [Assembly](recamans-sequence-fixed.chasm) |
| [Recreate the symbol string](http://golf.shinh.org/p.rb?Recreate+the+symbol+string) | [366 bytes](recreate-the-symbol-string.mal) | 366 | [Assembly](recreate-the-symbol-string.chasm) |
| [rect](http://golf.shinh.org/p.rb?rect) | [1257 bytes](rect.mal) | 1257 | [Assembly](rect.chasm) |
| [rectangle problem](http://golf.shinh.org/p.rb?rectangle+problem) | [2480 bytes](rectangle-area.mal) | 2480 | [Assembly](rectangle-area.chasm) |
| [Recursive Expansion](http://golf.shinh.org/p.rb?Recursive+Expansion) | [15106 bytes](recursive-expansion.mal) | 15106 | [Assembly](recursive-expansion.chasm) |
| [Reduce fractions](http://golf.shinh.org/p.rb?Reduce+fractions) | [571 bytes](reduce-fractions.mal) | 571 | [Assembly](reduce-fractions.chasm) |
| [Reduce fractions FIXED](http://golf.shinh.org/p.rb?Reduce+fractions+FIXED) | [571 bytes](reduce-fractions.mal) | 571 | [Assembly](reduce-fractions.chasm) |
| [regex automaton](http://golf.shinh.org/p.rb?regex+automaton) | [17550 bytes](regex-automaton.mal) | 17550 | [Assembly](regex-automaton.chasm) |
| [Regexpr Next Input](http://golf.shinh.org/p.rb?Regexpr+Next+Input) | [17465 bytes](regexpr-next-input.mal) | 17465 | [Assembly](regexpr-next-input.chasm) |
| [Regular polygon](http://golf.shinh.org/p.rb?Regular+polygon) | [5510 bytes](regular-polygon.mal) | 5510 | [Assembly](regular-polygon.chasm) |
| [Relationship ranking](http://golf.shinh.org/p.rb?Relationship+ranking) | [5061 bytes](relationship-ranking.mal) | 5061 | [Assembly](relationship-ranking.chasm) |
| [Relative Frequency](http://golf.shinh.org/p.rb?Relative+Frequency) | [923 bytes](relative-frequency.mal) | 923 | [Assembly](relative-frequency.chasm) |
| [Remenber Previous Input](http://golf.shinh.org/p.rb?Remenber+Previous+Input) | [9051 bytes](remenber-previous-input.mal) | 9051 | [Assembly](remenber-previous-input.chasm) |
| [Repair Lorem Ipsum](http://golf.shinh.org/p.rb?Repair+Lorem+Ipsum) | [2001 bytes](repair-lorem-ipsum.mal) | 2001 | [Assembly](repair-lorem-ipsum.chasm) |
| [repeat line](http://golf.shinh.org/p.rb?repeat+line) | [4870 bytes](repeat-line.mal) | 4870 | [Assembly](repeat-line.chasm) |
| [Repeated Number](http://golf.shinh.org/p.rb?Repeated+Number) | [997 bytes](repeated-number.mal) | 997 | [Assembly](repeated-number.chasm) |
| [repeated permutation](http://golf.shinh.org/p.rb?repeated+permutation) | [3026 bytes](repeated-permutation.mal) | 3026 | [Assembly](repeated-permutation.chasm) |
| [Repeated Triangularization](http://golf.shinh.org/p.rb?Repeated+Triangularization) | [2190 bytes](triangularization.mal) | 2190 | [Assembly](triangularization.chasm) |
| [Replace exercise](http://golf.shinh.org/p.rb?Replace+exercise) | [453 bytes](replace-exercise.mal) | 453 | [Assembly](replace-exercise.chasm) |
| [Replace exercise 2](http://golf.shinh.org/p.rb?Replace+exercise+2) | [195 bytes](replace-exercise-2.mal) | 195 | [Assembly](replace-exercise-2.chasm) |
| [replace last occurrence](http://golf.shinh.org/p.rb?replace+last+occurrence) | [6459 bytes](cat.mal) | 6459 | [Assembly](cat.chasm) |
| [replace last occurrence FIXED](http://golf.shinh.org/p.rb?replace+last+occurrence+FIXED) | [14935 bytes](replace-last-occurrence-fixed.mal) | 14935 | [Assembly](replace-last-occurrence-fixed.chasm) |
| [Resistor color code](http://golf.shinh.org/p.rb?Resistor+color+code) | [12732 bytes](resistor-color-code.mal) | 12732 | [Assembly](resistor-color-code.chasm) |
| [resolve variables](http://golf.shinh.org/p.rb?resolve+variables) | [3227 bytes](resolve-variables.mal) | 3227 | [Assembly](resolve-variables.chasm) |
| [Reverse BWT](http://golf.shinh.org/p.rb?Reverse+BWT) | [3024 bytes](reverse-bwt.mal) | 3024 | [Assembly](reverse-bwt.chasm) |
| [reverse entire input](http://golf.shinh.org/p.rb?reverse+entire+input) | [628 bytes](reverse-entire-input.mal) | 628 | [Assembly](reverse-entire-input.chasm) |
| [reverse input](http://golf.shinh.org/p.rb?reverse+input) | [176 bytes](reverse-input-1784.mal) | 176 | [Assembly](reverse-input-1784.chasm) |
| [Reverse lines and words](http://golf.shinh.org/p.rb?Reverse+lines+and+words) | [2237 bytes](reverse-lines-and-words.mal) | 2237 | [Assembly](reverse-lines-and-words.chasm) |
| [Reverse Repeated Printing](http://golf.shinh.org/p.rb?Reverse+Repeated+Printing) | [10601 bytes](reverse-repeated-printing.mal) | 10601 | [Assembly](reverse-repeated-printing.chasm) |
| [Reversed 8bit numbers](http://golf.shinh.org/p.rb?Reversed+8bit+numbers) | [4720 bytes](reversed-8bit-numbers.mal) | 4720 | [Assembly](reversed-8bit-numbers.chasm) |
| [reversed even or odd first](http://golf.shinh.org/p.rb?reversed+even+or+odd+first) | [2654 bytes](reversed-even-or-odd-first.mal) | 2654 | [Assembly](reversed-even-or-odd-first.chasm) |
| [Reves Puzzle](http://golf.shinh.org/p.rb?Reves+Puzzle) | [5914 bytes](reves-puzzle.mal) | 5914 | [Assembly](reves-puzzle.chasm) |
| [right time](http://golf.shinh.org/p.rb?right+time) | [12801 bytes](right-time.mal) | 12801 | [Assembly](right-time.chasm) |
| [Rijndael and its inverse](http://golf.shinh.org/p.rb?Rijndael+and+its+inverse) | [5125 bytes](rijndael-and-its-inverse.mal) | 5125 | [Assembly](rijndael-and-its-inverse.chasm) |
| [rising number](http://golf.shinh.org/p.rb?rising+number) | [5665 bytes](rising-number.mal) | 5665 | [Assembly](rising-number.chasm) |
| [Rock Around the Clock](http://golf.shinh.org/p.rb?Rock+Around+the+Clock) | [684 bytes](rock-around-the-clock.mal) | 684 | [Assembly](rock-around-the-clock.chasm) |
| [rock paper scissors blank](http://golf.shinh.org/p.rb?rock+paper+scissors+blank) | [1106 bytes](rock-paper-scissors-blank.mal) | 1106 | [Assembly](rock-paper-scissors-blank.chasm) |
| [Rockstar 2](http://golf.shinh.org/p.rb?Rockstar+2) | [964 bytes](rockstar-2.mal) | 964 | [Assembly](rockstar-2.chasm) |
| [rockstar arithmetic](http://golf.shinh.org/p.rb?rockstar+arithmetic) | [3298 bytes](rockstar-arithmetic.mal) | 3298 | [Assembly](rockstar-arithmetic.chasm) |
| [Rolling division](http://golf.shinh.org/p.rb?Rolling+division) | [811 bytes](rolling-division.mal) | 811 | [Assembly](rolling-division.chasm) |
| [Roman numeral](http://golf.shinh.org/p.rb?Roman+numeral) | [6820 bytes](roman-numeral.mal) | 6820 | [Assembly](roman-numeral.chasm) |
| [Rot123456789](http://golf.shinh.org/p.rb?Rot123456789) | [583 bytes](rot123456789.mal) | 583 | [Assembly](rot123456789.chasm) |
| [rot13](http://golf.shinh.org/p.rb?rot13) | [14585 bytes](rot13.mal) | 14585 | [Assembly](rot13.chasm) |
| [rotate arrows](http://golf.shinh.org/p.rb?rotate+arrows) | [3938 bytes](rotate-arrows.mal) | 3938 | [Assembly](rotate-arrows.chasm) |
| [rotate arrows FIXED](http://golf.shinh.org/p.rb?rotate+arrows+FIXED) | [3943 bytes](rotate-arrows-fixed.mal) | 3943 | [Assembly](rotate-arrows-fixed.chasm) |
| [rotate counterclockwise](http://golf.shinh.org/p.rb?rotate+counterclockwise+) | [725 bytes](rotate-counterclockwise.mal) | 725 | [Assembly](rotate-counterclockwise.chasm) |
| [Rotate letters](http://golf.shinh.org/p.rb?Rotate+letters) | [885 bytes](rotate-letters.mal) | 885 | [Assembly](rotate-letters.chasm) |
| [Rotate letters FIXED](http://golf.shinh.org/p.rb?Rotate+letters+FIXED) | [884 bytes](rotate-letters-fixed.mal) | 884 | [Assembly](rotate-letters-fixed.chasm) |
| [rotate lines reversely](http://golf.shinh.org/p.rb?rotate+lines+reversely) | [6183 bytes](rotate-lines-reversely.mal) | 6183 | [Assembly](rotate-lines-reversely.chasm) |
| [Rounding off](http://golf.shinh.org/p.rb?Rounding+off) | [3443 bytes](rounding-off.mal) | 3443 | [Assembly](rounding-off.chasm) |
| [RPN calculator FIXED NO REALLY](http://golf.shinh.org/p.rb?RPN+calculator+FIXED+NO+REALLY) | [424 bytes](rpn-calculator-fixed-no-really.mal) | 424 | [Assembly](rpn-calculator-fixed-no-really.chasm) |
| [RPS winner](http://golf.shinh.org/p.rb?RPS+winner) | [4971 bytes](rps-winner.mal) | 4971 | [Assembly](rps-winner.chasm) |
| [Ruby](http://golf.shinh.org/p.rb?Ruby) | [10938 bytes](ruby.mal) | 10938 | [Assembly](ruby.chasm) |
| [Ruby Quine](http://golf.shinh.org/p.rb?Ruby+Quine) | [381 bytes](ruby-quine.mal) | 381 | [Assembly](ruby-quine.chasm) |
| [Rule 30](http://golf.shinh.org/p.rb?Rule+30) | [2586 bytes](rule-30.mal) | 2586 | [Assembly](rule-30.chasm) |
| [Runge Kutta](http://golf.shinh.org/p.rb?Runge+Kutta) | [3314 bytes](runge-kutta.mal) | 3314 | [Assembly](runge-kutta.chasm) |
| [Same sum FIXED](http://golf.shinh.org/p.rb?Same+sum+FIXED) | [1156 bytes](same-sum-fixed.mal) | 1156 | [Assembly](same-sum-fixed.chasm) |
| [sandglass](http://golf.shinh.org/p.rb?sandglass) | [4999 bytes](sandglass.mal) | 4999 | [Assembly](sandglass.chasm) |
| [SAT solver](http://golf.shinh.org/p.rb?SAT+solver) | [1041 bytes](sat-solver.mal) | 1041 | [Assembly](sat-solver.chasm) |
| [scrabble](http://golf.shinh.org/p.rb?scrabble) | [2582 bytes](scrabble-701.mal) | 2582 | [Assembly](scrabble-701.chasm) |
| [Scrabble Score](http://golf.shinh.org/p.rb?Scrabble+Score) | [2374 bytes](scrabble-score.mal) | 2374 | [Assembly](scrabble-score.chasm) |
| [Scrabble score](http://golf.shinh.org/p.rb?Scrabble+score) | [1641 bytes](scrabble-score-653.mal) | 1641 | [Assembly](scrabble-score-653.chasm) |
| [scrrable fix](http://golf.shinh.org/p.rb?scrrable+fix) | [2534 bytes](scrrable-fix.mal) | 2534 | [Assembly](scrrable-fix.chasm) |
| [Secretly Satanic Numbers](http://golf.shinh.org/p.rb?Secretly+Satanic+Numbers) | [1018 bytes](secretly-satanic-numbers.mal) | 1018 | [Assembly](secretly-satanic-numbers.chasm) |
| [Security Door](http://golf.shinh.org/p.rb?Security+Door) | [1427 bytes](security-door.mal) | 1427 | [Assembly](security-door.chasm) |
| [see you in 2023 losers](http://golf.shinh.org/p.rb?see+you+in+2023+losers) | [107 bytes](see-you-in-2023-losers.mal) | 107 | [Assembly](see-you-in-2023-losers.chasm) |
| [Self Numbers](http://golf.shinh.org/p.rb?Self+Numbers) | [6864 bytes](self-numbers.mal) | 6864 | [Assembly](self-numbers.chasm) |
| [Separator](http://golf.shinh.org/p.rb?Separator) | [2001 bytes](separator.mal) | 2001 | [Assembly](separator.chasm) |
| [seq](http://golf.shinh.org/p.rb?seq) | [758 bytes](seq.mal) | 758 | [Assembly](seq.chasm) |
| [Set symmetric difference](http://golf.shinh.org/p.rb?Set+symmetric+difference) | [1470 bytes](set-symmetric-difference.mal) | 1470 | [Assembly](set-symmetric-difference.chasm) |
| [seven is zero](http://golf.shinh.org/p.rb?seven+is+zero) | [604 bytes](seven-is-zero.mal) | 604 | [Assembly](seven-is-zero.chasm) |
| [Sharkovskii order](http://golf.shinh.org/p.rb?Sharkovskii+order) | [1133 bytes](sharkovskii-order.mal) | 1133 | [Assembly](sharkovskii-order.chasm) |
| [Sheepshead](http://golf.shinh.org/p.rb?Sheepshead) | [989 bytes](sheepshead-1635.mal) | 989 | [Assembly](sheepshead-1635.chasm) |
| [Sheepshead ASCII](http://golf.shinh.org/p.rb?Sheepshead+ASCII) | [1506 bytes](sheepshead.mal) | 1506 | [Assembly](sheepshead.chasm) |
| [Shifting Pattern Fixed](http://golf.shinh.org/p.rb?Shifting+Pattern+Fixed) | [1497 bytes](shifting-pattern-fixed.mal) | 1497 | [Assembly](shifting-pattern-fixed.chasm) |
| [Shogi Matrix](http://golf.shinh.org/p.rb?Shogi+Matrix) | [676 bytes](shogi-matrix.mal) | 676 | [Assembly](shogi-matrix.chasm) |
| [Short Print O](http://golf.shinh.org/p.rb?Short+Print+O) | [17 bytes](print-o.mal) | 17 | [Assembly](print-o.chasm) |
| [Short time Print O](http://golf.shinh.org/p.rb?Short+time+Print+O) | [17 bytes](print-o.mal) | 17 | [Assembly](print-o.chasm) |
| [Shorter Roman Numerals](http://golf.shinh.org/p.rb?Shorter+Roman+Numerals) | [1022 bytes](shorter-roman-numerals.mal) | 1022 | [Assembly](shorter-roman-numerals.chasm) |
| [shortest non occuring sequence](http://golf.shinh.org/p.rb?shortest+non+occuring+sequence) | [368 bytes](shortest-non-occuring-sequence.mal) | 368 | [Assembly](shortest-non-occuring-sequence.chasm) |
| [Sierpinski Carpet](http://golf.shinh.org/p.rb?Sierpinski+Carpet) | [3168 bytes](sierpinski-carpet.mal) | 3168 | [Assembly](sierpinski-carpet.chasm) |
| [Sierpinski Fractal](http://golf.shinh.org/p.rb?Sierpinski+Fractal) | [4902 bytes](sierpinski-fractal.mal) | 4902 | [Assembly](sierpinski-fractal.chasm) |
| [Sign of inequality](http://golf.shinh.org/p.rb?Sign+of+inequality) | [7906 bytes](sign-of-inequality.mal) | 7906 | [Assembly](sign-of-inequality.chasm) |
| [Sign of permutations](http://golf.shinh.org/p.rb?Sign+of+permutations) | [3748 bytes](sign-of-permutations.mal) | 3748 | [Assembly](sign-of-permutations.chasm) |
| [Similarity Expansion](http://golf.shinh.org/p.rb?Similarity+Expansion) | [937 bytes](similarity-expansion.mal) | 937 | [Assembly](similarity-expansion.chasm) |
| [Simple Hexagony](http://golf.shinh.org/p.rb?Simple+Hexagony) | [3025 bytes](simple-hexagony.mal) | 3025 | [Assembly](simple-hexagony.chasm) |
| [simple language](http://golf.shinh.org/p.rb?simple+language) | [98 bytes](simple-language.mal) | 98 | [Assembly](simple-language.chasm) |
| [simple math](http://golf.shinh.org/p.rb?simple+math) | [846 bytes](simple-math.mal) | 846 | [Assembly](simple-math.chasm) |
| [Simple Math](http://golf.shinh.org/p.rb?Simple+Math) | [2352 bytes](simple-math-1373.mal) | 2352 | [Assembly](simple-math-1373.chasm) |
| [simple octagon tesselation](http://golf.shinh.org/p.rb?simple+octagon+tesselation) | [4817 bytes](simple-octagon-tesselation.mal) | 4817 | [Assembly](simple-octagon-tesselation.chasm) |
| [Simple Preprocessor](http://golf.shinh.org/p.rb?Simple+Preprocessor) | [2904 bytes](simple-preprocessor.mal) | 2904 | [Assembly](simple-preprocessor.chasm) |
| [simple rainbow](http://golf.shinh.org/p.rb?simple+rainbow) | [2961 bytes](simple-rainbow.mal) | 2961 | [Assembly](simple-rainbow.chasm) |
| [simple spiral](http://golf.shinh.org/p.rb?simple+spiral) | [77 bytes](simple-spiral.mal) | 77 | [Assembly](simple-spiral.chasm) |
| [simple swizzle problem](http://golf.shinh.org/p.rb?simple+swizzle+problem) | [193 bytes](simple-swizzle-problem.mal) | 193 | [Assembly](simple-swizzle-problem.chasm) |
| [Simple table of divisors](http://golf.shinh.org/p.rb?Simple+table+of+divisors) | [5675 bytes](simple-table-of-divisors.mal) | 5675 | [Assembly](simple-table-of-divisors.chasm) |
| [Simultaneous Equations FIXXED](http://golf.shinh.org/p.rb?Simultaneous+Equations+FIXXED) | [630 bytes](simultaneous-equations-fixxed.mal) | 630 | [Assembly](simultaneous-equations-fixxed.chasm) |
| [Sisyphus Sequence](http://golf.shinh.org/p.rb?Sisyphus+Sequence) | [1447 bytes](sisyphus-sequence.mal) | 1447 | [Assembly](sisyphus-sequence.chasm) |
| [Six or more](http://golf.shinh.org/p.rb?Six+or+more) | [5142 bytes](six-or-more.mal) | 5142 | [Assembly](six-or-more.chasm) |
| [six seven sequence](http://golf.shinh.org/p.rb?six+seven+sequence) | [12592 bytes](six-seven-sequence.mal) | 12592 | [Assembly](six-seven-sequence.chasm) |
| [Skip triangular numbers](http://golf.shinh.org/p.rb?Skip+triangular+numbers) | [1247 bytes](skip-triangular-numbers.mal) | 1247 | [Assembly](skip-triangular-numbers.chasm) |
| [slope lines](http://golf.shinh.org/p.rb?slope+lines) | [10588 bytes](slope-lines.mal) | 10588 | [Assembly](slope-lines.chasm) |
| [Small Change](http://golf.shinh.org/p.rb?Small+Change) | [1370 bytes](small-change.mal) | 1370 | [Assembly](small-change.chasm) |
| [Small Harshad numbers](http://golf.shinh.org/p.rb?Small+Harshad+numbers) | [442 bytes](small-harshad-numbers.mal) | 442 | [Assembly](small-harshad-numbers.chasm) |
| [Small kaprekar numbers](http://golf.shinh.org/p.rb?Small+kaprekar+numbers) | [1356 bytes](small-kaprekar-numbers.mal) | 1356 | [Assembly](small-kaprekar-numbers.chasm) |
| [Small kaprekar numbers 2](http://golf.shinh.org/p.rb?Small+kaprekar+numbers+2) | [447 bytes](small-kaprekar-numbers-2.mal) | 447 | [Assembly](small-kaprekar-numbers-2.chasm) |
| [Small nivens](http://golf.shinh.org/p.rb?Small+nivens) | [442 bytes](small-nivens.mal) | 442 | [Assembly](small-nivens.chasm) |
| [Smaller kaprekar number](http://golf.shinh.org/p.rb?Smaller+kaprekar+number) | [447 bytes](smaller-kaprekar-number.mal) | 447 | [Assembly](smaller-kaprekar-number.chasm) |
| [SMB3 15 bit LFSR](http://golf.shinh.org/p.rb?SMB3+15+bit+LFSR) | [2730 bytes](smb3-15-bit-lfsr.mal) | 2730 | [Assembly](smb3-15-bit-lfsr.chasm) |
| [SMETANA](http://golf.shinh.org/p.rb?SMETANA) | [868 bytes](smetana.mal) | 868 | [Assembly](smetana.chasm) |
| [Smiley face](http://golf.shinh.org/p.rb?Smiley+face) | [3309 bytes](smiley-face.mal) | 3309 | [Assembly](smiley-face.chasm) |
| [SMRPG Level Up Bonus](http://golf.shinh.org/p.rb?SMRPG+Level+Up+Bonus) | [9131 bytes](smrpg-level-up-bonus.mal) | 9131 | [Assembly](smrpg-level-up-bonus.chasm) |
| [Snake](http://golf.shinh.org/p.rb?Snake) | [346 bytes](snake.mal) | 346 | [Assembly](snake.chasm) |
| [Snake fixed](http://golf.shinh.org/p.rb?Snake+fixed) | [423 bytes](snake-fixed.mal) | 423 | [Assembly](snake-fixed.chasm) |
| [sndige](http://golf.shinh.org/p.rb?sndige) | [32 bytes](sndige.mal) | 32 | [Assembly](sndige.chasm) |
| [snidge triangle edition](http://golf.shinh.org/p.rb?snidge+triangle+edition) | [689 bytes](snidge-triangle-edition.mal) | 689 | [Assembly](snidge-triangle-edition.chasm) |
| [Snowfall](http://golf.shinh.org/p.rb?Snowfall) | [5558 bytes](snowfall.mal) | 5558 | [Assembly](snowfall.chasm) |
| [Sokoban](http://golf.shinh.org/p.rb?Sokoban) | [1437 bytes](sokoban.mal) | 1437 | [Assembly](sokoban.chasm) |
| [Solar Leap Years](http://golf.shinh.org/p.rb?Solar+Leap+Years) | [11532 bytes](solar-leap-years.mal) | 11532 | [Assembly](solar-leap-years.chasm) |
| [solve](http://golf.shinh.org/p.rb?solve+) | [89 bytes](solve.mal) | 89 | [Assembly](solve.chasm) |
| [Soroban Fixed](http://golf.shinh.org/p.rb?Soroban+Fixed) | [7739 bytes](soroban-fixed.mal) | 7739 | [Assembly](soroban-fixed.chasm) |
| [sort](http://golf.shinh.org/p.rb?sort) | [618 bytes](sort.mal) | 618 | [Assembly](sort.chasm) |
| [sort by first occurrence](http://golf.shinh.org/p.rb?sort+by+first+occurrence) | [2642 bytes](sort-by-first-occurrence.mal) | 2642 | [Assembly](sort-by-first-occurrence.chasm) |
| [sort numbers](http://golf.shinh.org/p.rb?sort+numbers) | [237 bytes](sort-numbers.mal) | 237 | [Assembly](sort-numbers.chasm) |
| [sort permutations](http://golf.shinh.org/p.rb?sort+permutations) | [818 bytes](sort-permutations.mal) | 818 | [Assembly](sort-permutations.chasm) |
| [sort sequence](http://golf.shinh.org/p.rb?sort+sequence) | [1589 bytes](sort-sequence.mal) | 1589 | [Assembly](sort-sequence.chasm) |
| [Sort Suffixes](http://golf.shinh.org/p.rb?Sort+Suffixes) | [15694 bytes](sort-suffixes.mal) | 15694 | [Assembly](sort-suffixes.chasm) |
| [Space Index](http://golf.shinh.org/p.rb?Space+Index) | [8324 bytes](space-index.mal) | 8324 | [Assembly](space-index.chasm) |
| [Sphenic Numbers](http://golf.shinh.org/p.rb?Sphenic+Numbers) | [1793 bytes](sphenic-numbers.mal) | 1793 | [Assembly](sphenic-numbers.chasm) |
| [Split into multiples of 7](http://golf.shinh.org/p.rb?Split+into+multiples+of+7) | [8478 bytes](split-into-multiples-of-7.mal) | 8478 | [Assembly](split-into-multiples-of-7.chasm) |
| [Spoken Numbers](http://golf.shinh.org/p.rb?Spoken+Numbers) | [17441 bytes](spoken-numbers.mal) | 17441 | [Assembly](spoken-numbers.chasm) |
| [spreadsheet](http://golf.shinh.org/p.rb?spreadsheet) | [6463 bytes](spreadsheet.mal) | 6463 | [Assembly](spreadsheet.chasm) |
| [SQR](http://golf.shinh.org/p.rb?SQR) | [984 bytes](sqr.mal) | 984 | [Assembly](sqr.chasm) |
| [Square a snowflake](http://golf.shinh.org/p.rb?Square+a+snowflake) | [11214 bytes](square-a-snowflake.mal) | 11214 | [Assembly](square-a-snowflake.chasm) |
| [Square Ice](http://golf.shinh.org/p.rb?Square+Ice) | [6243 bytes](square-ice.mal) | 6243 | [Assembly](square-ice.chasm) |
| [Square root of 1 in mod 1e300](http://golf.shinh.org/p.rb?Square+root+of+1+in+mod+1e300) | [3576 bytes](square-root-of-1-in-mod-1e300.mal) | 3576 | [Assembly](square-root-of-1-in-mod-1e300.chasm) |
| [Squares All The Way Down](http://golf.shinh.org/p.rb?Squares+All+The+Way+Down) | [1497 bytes](squares-all-the-way-down.mal) | 1497 | [Assembly](squares-all-the-way-down.chasm) |
| [Squares Fixed](http://golf.shinh.org/p.rb?Squares+Fixed) | [4248 bytes](squares-fixed.mal) | 4248 | [Assembly](squares-fixed.chasm) |
| [Squares Round 2](http://golf.shinh.org/p.rb?Squares+Round+2) | [7886 bytes](squares-round-2.mal) | 7886 | [Assembly](squares-round-2.chasm) |
| [Squares Round 3](http://golf.shinh.org/p.rb?Squares+Round+3) | [9353 bytes](squares-round-3.mal) | 9353 | [Assembly](squares-round-3.chasm) |
| [squeeze](http://golf.shinh.org/p.rb?squeeze) | [1108 bytes](squeeze.mal) | 1108 | [Assembly](squeeze.chasm) |
| [squeeze FIXED](http://golf.shinh.org/p.rb?squeeze+FIXED) | [1051 bytes](squeeze-fixed.mal) | 1051 | [Assembly](squeeze-fixed.chasm) |
| [stable partition](http://golf.shinh.org/p.rb?stable+partition) | [1398 bytes](stable-partition.mal) | 1398 | [Assembly](stable-partition.chasm) |
| [Stalin Sort](http://golf.shinh.org/p.rb?Stalin+Sort) | [126 bytes](stalin-sort.mal) | 126 | [Assembly](stalin-sort.chasm) |
| [Stalin Sort 2](http://golf.shinh.org/p.rb?Stalin+Sort+2) | [592 bytes](stalin-sort-2.mal) | 592 | [Assembly](stalin-sort-2.chasm) |
| [Starburst](http://golf.shinh.org/p.rb?Starburst) | [9979 bytes](starburst.mal) | 9979 | [Assembly](starburst.chasm) |
| [Stars and Bars](http://golf.shinh.org/p.rb?Stars+and+Bars) | [14572 bytes](stars-and-bars.mal) | 14572 | [Assembly](stars-and-bars.chasm) |
| [Stepping Space Removal](http://golf.shinh.org/p.rb?Stepping+Space+Removal) | [12196 bytes](stepping-space-removal.mal) | 12196 | [Assembly](stepping-space-removal.chasm) |
| [Steps line](http://golf.shinh.org/p.rb?Steps+line) | [3768 bytes](steps-line.mal) | 3768 | [Assembly](steps-line.chasm) |
| [Steps line FIXED](http://golf.shinh.org/p.rb?Steps+line+FIXED) | [3952 bytes](steps-line-fixed.mal) | 3952 | [Assembly](steps-line-fixed.chasm) |
| [Steps to Miles](http://golf.shinh.org/p.rb?Steps+to+Miles) | [1983 bytes](steps-to-miles.mal) | 1983 | [Assembly](steps-to-miles.chasm) |
| [Stern lines](http://golf.shinh.org/p.rb?Stern+lines) | [13359 bytes](stern-original.mal) | 13359 | [Assembly](stern-original.chasm) |
| [Stern lines FIXED](http://golf.shinh.org/p.rb?Stern+lines+FIXED) | [9674 bytes](stern.mal) | 9674 | [Assembly](stern.chasm) |
| [Stirling Numbers](http://golf.shinh.org/p.rb?Stirling+Numbers) | [1022 bytes](stirling-numbers.mal) | 1022 | [Assembly](stirling-numbers.chasm) |
| [stop](http://golf.shinh.org/p.rb?stop) | [5510 bytes](stop.mal) | 5510 | [Assembly](stop.chasm) |
| [Stop at anomalous data](http://golf.shinh.org/p.rb?Stop+at+anomalous+data) | [167 bytes](stop-at-anomalous-data.mal) | 167 | [Assembly](stop-at-anomalous-data.chasm) |
| [Stop five after nonzero](http://golf.shinh.org/p.rb?Stop+five+after+nonzero) | [817 bytes](stop-five-after-nonzero.mal) | 817 | [Assembly](stop-five-after-nonzero.chasm) |
| [Stop on nonzero](http://golf.shinh.org/p.rb?Stop+on+nonzero) | [259 bytes](stop-on-nonzero.mal) | 259 | [Assembly](stop-on-nonzero.chasm) |
| [straight line floodfill](http://golf.shinh.org/p.rb?straight+line+floodfill) | [2490 bytes](straight-line-floodfill.mal) | 2490 | [Assembly](straight-line-floodfill.chasm) |
| [straight line floodfill SIMPLIFIED](http://golf.shinh.org/p.rb?straight+line+floodfill+SIMPLIFIED) | [2508 bytes](straight-line-floodfill-simplified.mal) | 2508 | [Assembly](straight-line-floodfill-simplified.chasm) |
| [stratum](http://golf.shinh.org/p.rb?stratum) | [5224 bytes](stratum.mal) | 5224 | [Assembly](stratum.chasm) |
| [strbonacci FIXED](http://golf.shinh.org/p.rb?strbonacci+FIXED) | [5446 bytes](strbonacci-fixed.mal) | 5446 | [Assembly](strbonacci-fixed.chasm) |
| [strike nth char](http://golf.shinh.org/p.rb?strike+nth+char) | [3053 bytes](strike-nth-char.mal) | 3053 | [Assembly](strike-nth-char.chasm) |
| [strikethrough_H_H_H_H_H_H_H_H_H_H_H_H_Hbackspace converter FIXED](http://golf.shinh.org/p.rb?strikethrough_H_H_H_H_H_H_H_H_H_H_H_H_Hbackspace+converter+FIXED) | [16331 bytes](strikethrough-backspace-converter-fixed.mal) | 16331 | [Assembly](strikethrough-backspace-converter-fixed.chasm) |
| [String Halving](http://golf.shinh.org/p.rb?String+Halving) | [14973 bytes](string-halving.mal) | 14973 | [Assembly](string-halving.chasm) |
| [String in String in String](http://golf.shinh.org/p.rb?String+in+String+in+String) | [1085 bytes](string-in-string-in-string.mal) | 1085 | [Assembly](string-in-string-in-string.chasm) |
| [Stringify index](http://golf.shinh.org/p.rb?Stringify+index) | [6596 bytes](stringify-index.mal) | 6596 | [Assembly](stringify-index.chasm) |
| [Strings in Strings](http://golf.shinh.org/p.rb?Strings+in+Strings) | [1158 bytes](strings-in-strings.mal) | 1158 | [Assembly](strings-in-strings.chasm) |
| [Stringy Pingy](http://golf.shinh.org/p.rb?Stringy+Pingy) | [578 bytes](stringy-pingy.mal) | 578 | [Assembly](stringy-pingy.chasm) |
| [Suanpan abacus](http://golf.shinh.org/p.rb?Suanpan+abacus) | [5794 bytes](suanpan-abacus.mal) | 5794 | [Assembly](suanpan-abacus.chasm) |
| [Subfactorial FIXED](http://golf.shinh.org/p.rb?Subfactorial+FIXED) | [6651 bytes](subfactorial-fixed.mal) | 6651 | [Assembly](subfactorial-fixed.chasm) |
| [Substract from a Googol](http://golf.shinh.org/p.rb?Substract+from+a+Googol) | [602 bytes](substract-from-a-googol.mal) | 602 | [Assembly](substract-from-a-googol.chasm) |
| [sudoku](http://golf.shinh.org/p.rb?sudoku) | [2513 bytes](sudoku.mal) | 2513 | [Assembly](sudoku.chasm) |
| [Sudoku solver](http://golf.shinh.org/p.rb?Sudoku+solver) | [15929 bytes](sudoku-solver.mal) | 15929 | [Assembly](sudoku-solver.chasm) |
| [sum input](http://golf.shinh.org/p.rb?sum+input) | [110 bytes](sum-input.mal) | 110 | [Assembly](sum-input.chasm) |
| [sum numbers](http://golf.shinh.org/p.rb?sum+numbers) | [97 bytes](sum-numbers-1673.mal) | 97 | [Assembly](sum-numbers-1673.chasm) |
| [Sum of Divisors for OCaml Golf Competition](http://golf.shinh.org/p.rb?Sum+of+Divisors+for+OCaml+Golf+Competition) | [7540 bytes](sum-of-divisors-for-ocaml-golf-competition.mal) | 7540 | [Assembly](sum-of-divisors-for-ocaml-golf-competition.chasm) |
| [sum of numbers](http://golf.shinh.org/p.rb?sum+of+numbers) | [101 bytes](sum-of-numbers.mal) | 101 | [Assembly](sum-of-numbers.chasm) |
| [sum of square numbers](http://golf.shinh.org/p.rb?sum+of+square+numbers) | [5927 bytes](sum-of-square-numbers.mal) | 5927 | [Assembly](sum-of-square-numbers.chasm) |
| [sum of subsequences](http://golf.shinh.org/p.rb?sum+of+subsequences) | [2868 bytes](sum-of-subsequences.mal) | 2868 | [Assembly](sum-of-subsequences.chasm) |
| [sum of two cubes](http://golf.shinh.org/p.rb?sum+of+two+cubes) | [816 bytes](sum-of-two-cubes.mal) | 816 | [Assembly](sum-of-two-cubes.chasm) |
| [Sum the deltas](http://golf.shinh.org/p.rb?Sum+the+deltas) | [362 bytes](sum-the-deltas.mal) | 362 | [Assembly](sum-the-deltas.chasm) |
| [SumCount](http://golf.shinh.org/p.rb?SumCount) | [138 bytes](sumcount.mal) | 138 | [Assembly](sumcount.chasm) |
| [Sumo Record By Day](http://golf.shinh.org/p.rb?Sumo+Record+By+Day) | [3911 bytes](sumo-record-by-day.mal) | 3911 | [Assembly](sumo-record-by-day.chasm) |
| [swab](http://golf.shinh.org/p.rb?swab) | [6897 bytes](swab.mal) | 6897 | [Assembly](swab.chasm) |
| [swap adjacent bits](http://golf.shinh.org/p.rb?swap+adjacent+bits) | [1594 bytes](swap-adjacent-bits.mal) | 1594 | [Assembly](swap-adjacent-bits.chasm) |
| [swap lowest two](http://golf.shinh.org/p.rb?swap+lowest+two) | [10862 bytes](swap-lowest-two.mal) | 10862 | [Assembly](swap-lowest-two.chasm) |
| [Swap The Characters](http://golf.shinh.org/p.rb?Swap+The+Characters) | [3475 bytes](swap-the-characters.mal) | 3475 | [Assembly](swap-the-characters.chasm) |
| [Swapped Pair Naturals](http://golf.shinh.org/p.rb?Swapped+Pair+Naturals) | [1468 bytes](swapped-pairs.mal) | 1468 | [Assembly](swapped-pairs.chasm) |
| [Swoosh](http://golf.shinh.org/p.rb?Swoosh) | [1222 bytes](swoosh.mal) | 1222 | [Assembly](swoosh.chasm) |
| [Symmetric matrix](http://golf.shinh.org/p.rb?Symmetric+matrix) | [2091 bytes](symmetric-matrix.mal) | 2091 | [Assembly](symmetric-matrix.chasm) |
| [Syracuse](http://golf.shinh.org/p.rb?Syracuse) | [5292 bytes](syracuse.mal) | 5292 | [Assembly](syracuse.chasm) |
| [tails](http://golf.shinh.org/p.rb?tails) | [3393 bytes](tails.mal) | 3393 | [Assembly](tails.chasm) |
| [Tak z _FIXED_](http://golf.shinh.org/p.rb?Tak+z+_FIXED_) | [6096 bytes](tak-z-fixed.mal) | 6096 | [Assembly](tak-z-fixed.chasm) |
| [takuzu puzzle](http://golf.shinh.org/p.rb?takuzu+puzzle) | [4767 bytes](takuzu-puzzle.mal) | 4767 | [Assembly](takuzu-puzzle.chasm) |
| [Telephone Keypad Letter Mapping](http://golf.shinh.org/p.rb?Telephone+Keypad+Letter+Mapping) | [660 bytes](telephone-keypad-letter-mapping.mal) | 660 | [Assembly](telephone-keypad-letter-mapping.chasm) |
| [Telephone Keypad Letter Mapping Fixed](http://golf.shinh.org/p.rb?Telephone+Keypad+Letter+Mapping+Fixed) | [660 bytes](telephone-keypad-letter-mapping.mal) | 660 | [Assembly](telephone-keypad-letter-mapping.chasm) |
| [Ten Count](http://golf.shinh.org/p.rb?Ten+Count) | [1119 bytes](ten-count.mal) | 1119 | [Assembly](ten-count.chasm) |
| [tenpai](http://golf.shinh.org/p.rb?tenpai) | [2126 bytes](tenpai.mal) | 2126 | [Assembly](tenpai.chasm) |
| [terminal colours](http://golf.shinh.org/p.rb?terminal+colours) | [13555 bytes](terminal-colours.mal) | 13555 | [Assembly](terminal-colours.chasm) |
| [tes rotnac](http://golf.shinh.org/p.rb?tes+rotnac) | [709 bytes](tes-rotnac.mal) | 709 | [Assembly](tes-rotnac.chasm) |
| [test](http://golf.shinh.org/p.rb?test) | [9 bytes](test.mal) | 9 | [Assembly](test.chasm) |
| [Test_prometeo](http://golf.shinh.org/p.rb?Test_prometeo) | [86 bytes](test-prometeo.mal) | 86 | [Assembly](test-prometeo.chasm) |
| [testing 23](http://golf.shinh.org/p.rb?testing+23) | [90 bytes](testing-23.mal) | 90 | [Assembly](testing-23.chasm) |
| [Tetration Mod](http://golf.shinh.org/p.rb?Tetration+Mod) | [8869 bytes](tetration-mod.mal) | 8869 | [Assembly](tetration-mod.chasm) |
| [Tetris](http://golf.shinh.org/p.rb?Tetris) | [1030 bytes](tetris.mal) | 1030 | [Assembly](tetris.chasm) |
| [TeX catcode](http://golf.shinh.org/p.rb?TeX+catcode) | [3597 bytes](tex-catcode.mal) | 3597 | [Assembly](tex-catcode.chasm) |
| [TeX counters](http://golf.shinh.org/p.rb?TeX+counters) | [406 bytes](tex-counters.mal) | 406 | [Assembly](tex-counters.chasm) |
| [Text cubes](http://golf.shinh.org/p.rb?Text+cubes) | [16169 bytes](text-cubes.mal) | 16169 | [Assembly](text-cubes.chasm) |
| [Th zn f pythn](http://golf.shinh.org/p.rb?Th+zn+f+pythn) | [2960 bytes](th-zn-f-pythn.mal) | 2960 | [Assembly](th-zn-f-pythn.chasm) |
| [thats a lot of active problems](http://golf.shinh.org/p.rb?thats+a+lot+of+active+problems) | [145 bytes](thats-a-lot-of-active-problems.mal) | 145 | [Assembly](thats-a-lot-of-active-problems.chasm) |
| [The B Programming Language](http://golf.shinh.org/p.rb?The+B+Programming+Language) | [2896 bytes](the-b-programming-language.mal) | 2896 | [Assembly](the-b-programming-language.chasm) |
| [The Eight Billion Names of God](http://golf.shinh.org/p.rb?The+Eight+Billion+Names+of+God) | [1613 bytes](the-eight-billion-names-of-god.mal) | 1613 | [Assembly](the-eight-billion-names-of-god.chasm) |
| [The Golden Ratio](http://golf.shinh.org/p.rb?The+Golden+Ratio) | [2046 bytes](golden-ratio.mal) | 2046 | [Assembly](golden-ratio.chasm) |
| [the langs of code dot golf](http://golf.shinh.org/p.rb?the+langs+of+code+dot+golf) | [1530 bytes](the-langs-of-code-dot-golf.mal) | 1530 | [Assembly](the-langs-of-code-dot-golf.chasm) |
| [The list digit](http://golf.shinh.org/p.rb?The+list+digit) | [5295 bytes](the-list-digit.mal) | 5295 | [Assembly](the-list-digit.chasm) |
| [The Nth power of X](http://golf.shinh.org/p.rb?The+Nth+power+of+X) | [43 bytes](the-nth-power-of-x.mal) | 43 | [Assembly](the-nth-power-of-x.chasm) |
| [the remains of qwerty](http://golf.shinh.org/p.rb?the+remains+of+qwerty) | [181 bytes](the-remains-of-qwerty.mal) | 181 | [Assembly](the-remains-of-qwerty.chasm) |
| [the same ArrayA as ArrayB](http://golf.shinh.org/p.rb?the+same+ArrayA+as+ArrayB) | [935 bytes](the-same-arraya-as-arrayb.mal) | 935 | [Assembly](the-same-arraya-as-arrayb.chasm) |
| [The same birthday](http://golf.shinh.org/p.rb?The+same+birthday) | [8900 bytes](the-same-birthday.mal) | 8900 | [Assembly](the-same-birthday.chasm) |
| [The tower of hanoi](http://golf.shinh.org/p.rb?The+tower+of+hanoi) | [8146 bytes](the-tower-of-hanoi.mal) | 8146 | [Assembly](the-tower-of-hanoi.chasm) |
| [The Worst Error Correction Method](http://golf.shinh.org/p.rb?The+Worst+Error+Correction+Method) | [205 bytes](the-worst-error-correction-method.mal) | 205 | [Assembly](the-worst-error-correction-method.chasm) |
| [TheoWrrst Error Cttreccioneret od](http://golf.shinh.org/p.rb?TheoWrrst+Error+Cttreccioneret+od) | [455 bytes](theowrrst-error-cttreccioneret-od.mal) | 455 | [Assembly](theowrrst-error-cttreccioneret-od.chasm) |
| [this problem was written by chat gpt](http://golf.shinh.org/p.rb?this+problem+was+written+by+chat+gpt) | [10824 bytes](this-problem-was-written-by-chat-gpt.mal) | 10824 | [Assembly](this-problem-was-written-by-chat-gpt.chasm) |
| [this string literal is really really really annoying to print in python](http://golf.shinh.org/p.rb?this+string+literal+is+really+really+really+annoying+to+print+in+python) | [240 bytes](string-literal.mal) | 240 | [Assembly](string-literal.chasm) |
| [Three Iterations to Reach the Digital Root](http://golf.shinh.org/p.rb?Three+Iterations+to+Reach+the+Digital+Root) | [822 bytes](three-iterations-to-reach-the-digital-root.mal) | 822 | [Assembly](three-iterations-to-reach-the-digital-root.chasm) |
| [three piece puzzle](http://golf.shinh.org/p.rb?three+piece+puzzle) | [2013 bytes](three-piece-puzzle.mal) | 2013 | [Assembly](three-piece-puzzle.chasm) |
| [three times x plus one](http://golf.shinh.org/p.rb?three+times+x+plus+one) | [7 bytes](three-times-x-plus-one.mal) | 7 | [Assembly](three-times-x-plus-one.chasm) · **Tie** |
| [Thue morse constant](http://golf.shinh.org/p.rb?Thue+morse+constant) | [4509 bytes](thue-morse.mal) | 4509 | [Assembly](thue-morse.chasm) |
| [Thue morse sequence](http://golf.shinh.org/p.rb?Thue+morse+sequence) | [10523 bytes](thue-morse-sequence.mal) | 10523 | [Assembly](thue-morse-sequence.chasm) |
| [thue_morse newline separated](http://golf.shinh.org/p.rb?thue_morse+newline+separated) | [4578 bytes](thue-morse-newline-separated.mal) | 4578 | [Assembly](thue-morse-newline-separated.chasm) |
| [thue_morse sans separator](http://golf.shinh.org/p.rb?thue_morse+sans+separator) | [3609 bytes](thue-morse-sans-separator.mal) | 3609 | [Assembly](thue-morse-sans-separator.chasm) |
| [Tic Tac Toe](http://golf.shinh.org/p.rb?Tic+Tac+Toe) | [1572 bytes](tic-tac-toe.mal) | 1572 | [Assembly](tic-tac-toe.chasm) |
| [tic tac toe](http://golf.shinh.org/p.rb?tic+tac+toe) | [544 bytes](tic-tac-toe-722.mal) | 544 | [Assembly](tic-tac-toe-722.chasm) |
| [tic tac toe winner](http://golf.shinh.org/p.rb?tic+tac+toe+winner) | [2417 bytes](tic-tac-toe-winner.mal) | 2417 | [Assembly](tic-tac-toe-winner.chasm) |
| [Time Arithmetic](http://golf.shinh.org/p.rb?Time+Arithmetic) | [5334 bytes](time-arithmetic.mal) | 5334 | [Assembly](time-arithmetic.chasm) |
| [Time wave sequence of Terrance McKenna](http://golf.shinh.org/p.rb?Time+wave+sequence+of+Terrance+McKenna) | [989 bytes](time-wave-sequence-of-terrance-mckenna.mal) | 989 | [Assembly](time-wave-sequence-of-terrance-mckenna.chasm) |
| [Timeout](http://golf.shinh.org/p.rb?Timeout) | [21 bytes](timeout.mal) | 21 | [Assembly](timeout.chasm) |
| [Tinder sequence](http://golf.shinh.org/p.rb?Tinder+sequence) | [412 bytes](tinder-sequence.mal) | 412 | [Assembly](tinder-sequence.chasm) |
| [toggleCASE](http://golf.shinh.org/p.rb?toggleCASE) | [1634 bytes](togglecase.mal) | 1634 | [Assembly](togglecase.chasm) |
| [toki pona numbers](http://golf.shinh.org/p.rb?toki+pona+numbers) | [1408 bytes](toki-pona-numbers.mal) | 1408 | [Assembly](toki-pona-numbers.chasm) |
| [Tongue Twisters](http://golf.shinh.org/p.rb?Tongue+Twisters) | [2611 bytes](tongue-twisters.mal) | 2611 | [Assembly](tongue-twisters.chasm) |
| [Top 50](http://golf.shinh.org/p.rb?Top+50) | [2601 bytes](top-50.mal) | 2601 | [Assembly](top-50.chasm) |
| [Topological Sorting](http://golf.shinh.org/p.rb?Topological+Sorting) | [1620 bytes](topological-sorting.mal) | 1620 | [Assembly](topological-sorting.chasm) |
| [Total Time Worked](http://golf.shinh.org/p.rb?Total+Time+Worked) | [1648 bytes](total-time-worked.mal) | 1648 | [Assembly](total-time-worked.chasm) |
| [Total Time Worked Corrected](http://golf.shinh.org/p.rb?Total+Time+Worked+Corrected) | [1630 bytes](total-time-worked-corrected.mal) | 1630 | [Assembly](total-time-worked-corrected.chasm) |
| [totient function](http://golf.shinh.org/p.rb?totient+function) | [7539 bytes](totient-function.mal) | 7539 | [Assembly](totient-function.chasm) |
| [Tower of Hanoi](http://golf.shinh.org/p.rb?Tower+of+Hanoi) | [1716 bytes](tower-of-hanoi.mal) | 1716 | [Assembly](tower-of-hanoi.chasm) |
| [trail](http://golf.shinh.org/p.rb?trail) | [2495 bytes](trail.mal) | 2495 | [Assembly](trail.chasm) |
| [Translate American to Canadian](http://golf.shinh.org/p.rb?Translate+American+to+Canadian) | [1006 bytes](translate-american-to-canadian.mal) | 1006 | [Assembly](translate-american-to-canadian.chasm) |
| [Transpose](http://golf.shinh.org/p.rb?Transpose) | [593 bytes](transpose-109.mal) | 593 | [Assembly](transpose-109.chasm) |
| [Triangle](http://golf.shinh.org/p.rb?Triangle) | [8599 bytes](triangle-n.mal) | 8599 | [Assembly](triangle-n.chasm) |
| [Triangle ASCII art](http://golf.shinh.org/p.rb?Triangle+ASCII+art) | [8602 bytes](triangle-art.mal) | 8602 | [Assembly](triangle-art.chasm) |
| [Triangle Inequality](http://golf.shinh.org/p.rb?Triangle+Inequality) | [4895 bytes](triangle-inequality.mal) | 4895 | [Assembly](triangle-inequality.chasm) |
| [Triangular Text](http://golf.shinh.org/p.rb?Triangular+Text) | [2013 bytes](triangular-text.mal) | 2013 | [Assembly](triangular-text.chasm) |
| [Tribonacci Sequence](http://golf.shinh.org/p.rb?Tribonacci+Sequence) | [698 bytes](tribonacci-sequence.mal) | 698 | [Assembly](tribonacci-sequence.chasm) |
| [trimming](http://golf.shinh.org/p.rb?trimming) | [1068 bytes](trimming.mal) | 1068 | [Assembly](trimming.chasm) |
| [trivial encoder](http://golf.shinh.org/p.rb?trivial+encoder) | [3622 bytes](trivial-encoder.mal) | 3622 | [Assembly](trivial-encoder.chasm) |
| [Truth Machine](http://golf.shinh.org/p.rb?Truth+Machine) | [10131 bytes](truth-machine.mal) | 10131 | [Assembly](truth-machine.chasm) |
| [ttp](http://golf.shinh.org/p.rb?ttp) | [10305 bytes](ttp.mal) | 10305 | [Assembly](ttp.chasm) |
| [ttp2](http://golf.shinh.org/p.rb?ttp2) | [9921 bytes](ttp2.mal) | 9921 | [Assembly](ttp2.chasm) |
| [Turing Machine](http://golf.shinh.org/p.rb?Turing+Machine) | [2121 bytes](turing-machine.mal) | 2121 | [Assembly](turing-machine.chasm) |
| [Turn a 1d array into a 5d array](http://golf.shinh.org/p.rb?Turn+a+1d+array+into+a+5d+array) | [142 bytes](turn-a-1d-array-into-a-5d-array.mal) | 142 | [Assembly](turn-a-1d-array-into-a-5d-array.chasm) |
| [Tutorial](http://golf.shinh.org/p.rb?Tutorial) | [6320 bytes](tutorial.mal) | 6320 | [Assembly](tutorial.chasm) |
| [Twelve](http://golf.shinh.org/p.rb?Twelve) | [1390 bytes](twelve.mal) | 1390 | [Assembly](twelve.chasm) |
| [Twelve Days of Christmas](http://golf.shinh.org/p.rb?Twelve+Days+of+Christmas) | [12652 bytes](twelve-days-of-christmas.mal) | 12652 | [Assembly](twelve-days-of-christmas.chasm) |
| [Twin primes](http://golf.shinh.org/p.rb?Twin+primes) | [2518 bytes](twin-primes.mal) | 2518 | [Assembly](twin-primes.chasm) |
| [Two alphabets One substitution Slashes programs Halting problem](http://golf.shinh.org/p.rb?Two+alphabets+One+substitution+Slashes+programs+Halting+problem) | [4483 bytes](two-alphabets-one-substitution-slashes-programs-haltin.mal) | 4483 | [Assembly](two-alphabets-one-substitution-slashes-programs-haltin.chasm) |
| [Two coins](http://golf.shinh.org/p.rb?Two+coins) | [5287 bytes](two-coins.mal) | 5287 | [Assembly](two-coins.chasm) |
| [Two Dice of A sides](http://golf.shinh.org/p.rb?Two+Dice+of+A+sides) | [4447 bytes](two-dice-of-a-sides.mal) | 4447 | [Assembly](two-dice-of-a-sides.chasm) |
| [Two Helloworld](http://golf.shinh.org/p.rb?Two+Helloworld) | [7925 bytes](two-helloworld.mal) | 7925 | [Assembly](two-helloworld.chasm) |
| [two kinds of digit](http://golf.shinh.org/p.rb?two+kinds+of+digit) | [17841 bytes](two-kinds-of-digit.mal) | 17841 | [Assembly](two-kinds-of-digit.chasm) |
| [two weeks per column calendar](http://golf.shinh.org/p.rb?two+weeks+per+column+calendar) | [1525 bytes](two-weeks-per-column-calendar.mal) | 1525 | [Assembly](two-weeks-per-column-calendar.chasm) |
| [Underload interpreter](http://golf.shinh.org/p.rb?Underload+interpreter) | [342 bytes](underload-interpreter.mal) | 342 | [Assembly](underload-interpreter.chasm) |
| [uniq chars](http://golf.shinh.org/p.rb?uniq+chars) | [5375 bytes](uniq-chars.mal) | 5375 | [Assembly](uniq-chars.chasm) |
| [uniq chars divide](http://golf.shinh.org/p.rb?uniq+chars+divide) | [14925 bytes](uniq-chars-divide.mal) | 14925 | [Assembly](uniq-chars-divide.chasm) |
| [uniq words](http://golf.shinh.org/p.rb?uniq+words) | [4041 bytes](uniq-words.mal) | 4041 | [Assembly](uniq-words.chasm) |
| [Unsighned int Max](http://golf.shinh.org/p.rb?Unsighned+int+Max) | [50 bytes](unsighned-int-max.mal) | 50 | [Assembly](unsighned-int-max.chasm) |
| [Up and Down](http://golf.shinh.org/p.rb?Up+and+Down) | [3647 bytes](up-and-down.mal) | 3647 | [Assembly](up-and-down.chasm) |
| [Updown numbers](http://golf.shinh.org/p.rb?Updown+numbers) | [1018 bytes](updown-numbers.mal) | 1018 | [Assembly](updown-numbers.chasm) |
| [UPPERCASE](http://golf.shinh.org/p.rb?UPPERCASE) | [356 bytes](uppercase-980.mal) | 356 | [Assembly](uppercase-980.chasm) |
| [uppercase the 17th letter](http://golf.shinh.org/p.rb?uppercase+the+17th+letter) | [4076 bytes](uppercase-the-17th-letter.mal) | 4076 | [Assembly](uppercase-the-17th-letter.chasm) |
| [Uppercase the string](http://golf.shinh.org/p.rb?Uppercase+the+string) | [671 bytes](uppercase-the-string.mal) | 671 | [Assembly](uppercase-the-string.chasm) |
| [uudecode](http://golf.shinh.org/p.rb?uudecode) | [14443 bytes](uudecode.mal) | 14443 | [Assembly](uudecode.chasm) |
| [uwu](http://golf.shinh.org/p.rb?uwu) | [338 bytes](uwu.mal) | 338 | [Assembly](uwu.chasm) |
| [uwu 2](http://golf.shinh.org/p.rb?uwu+2) | [366 bytes](uwu-2.mal) | 366 | [Assembly](uwu-2.chasm) |
| [UwU encoder](http://golf.shinh.org/p.rb?UwU+encoder) | [440 bytes](uwu-encoder.mal) | 440 | [Assembly](uwu-encoder.chasm) |
| [v](http://golf.shinh.org/p.rb?v) | [6 bytes](v.mal) | 6 | [Assembly](v.chasm) · **Minimum** |
| [Value](http://golf.shinh.org/p.rb?Value) | [1079 bytes](value.mal) | 1079 | [Assembly](value.chasm) |
| [vanishing alphabet](http://golf.shinh.org/p.rb?vanishing+alphabet) | [3810 bytes](vanishing.mal) | 3810 | [Assembly](vanishing.chasm) |
| [variables](http://golf.shinh.org/p.rb?variables) | [2750 bytes](variables.mal) | 2750 | [Assembly](variables.chasm) |
| [variables fixed](http://golf.shinh.org/p.rb?variables+fixed) | [2712 bytes](variables-fixed.mal) | 2712 | [Assembly](variables-fixed.chasm) |
| [Vertical Indent](http://golf.shinh.org/p.rb?Vertical+Indent) | [8055 bytes](vertical-indent.mal) | 8055 | [Assembly](vertical-indent.chasm) |
| [Vertical writing](http://golf.shinh.org/p.rb?Vertical+writing) | [559 bytes](vertical-writing.mal) | 559 | [Assembly](vertical-writing.chasm) |
| [Very small number](http://golf.shinh.org/p.rb?Very+small+number) | [83 bytes](very-small-number.mal) | 83 | [Assembly](very-small-number.chasm) |
| [VIDE DICEQVE](http://golf.shinh.org/p.rb?VIDE+DICEQVE) | [1928 bytes](vide-diceqve.mal) | 1928 | [Assembly](vide-diceqve.chasm) |
| [visual Euclidean algorithm](http://golf.shinh.org/p.rb?visual+Euclidean+algorithm) | [3625 bytes](visual-euclidean-algorithm.mal) | 3625 | [Assembly](visual-euclidean-algorithm.chasm) |
| [vo we  l   spa    ci     ng](http://golf.shinh.org/p.rb?vo+we++l+++spa++++ci+++++ng) | [450 bytes](vo-we-l-spa-ci-ng.mal) | 450 | [Assembly](vo-we-l-spa-ci-ng.chasm) |
| [Vowel Heavy](http://golf.shinh.org/p.rb?Vowel+Heavy) | [1739 bytes](vowel-heavy.mal) | 1739 | [Assembly](vowel-heavy.chasm) |
| [vowel match](http://golf.shinh.org/p.rb?vowel+match) | [3608 bytes](vowel-match.mal) | 3608 | [Assembly](vowel-match.chasm) |
| [W Operator](http://golf.shinh.org/p.rb?W+Operator) | [1680 bytes](w-operator.mal) | 1680 | [Assembly](w-operator.chasm) |
| [wan nyan counter](http://golf.shinh.org/p.rb?wan+nyan+counter) | [7591 bytes](wan-nyan-counter.mal) | 7591 | [Assembly](wan-nyan-counter.chasm) |
| [wat](http://golf.shinh.org/p.rb?wat) | [19 bytes](wat.mal) | 19 | [Assembly](wat.chasm) · [Weights](wat.cost) · **Minimum** |
| [wave line](http://golf.shinh.org/p.rb?wave+line) | [4712 bytes](wave-line.mal) | 4712 | [Assembly](wave-line.chasm) |
| [weekday names](http://golf.shinh.org/p.rb?weekday+names) | [322 bytes](weekday-names.mal) | 322 | [Assembly](weekday-names.chasm) |
| [What have I got in my  POCKET](http://golf.shinh.org/p.rb?What+have+I+got+in+my++POCKET) | [628 bytes](what-have-i-got-in-my-pocket.mal) | 628 | [Assembly](what-have-i-got-in-my-pocket.chasm) |
| [What sound does a duck and a chicken make](http://golf.shinh.org/p.rb?What+sound+does+a+duck+and+a+chicken+make) | [1077 bytes](what-sound-does-a-duck-and-a-chicken-make.mal) | 1077 | [Assembly](what-sound-does-a-duck-and-a-chicken-make.chasm) |
| [What sound does a duck make](http://golf.shinh.org/p.rb?What+sound+does+a+duck+make) | [1045 bytes](quack.mal) | 1045 | [Assembly](quack.chasm) |
| [where is max](http://golf.shinh.org/p.rb?where+is+max) | [698 bytes](where-is-max.mal) | 698 | [Assembly](where-is-max.chasm) |
| [Where Is Waldo](http://golf.shinh.org/p.rb?Where+Is+Waldo) | [2270 bytes](where-is-waldo.mal) | 2270 | [Assembly](where-is-waldo.chasm) |
| [Whitespaceless Hello world](http://golf.shinh.org/p.rb?Whitespaceless+Hello+world) | [64 bytes](greeting.mal) | 64 | [Assembly](greeting.chasm) |
| [whos the best golfer](http://golf.shinh.org/p.rb?whos+the+best+golfer) | [432 bytes](whos-the-best-golfer.mal) | 432 | [Assembly](whos-the-best-golfer.chasm) |
| [Wide Periodic Table](http://golf.shinh.org/p.rb?Wide+Periodic+Table) | [8313 bytes](wide-periodic-table.mal) | 8313 | [Assembly](wide-periodic-table.chasm) |
| [windows shortnames](http://golf.shinh.org/p.rb?windows+shortnames) | [10928 bytes](windows-shortnames.mal) | 10928 | [Assembly](windows-shortnames.chasm) |
| [Winged Edge](http://golf.shinh.org/p.rb?Winged+Edge) | [1886 bytes](winged-edge.mal) | 1886 | [Assembly](winged-edge.chasm) |
| [Winged Edge 2](http://golf.shinh.org/p.rb?Winged+Edge+2) | [1916 bytes](winged-edge-2.mal) | 1916 | [Assembly](winged-edge-2.chasm) |
| [Wonderful Multisets](http://golf.shinh.org/p.rb?Wonderful+Multisets) | [8641 bytes](wonderful-multisets.mal) | 8641 | [Assembly](wonderful-multisets.chasm) |
| [Woodchucks](http://golf.shinh.org/p.rb?Woodchucks) | [184 bytes](woodchucks.mal) | 184 | [Assembly](woodchucks.chasm) |
| [word block](http://golf.shinh.org/p.rb?word+block) | [4468 bytes](word-block.mal) | 4468 | [Assembly](word-block.chasm) |
| [Word frequency count FIXED](http://golf.shinh.org/p.rb?Word+frequency+count+FIXED) | [11059 bytes](word-frequency-count-fixed.mal) | 11059 | [Assembly](word-frequency-count-fixed.chasm) |
| [word triangles](http://golf.shinh.org/p.rb?word+triangles) | [4550 bytes](word-triangles.mal) | 4550 | [Assembly](word-triangles.chasm) |
| [worst problem 2](http://golf.shinh.org/p.rb?worst+problem+2) | [43 bytes](worst-problem-2.mal) | 43 | [Assembly](worst-problem-2.chasm) |
| [worst problem 3](http://golf.shinh.org/p.rb?worst+problem+3) | [124 bytes](worst-problem-3.mal) | 124 | [Assembly](worst-problem-3.chasm) |
| [Wow](http://golf.shinh.org/p.rb?Wow) | [4098 bytes](wow.mal) | 4098 | [Assembly](wow.chasm) |
| [Wrap Words FIXED](http://golf.shinh.org/p.rb?Wrap+Words+FIXED) | [9719 bytes](wrap-words-fixed.mal) | 9719 | [Assembly](wrap-words-fixed.chasm) |
| [X](http://golf.shinh.org/p.rb?X) | [2076 bytes](x.mal) | 2076 | [Assembly](x.chasm) |
| [xnor](http://golf.shinh.org/p.rb?xnor) | [1411 bytes](xnor.mal) | 1411 | [Assembly](xnor.chasm) |
| [xnor 2 electric boogaloo](http://golf.shinh.org/p.rb?xnor+2+electric+boogaloo) | [2221 bytes](xnor-2-electric-boogaloo.mal) | 2221 | [Assembly](xnor-2-electric-boogaloo.chasm) |
| [XOR Exponents](http://golf.shinh.org/p.rb?XOR+Exponents) | [2616 bytes](xor-exponents.mal) | 2616 | [Assembly](xor-exponents.chasm) |
| [XYZ](http://golf.shinh.org/p.rb?XYZ) | [1750 bytes](xyz.mal) | 1750 | [Assembly](xyz.chasm) |
| [XYZ _Revised_](http://golf.shinh.org/p.rb?XYZ+_Revised_) | [1704 bytes](xyz-revised.mal) | 1704 | [Assembly](xyz-revised.chasm) |
| [Y](http://golf.shinh.org/p.rb?Y) | [8030 bytes](y.mal) | 8030 | [Assembly](y.chasm) |
| [Yandere Dev Parity Checker](http://golf.shinh.org/p.rb?Yandere+Dev+Parity+Checker) | [10103 bytes](yandere-dev-parity-checker.mal) | 10103 | [Assembly](yandere-dev-parity-checker.chasm) |
| [Yes](http://golf.shinh.org/p.rb?Yes) | [971 bytes](yes.mal) | 971 | [Assembly](yes.chasm) |
| [yesno](http://golf.shinh.org/p.rb?yesno) | [1121 bytes](yesno.mal) | 1121 | [Assembly](yesno.chasm) |
| [Yet Another Roman Numeral Problem](http://golf.shinh.org/p.rb?Yet+Another+Roman+Numeral+Problem) | [951 bytes](yet-another-roman-numeral-problem.mal) | 951 | [Assembly](yet-another-roman-numeral-problem.chasm) |
| [Yet Another Roman Numeral Problem FIXED](http://golf.shinh.org/p.rb?Yet+Another+Roman+Numeral+Problem+FIXED) | [961 bytes](yet-another-roman-numeral-problem-fixed.mal) | 961 | [Assembly](yet-another-roman-numeral-problem-fixed.chasm) |
| [Z](http://golf.shinh.org/p.rb?Z) | [726 bytes](z.mal) | 726 | [Assembly](z.chasm) |
| [zero lines](http://golf.shinh.org/p.rb?zero+lines) | [3699 bytes](zero-lines.mal) | 3699 | [Assembly](zero-lines.chasm) |
| [Zigzag](http://golf.shinh.org/p.rb?Zigzag) | [2624 bytes](zigzag-307.mal) | 2624 | [Assembly](zigzag-307.chasm) |
| [zottffssentettffssen](http://golf.shinh.org/p.rb?zottffssentettffssen) | [205 bytes](zottffssentettffssen.mal) | 205 | [Assembly](zottffssentettffssen.chasm) |
| [ZunDokoKiyoshi](http://golf.shinh.org/p.rb?ZunDokoKiyoshi) | [2462 bytes](zundokokiyoshi.mal) | 2462 | [Assembly](zundokokiyoshi.chasm) |

**Stern lines** ends 22 terms earlier than **Stern lines FIXED** in the published samples. The two programs follow their respective samples. [Stern lines FIXED](stern.chasm) computes adjacent terms by integer division. Its [schedule](stern.cost) uses the startup layout and sampled control flow of a shortened derivative of [owob’s program](http://golf.shinh.org/reveal.rb?Stern+lines+FIXED/owob_1797419698&mal). Credit for the Malbolge algorithm and layout goes to owob. The assembler searches for instructions and checks all 2,909 output bytes against the assembly during the loop search.

Three challenges ask for no output but show literal text in their samples. **Nothing** copies the nine input bytes `*NOTHING*`. **Print Nothing** prints the four characters `\x00` and **Print nothing 2** prints `*NOTHING*`.

## Machine rules

A program needs two or more legal source instructions. Executed instructions and cells used for translation must be graphic ASCII, including the destination of a jump. Finite tasks must halt normally under reference I/O. **Timeout** requires the program to keep running for three seconds. Its 21-byte loop uses no I/O. After 17 setup instructions the complete machine state repeats every 408 steps. The length bounds use the published inputs and allow trailing ASCII whitespace and NULs.

Except for the two programs already at the two-cell limit, each byte minimum follows from excluding every shorter legal source on at least one required input. The search covers all 64 choices for the last two instructions, including programs that jump, reuse instructions or read the initialized tail. The five-byte **Print parenthases** prints `{`. None of the 4,672 legal two- to four-instruction programs does so and halts under these rules. For **Print HhX**, the program emits exactly `HhX`. The sample’s final space is ignored. For **0_5 broken keyboard**, the 15-byte lower bound applies only to length. The weighted score of 14.015 has no such proof.

For **wat**, the 19-byte bound treats the letter ban as case insensitive. The source also avoids `119`, `97`, `116` and `10`. Both 18-byte programs listed on the site contain the digit pair `10`.

**How many langs** prints `9` in six bytes. None of the 37,440 legal programs of two through five instructions prints that sample and halts under these rules.

The six-byte **v** prints the requested character and halts. The five-byte entry checked would translate a non-graphic value. **nop** and **Print Nothing 3** both halt immediately in two bytes. Their one-byte competitors lack the second seed cell.

**three times x plus one** follows the published example, which maps `!` to `!C`. The written recurrence gives `!d`. The seven-byte result and its lower bound apply to the example.

## Build

Run from the root of chasm-golf with chasm in a sibling checkout. A listing with `.input` declares permitted combinations of input bytes. Some listings put the byte used for dispatch first, then declare the preceding input. The build script supplies the target, weights and formatting for each entry.

```sh
make -C ../chasm chasm
python3 build.py --check -j 4 shinh
python3 build.py shinh/not.chasm
```

For entries with a matching `.cost` file, the build passes it to chasm. For example, use `../chasm/chasm -golf=shinh/bye-1452.cost -t mb -o out shinh/bye-1452.chasm`. The timing constraints come from earlier solutions. The assembler computes the output from the listing and searches for legal instructions. It never uses the checked-in executable as input.

Use the input on the linked problem page. Convert CRLF to LF before running, as the [judge](https://github.com/shinh/ags/blob/cfd7751b5afc44109c1fea4cd6728cbcd6794079/fe/fcgi/handler.rb#L502-L514) does. Byte positions in listings start at one after this conversion. Leave standard input empty for pages with no input. A leading `read x eof eof` permits EOF when constructing constants. The NOT gate uses one bounded input. **Triangle**, **Triangle ASCII art** and **Sum the numbers** select a published example by the first byte. **Generalized FizzBuzz** uses the first two bytes. **Double Elements** and **12 days of christmas** use bytes from their specific inputs. Sample selectors and fixed replies cover the published tests only.

[Hello transposable world](transpose.chasm) adds a separate [formatting step](transpose.py). It fills unused cells and mirrors a permuted copy of the greeting in a square. Both copies must have legal instruction residues. A different suffix can change memory initialization, so the finished image is tested again. Keep spaces intact and upload as a file.

```sh
../chasm/chasm -golf -t mb -o out shinh/transpose.chasm
python3 shinh/transpose.py out.mb >out.mal
cmp out.mal shinh/transpose.mal
```

For **Inverse Quine**, the [weights](inverse.cost) guide the assembler towards a layout with enough unused operands. The [build script](../build.py) places missing printable characters only in cells the program never fetches or reads. It also adds the six ASCII whitespace characters. All 126 bytes count. The 28 bytes printed are exactly the complement in ASCII. Preserve the binary file when uploading.

```sh
python3 build.py --check shinh/inverse.mal
```
