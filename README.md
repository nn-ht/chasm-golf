# chasm-golf

Dis, Malbolge and Malbolge Unshackled programs written in [chasm](https://github.com/nn-ht/chasm).

- [Code Golf Stack Exchange](#challenges) has 74 entries for 57 questions. See the [program notes](notes.md) for input formats, scoring rules and special builds.
- [Anarchy Golf](shinh/) has 1641 listings and 1642 Malbolge programs for 1661 challenges, including 30 proven byte minima under the [stated rules](shinh/#machine-rules) for the published examples.
- [code.golf](code.golf/) has 74 listings and 222 images. The assembler evaluates programs such as [FizzBuzz](code.golf/fizz-buzz.chasm) and the [dragon curve](code.golf/dragon-curve.chasm) before choosing an output layout.

## Build

Place this checkout beside `chasm/`. Rebuild all targets with Python 3 or pass directories, assembly files or image paths to select a subset.

```sh
make -C ../chasm chasm tests/machine
python3 build.py --check -j 4
python3 build.py 62732
printf 0 | ../chasm/tests/machine mu 62732/62732.mu
```

`--check` compares the assembled bytes without writing files. The [build script](build.py) selects the matching `.cost` file for contest weights or instruction scheduling and applies any padding and polyglot formatting. Keep these files with the assembly. Only the standalone image counts toward the byte total. Fixed outputs can use EOF as a constant, so supply empty input. See [interpreter compatibility](https://github.com/nn-ht/chasm#interpreter-compatibility) for I/O conventions.

## Challenges

Sizes count the program bytes only. For points challenges, the Bytes column refers to the better-scoring program. Higher scores win in Biggest Irreducible Hello World, Code Bowling and DFTBA. Where a shorter version costs more points, the Score column links it and gives its own score.

| Challenge | Target | Bytes | Score |
|---|---|---:|---:|
| ['abc' and 'cba'](https://codegolf.stackexchange.com/q/138286) | `mb+ws` | [62](138286/138286.mb) | 62 bytes |
| ['abc' and 'cba'](https://codegolf.stackexchange.com/q/138286) | `mu+ws` | [75](138286/138286.mu) | 75 bytes |
| ['abc' and 'cba'](https://codegolf.stackexchange.com/q/138286) | `mu+bf` | [166](138286/brainfuck.mu) | 166 bytes |
| [10 by 10 asterisks](https://codegolf.stackexchange.com/q/88653) | `mb` | [216](88653/88653.mb) | 216 bytes |
| [10 by 10 asterisks](https://codegolf.stackexchange.com/q/88653) | `mu` | [239](88653/88653-mu.mu) | 239 bytes |
| [2014 without digits](https://codegolf.stackexchange.com/q/17005) | `mu` | [45](17005/17005.mu) | 45 bytes |
| [5 Favorite Letters](https://codegolf.stackexchange.com/q/99913) | `mu` | [486](99913/99913.mu) | 486 bytes |
| [95 printable characters without self-use](https://codegolf.stackexchange.com/q/90517) | `mb` | [595](90517/) | 595 characters |
| [All 16 two-input logic gates](https://codegolf.stackexchange.com/q/82938) | `dis` | [1,088](82938/) | 1,088 bytes |
| [All 16 two-input logic gates](https://codegolf.stackexchange.com/q/82938) | `mb` | [738](82938/) | 738 bytes |
| [All 16 two-input logic gates](https://codegolf.stackexchange.com/q/82938) | `mu` | [738](82938/) | 738 bytes |
| [Alphabet table](https://codegolf.stackexchange.com/q/86986) | `mb` | [3,579](86986/86986.mb) | 3,579 bytes |
| [Average of your code](https://codegolf.stackexchange.com/q/207258) | `mb` | [6](207258/207258.mb) | 6 bytes |
| [Biggest Irreducible Hello World](https://codegolf.stackexchange.com/q/196824) | `mb` | [304](196824/record.mb) | [304 bytes](notes.md#biggest-irreducible-hello-world) · [66 bytes](196824/196824.mb) |
| [Code Bowling](https://codegolf.stackexchange.com/q/112827) | `mb` | [74](112827/112827.mb) | 36 points |
| [Dad jokes are fun](https://codegolf.stackexchange.com/q/185872) | `mb` | [11,723](185872/185872.mb) | 11,723 bytes |
| [Descending letters](https://codegolf.stackexchange.com/q/196192) | `mu` | [43,912](196192/196192.mu) | 43,912 bytes |
| [Descending letters](https://codegolf.stackexchange.com/q/196192) | `mu+mb20` | [43,912](196192/196192-polyglot.mu) | 43,912 bytes |
| [DFTBA](https://codegolf.stackexchange.com/q/10532) | `mb` | [793](10532/10532.mb) | [144 or 169 points](notes.md#dftba) |
| [Division by zero](https://codegolf.stackexchange.com/q/191101) | `mu` | [47,940](191101/191101.mu) | 47,940 bytes |
| [Double Speak](https://codegolf.stackexchange.com/q/188988) | `mb` | [6,459](188988/188988.mb) | 6,459 bytes |
| [Every byte in Dis](https://codegolf.stackexchange.com/q/287823) | `dis` | [42](287823/short.dis) | 42 bytes |
| [Find an illegal string](https://codegolf.stackexchange.com/q/133486) | `mu` | [40](133486/133486.mu) | 2 characters |
| [Generate an increment function](https://codegolf.stackexchange.com/q/63391) | `mb` | [29](63391/63391.mb) | 29 bytes |
| [Generate an increment function](https://codegolf.stackexchange.com/q/63391) | `mu` | [29](63391/63391.mu) | 29 bytes |
| [Golden ratio](https://codegolf.stackexchange.com/q/6781) | `mb` | [79](6781/6781.mb) | 79 bytes |
| [Hare Krishna](https://codegolf.stackexchange.com/q/117842) | `mb` | [452](117842/117842.mb) | 452 bytes |
| [Hell0 W0rld!](https://codegolf.stackexchange.com/q/194535) | `mb` | [64](194535/194535.mb) | 4,093 points · [60 bytes](194535/short.mb) for 4,257 points |
| [Hello ASCII World](https://codegolf.stackexchange.com/q/201650) | `mb` | [158](201650/201650.mb) | 2,931 points · [66 bytes](55422/55422.mb) for 4,079 points |
| [Hello, World!](https://codegolf.stackexchange.com/q/55422) | `dis` | [107](55422/55422.dis) | 107 bytes |
| [Hello, World!](https://codegolf.stackexchange.com/q/55422) | `mb` | [66](55422/55422.mb) | 66 bytes |
| [Hexadecimal counter](https://codegolf.stackexchange.com/q/53001) | `mb` | [570](53001/53001.mb) | 570 bytes |
| [Holy Hole In A Donut, Batman!](https://codegolf.stackexchange.com/q/53549) | `mb` | [167](53549/53549.mb) | 1,061 points · [157 bytes](53549/short.mb) for 1,085 points |
| [I'm not the language you're looking for!](https://codegolf.stackexchange.com/q/55960) | `mb+23` | [2,943](55960/23.mb) | [2,943 bytes](notes.md#malbolge-and-23) |
| [I'm not the language you're looking for!](https://codegolf.stackexchange.com/q/55960) | `mb+ws` | [927](55960/55960.mb) | 927 bytes |
| [Identity matrix](https://codegolf.stackexchange.com/q/70365) | `mu` | [96,164](70365/70365.mu) | 96,164 bytes |
| [Implement a Truth-Machine](https://codegolf.stackexchange.com/q/62732) | `dis` | [21](62732/62732.dis) | 21 bytes |
| [Implement a Truth-Machine](https://codegolf.stackexchange.com/q/62732) | `mb` | [66](62732/62732.mb) | 66 bytes |
| [Implement a Truth-Machine](https://codegolf.stackexchange.com/q/62732) | `mu` | [66](62732/62732.mu) | 66 bytes |
| [Implement SKI combinator calculus](https://codegolf.stackexchange.com/q/205809) | `dis` | [7,374](205809/205809.dis) | 7,374 bytes |
| [Implement SKI combinator calculus](https://codegolf.stackexchange.com/q/205809) | `mb` | [44,349](205809/205809.mb) | 44,349 bytes |
| [Implement SKI combinator calculus](https://codegolf.stackexchange.com/q/205809) | `mu` | [105,188](205809/205809.mu) | 105,188 bytes |
| [In Honor of Adam West](https://codegolf.stackexchange.com/q/126223) | `mu` | [947](126223/126223.mu) | 947 bytes |
| [Interleaved digits of π and e](https://codegolf.stackexchange.com/q/138547) | `mu` | [34,380](138547/binary.mu) | 34,380 bytes |
| [Is it an option for the ls utility specified in POSIX.1-2017?](https://codegolf.stackexchange.com/q/273996) | `dis` | [124](273996/273996.dis) | 124 bytes |
| [Is it double speak?](https://codegolf.stackexchange.com/q/189358) | `mu` | [49,120](189358/189358.mu) | 49,120 bytes |
| [Language name without using its letters](https://codegolf.stackexchange.com/q/107964) | `mb` | [53](107964/107964.mb) | 53 bytes |
| [Make me an Easter egg!](https://codegolf.stackexchange.com/q/116477) | `mu` | [293](116477/116477.mu) | 293 bytes |
| [Modulus summation](https://codegolf.stackexchange.com/q/150563) | `mu` | [126,338](150563/150563.mu) | 126,338 bytes |
| [Musical notes](https://codegolf.stackexchange.com/q/190013) | `mb` | [278](190013/190013.mb) | 278 bytes |
| [Normalized Malbolge translator](https://codegolf.stackexchange.com/q/190971) | `mu` | [104,790](190971/190971.mu) | 104,790 bytes |
| [Numbers with prime substrings](https://codegolf.stackexchange.com/q/90042) | `mb` | [852](90042/90042.mb) | 852 bytes |
| [Numbers with prime substrings](https://codegolf.stackexchange.com/q/90042) | `mu` | [1,030](90042/90042.mu) | 1,030 bytes |
| [Obfuscated Hello World](https://codegolf.stackexchange.com/q/307) | `dis` | [81](307/307.dis) | 81 bytes |
| [Output the inventory sequence](https://codegolf.stackexchange.com/q/273438) | `mb` | [1,037](273438/273438.mb) | 1,037 bytes |
| [Output the sign](https://codegolf.stackexchange.com/q/103822) | `mb` | [103](103822/103822.mb) | 103 bytes |
| [Output the sign](https://codegolf.stackexchange.com/q/103822) | `mu` | [107](103822/103822.mu) | 107 bytes |
| [Output two numbers](https://codegolf.stackexchange.com/q/242075) | `mb` | [26](242075/) | 233,333,334 gap |
| [Output with the same length always](https://codegolf.stackexchange.com/q/190133) | `mb` | [42](190133/190133.mb) | 42 bytes |
| [Output your score](https://codegolf.stackexchange.com/q/160646) | `mb` | [53](160646/160646.mb) | 53 bytes |
| [Pascal’s triangle](https://codegolf.stackexchange.com/q/3815) | `mu` | [152,000](3815/3815.mu) | 152,000 bytes |
| [Print the compass directions](https://codegolf.stackexchange.com/q/186582) | `mb` | [107](186582/186582.mb) | 107 bytes |
| [Print the last, middle and first character of your code](https://codegolf.stackexchange.com/q/188005) | `mb` | [11](188005/lf.mb) | 11 characters |
| [Print the missing ASCII characters](https://codegolf.stackexchange.com/q/12368) | `mu` | [87](12368/12368.mu) | 87 bytes |
| [Print this diamond](https://codegolf.stackexchange.com/q/8696) | `mu` | [967](8696/8696.mu) | 967 characters |
| [Run-length decoding](https://codegolf.stackexchange.com/q/12902) | `mu` | [52,545](12902/12902.mu) | 52,545 bytes |
| [Scream very loudly](https://codegolf.stackexchange.com/q/200306) | `mb` | [42](200306/200306.mb) | 42 bytes |
| [Shortest code to produce infinite output](https://codegolf.stackexchange.com/q/13152) | `mb+mu` | [42](13152/13152.mu) | 42 bytes |
| [Silent infinite loop](https://codegolf.stackexchange.com/q/59347) | `dis` | [0](59347/59347.dis) | 0 bytes |
| [Silent infinite loop](https://codegolf.stackexchange.com/q/59347) | `mb+mu` | [21](59347/silent.mb) | 21 bytes |
| [Simple cat program](https://codegolf.stackexchange.com/q/62230) | `mb` | [6,459](62230/62230.mb) | 6,459 bytes |
| [Three-Three-Three!](https://codegolf.stackexchange.com/q/108133) | `dis` | [9](108133/short.dis) | 9 bytes |
| [Three-Three-Three!](https://codegolf.stackexchange.com/q/108133) | `mu` | [51](108133/triple.mu) | 51 bytes |
| [Two-letter Scrabble words](https://codegolf.stackexchange.com/q/54604) | `mb` | [1,592](54604/54604.mb) | 1,592 bytes |

## License

Original work in this repository is distributed under the [GNU General Public License, version 3 only](LICENSE), without warranty. Challenge descriptions belong to their authors.
