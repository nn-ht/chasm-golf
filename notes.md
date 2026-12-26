# Program notes

Return to the [challenge index](README.md#challenges).

## Generate an increment function

The [generator](63391/63391.chasm) prints a K projection. It copies eleven ASCII columns and appends `+`. Supply a right-justified decimal integer with leading spaces, no leading zeros and a minus sign for negative numbers. The field fits every signed 32-bit integer. For example, `printf '%11d' -123` supplies the input. In [oK](https://github.com/JohnEarnest/ok), `(-123+)[130]` gives 7.

The same 29 bytes run on Malbolge and Unshackled. The last two source bytes seed the memory used to construct the plus sign. Dis uses a separate 47-byte layout. Run `../chasm/chasm -golf -t all 63391/63391.chasm` to build all three.

To generate JavaScript instead, place the arrow function prefix before the eleven reads and writes. The first variant prints `L=>L+` and accepts the same input. The second prints `r=>r` and requires an explicit sign, as in `printf '%+11d' 3`. They assemble to 56 and 50 Malbolge bytes respectively.

```sh
{
    printf 'out 76\nout 61\nout 62\nout 76\nout 43\n'
    echo "copy n 11"
    echo halt
} > arrow.chasm
{
    printf 'out 114\nout 61\nout 62\nout 114\n'
    echo "copy n 11"
    echo halt
} > signed.chasm
../chasm/chasm -golf -t mb arrow.chasm
../chasm/chasm -golf -t mb signed.chasm
```

## Biggest Irreducible Hello World

Both [the 304-byte entry](196824/record.mb) and [the 66-byte version](196824/196824.mb) print `Hello, World!` on empty input. They use [the same assembly](196824/196824.chasm) and halt after 206 and 63 instructions respectively. The longer version matches the [304-byte score](https://codegolf.stackexchange.com/a/305327). Its [schedule](196824/record.cost) spaces the reads and places two transfers through the initial memory fill. The [padding search](196824/padding.py) reduces the number of legal subsequences by varying the cells skipped by the first jump.

Only `b` can start a successful subsequence of the longer version. The jump translates cell 98 and fetches cell 99. All shorter initializations through length 99 fail one of these checks. Taking each legal next glyph at its earliest occurrence leaves 4,073,912,956 distinct candidates. Only the complete program succeeds. Run the independent check from the repository root with a sibling chasm checkout.

```sh
cc -std=c99 -O3 -I.. 196824/check.c -o /tmp/irreducible
/tmp/irreducible <196824/record.mb
```

## Code Bowling

The [74-byte program](112827/112827.mb) scores 36 points. The [weights](112827/112827.cost) guide layout selection. The challenge score counts repeat occurrences after the first in each category, giving 74 − 4×3 − 3×2 − 5×4 = 36. Keeping only subsequences of at least two legal instructions leaves 4,322 distinct shorter programs. None solves the task.

```sh
../chasm/chasm -golf=112827/112827.cost -t mb -o out 112827/112827.chasm
cmp out.mb 112827/112827.mb
```

## DFTBA

The [assembly](10532/10532.chasm) prints `DFTBA` and halts after 17 instructions. Its operands all lie inside the assembled image. The [formatter](10532/art.py) fills the remaining strokes with legal no-ops and inserts whitespace. Every run of 94 no-ops contains all 94 graphic ASCII characters.

The [result](10532/10532.mb) occupies 80 columns and 10 rows. The dimensions contribute 25 points and the alphabet adds 94. The challenge awards 25 or 50 points for readability, giving 144 or 169 points at the judge’s discretion.

```sh
../chasm/chasm -t mb -o out 10532/10532.chasm
python3 10532/art.py out.mb art.mb
cmp art.mb 10532/10532.mb
```

## Hello ASCII World

The [158-byte program](201650/201650.mb) uses 43 distinct characters whose ASCII values sum to 2,931. The [weights](201650/201650.cost) guide the assembler. The challenge counts each character once.

The [66-byte version](55422/55422.mb) uses 50 distinct characters and scores 4,079. It reuses the [Hello, World! assembly](55422/55422.chasm) with empty standard input. The longer program never reads input.

```sh
../chasm/chasm -golf=201650/201650.cost -t mb -o out 201650/201650.chasm
cmp out.mb 201650/201650.mb
python3 -c 'print(sum(set(open("out.mb","rb").read())))'
```

## Batman and Hell0 W0rld!

Each pair of programs comes from one source listing with two sets of search weights. The challenge rules determine the final scores.

- [Batman](53549/53549.chasm) charges 1, 2 or 10 points per character. The [167-byte build](53549/53549.mb) scores `17 + 57 × 2 + 93 × 10 = 1,061`. The [157-byte build](53549/short.mb) scores `13 + 46 × 2 + 98 × 10 = 1,085`.
- [Hell0 W0rld!](194535/194535.chasm) counts every ASCII value, including repeats. The [64-byte build](194535/194535.mb) scores 4,093 and the [60-byte build](194535/short.mb) scores 4,257. Neither Malbolge file contains a newline.

## Printable characters without self-use

The 95 [listings](90517/) total 595 characters with empty standard input, so a read returns EOF immediately. Each file is shortest under the [machine rules](shinh/README.md#machine-rules). Enumerating all 2,396,736 legal images of two through seven cells with the target character excluded gave these lower bounds. One file needs four characters, 19 need five, 33 need six, 38 need seven and four need eight. The files attain all 95 bounds.

The [608-character set](https://github.com/nn-ht/chasm-golf/tree/83bb798ab69f1172a87ef6424841f0aa43d389c7/90517) avoids reads altogether. To discourage the forbidden character, give it weight 65,535 and all other characters weight one. Run from the repository root to reproduce a single entry, here ASCII 49.

```sh
awk 'BEGIN {print "sum"; for (i=33;i<=126;i++) print i==49 ? 65535 : 1}' >weights
../chasm/chasm -golf=weights -t mb -o out 90517/049.chasm
cmp out.mb 90517/049.mb
```

## Two-input gates and short loops

The [16 gate names](82938/) give the output bits for `((`, `()`, `)(` and `))`, in that order. An opening parenthesis is false, a closing parenthesis is true. Each program reads exactly two symbols and prints one ASCII digit. Each target has 16 separately assembled programs. The Malbolge and Unshackled files match byte for byte. Their shared tritwise arithmetic needs no rotation.

The [truth machine](62732/62732.chasm) declares the input range `'0'` through `'1'`. It echoes the byte, stops on zero and repeats on one. In Dis, the pointer instruction `*` doubles as the operand 42. Tritwise subtraction gives 15 or 16. Two more subtractions of 42 restore the original digit before the jump.

[Every byte in Dis](287823/) has two builds. The [42-byte program](287823/short.dis) runs with empty standard input. It reads EOF and immediately overwrites the accumulator with a rotation. Some writes also supply the next subtraction operand. The 4,406-byte output period contains all 256 byte values. The [59-byte alternative](287823/287823.dis) never reads input and repeats after 1,350 output bytes.

The [six-byte average](207258/) prints `J`. Its source has character sum 446, which gives 74 after division by six and rounding. No shorter legal image works, even with ignored whitespace counted in the average.

The [11-byte program](188005/lf.mb) prints exactly three line feeds. Positions 1, 6 and 11 are the line feeds themselves. The [assembly](188005/lf.chasm) produces the eight graphic bytes. The build below inserts the three line feeds, which count toward the score. Checking all shorter legal images and every placement of ignored whitespace ruled out lengths below 11. The [13-byte version](188005/188005.mb) prints `88(` and is shortest if the source is restricted to graphic characters. Its [weights](188005/188005.cost) select that layout.

The [cat program](62230/) checks for EOF before writing. It uses the same source as the assembler example.

## Repeated input in a pattern

[Make me an Easter egg!](116477/) takes one printable ASCII byte, with no trailing newline. The same 293 bytes run as [Unshackled](116477/116477.mu) and Malbolge. Both halt after 202 instructions. The Dis program takes 246 instructions in 340 bytes. Both modes produce these sizes. Assemble all three with `../chasm/chasm -golf -t all 116477/116477.chasm`.

The program saves the input and uses the data pointer to return to it between runs of fixed text. Applying the tritwise operation twice with EOF in the accumulator restores the saved value. The width argument below holds for all 95 printable inputs.

## Short Unshackled programs

Each program runs with empty standard input and halts. Steps include the halt instruction. Sizes include the suffix for Missing ASCII. None of these files has a final newline.

| Challenge | Assembly | Program bytes | Output bytes | Steps | Rotations |
|---|---|---:|---:|---:|---:|
| [2014 without digits](https://codegolf.stackexchange.com/q/17005) | [Source](17005/17005.chasm) | [45](17005/17005.mu) | 4 | 31 | 2 |
| [Print the missing ASCII characters](https://codegolf.stackexchange.com/q/12368) | [Source](12368/12368.chasm) | [87](12368/12368.mu) | 8 | 28 | 3 |
| [Find an illegal string](https://codegolf.stackexchange.com/q/133486) | [Source](133486/133486.chasm) | [40](133486/133486.mu) | 2 | 12 | 2 |
| [10 by 10 asterisks](https://codegolf.stackexchange.com/q/88653) | [Source](88653/88653-mu.chasm) | [239](88653/88653-mu.mu) | 110 | 167 | 12 |
| [5 Favorite Letters](https://codegolf.stackexchange.com/q/99913) | [Source](99913/99913.chasm) | [486](99913/99913.mu) | 227 | 388 | 10 |
| [In Honor of Adam West](https://codegolf.stackexchange.com/q/126223) | [Source](126223/126223.chasm) | [947](126223/126223.mu) | 606 | 849 | 25 |
| [Print this diamond](https://codegolf.stackexchange.com/q/8696) | [Source](8696/8696.chasm) | [967](8696/8696.mu) | 233 | 869 | 26 |

**2014** uses a [cost file](17005/17005.cost) that assigns each digit a weight of 65,535. The result contains no digits. The question requires numbers to be valid tokens. Decimal digits can be executable instructions in Unshackled, as the next example shows. The language has no decimal literal syntax.

**Missing ASCII** prints `#*)G'MPJ`. Its 28 instructions and generated 59-byte suffix use every other printable character exactly once. The suffix starts with one space. The interpreter ignores it, but it counts toward the score. All three rotations divide by three exactly.

**Illegal string** scores the string `()`. A legal initial instruction has residue 4, 5, 23, 39, 40, 62, 68 or 81 modulo 94. At consecutive positions starting at p the parentheses would need residues p+40 and p+42. No two allowed residues differ by 2 modulo 94. The [demonstration](133486/133486.mu) contains `)(` twice, proving both characters are individually legal. It prints `()`. A one-character answer cannot satisfy both rules.

**Output details** matter for the other four. The [Unshackled grid](88653/88653-mu.chasm) uses one permitted trailing space on row four. The [Malbolge grid](88653/88653.chasm) uses none. The five letters spell FIELD with five spaces between glyph cells. The emblem and the 17-line diamond omit the final newline. The diamond is scored in characters and uses only ASCII.

The bundled counter checked the seven outputs at initial widths 10 through 37, both with and without width growth on data access.

## Filters and polyglots

The [abc and cba program](138286/) has 14 graphic bytes and 48 whitespace bytes. The [Unshackled variant](138286/138286.mu) uses 27 graphic bytes and the same 48 whitespace bytes. Both targets ignore the whitespace suffix. Whitespace skips the graphic bytes and executes three push and output pairs, followed by its end instruction. The [Malbolge weights](138286/whitespace.cost) select the published 14-byte prefix among equally short programs. To reconstruct both files, run the following from the repository root.

```sh
../chasm/chasm -golf=138286/whitespace.cost -t mb -o out 138286/138286.chasm
../chasm/chasm -golf -t mu -o out 138286/138286.chasm
python3 - <<'PYTHON'
from pathlib import Path
bits = ''.join('SSS' + format(c, 'b') + 'LTLSS' for c in b'cba') + 'LLL'
suffix = bits.translate(str.maketrans('01STL', ' \t \t\n')).encode()
for ext in ('mb', 'mu'):
    data = Path('out.' + ext).read_bytes() + suffix
    assert data == Path('138286/138286.' + ext).read_bytes()
    Path('both.' + ext).write_bytes(data)
PYTHON
```

The [Unshackled and brainfuck variant](138286/brainfuck.mu) uses the same assembly. The [weights](138286/brainfuck.cost) favor a 50-byte image with no brainfuck commands. With empty input, Unshackled prints `abc` and halts at offset 15. The [overlay](138286/brainfuck.py) uses the gap before the operands at offsets 40–49 and appends the remaining commands. Every byte is legal at its position in Unshackled. With wrapping 8-bit cells, brainfuck prints `cba`.

```sh
../chasm/chasm -golf=138286/brainfuck.cost -t mu -o out 138286/138286.chasm
python3 138286/brainfuck.py out.mu both.mu
cmp both.mu 138286/brainfuck.mu
```

Double Speak duplicates each input byte and halts at EOF. The Dad jokes program consumes the four bytes `I'm ` before greeting the rest of the input. The [pair detector](189358/) compares consecutive bytes with `beq x y next` and rejects an unpaired byte. Supply printable ASCII without a trailing newline.

### Fixed-length integer output

Use the canonical decimal representation of a signed 32-bit integer, terminated by EOF. The [42-byte program](190133/190133.mb) reads 11 times. Missing positions yield EOF. The first instruction moves D to cell 41. After two no-ops, the first read uses cell 43. The crazy operations at data addresses 44, 47, …, 74 use alternating masks of 29542 and 76 from Malbolge’s initial memory.

For the input alphabet `-0123456789` followed by EOF, the two output alphabets are `fcbdihjTSUQ{` at odd positions and `olkmrqs]\^Z,` at even positions, counting from one. Each contains 12 different printable characters and excludes the minus sign and all digits. Invert the table for each position and discard the EOF padding to recover the input. Even −2147483648 fits in 11 positions. This proves unique, equal-length output over the full range.

The [assembly](190133/190133.chasm) applies `mix` to each input. Its [instruction stream](190133/190133.norm) is test data for the [translator](190971/190971.chasm).

### Descending letters and the silent loop

The [polyglot](196192/196192-polyglot.mu) shares its sequence of output instructions with the [Unshackled entry](196192/196192.chasm). For each lowercase letter, emit the descending sequence down to `a` followed by a line break. A space emits only the break. The program passed 98 cases each on a fixed 20-trit interpreter and on the bundled counter starting at width 20.

The [empty Dis file](59347/59347.dis) is intentional. All 59,049 cells start at zero and the instruction pointer wraps.

The [silent loop](59347/silent.mb) uses 21 bytes in both Malbolges. The final two glyphs seed a six-cell pattern. In the 10-trit machine the first six instructions take the data pointer to cell 29504. Instructions 6 through 16 write the value 16 to every other cell from 29504 to 29514. The jump at cell 18 translates cell 16 and resumes at cell 17. Once every six visits, cell 17 resets the data pointer. The complete state repeats every 408 instructions. The same [loop](59347/silent.chasm) implements [Timeout](shinh/timeout.mal).

The [NUL](13152/13152.mu) and [A](200306/200306.mb) loops use 42 bytes each. Cell 36 jumps through 30 to cell 31. Once every six trips, cell 31 resets the data pointer. Cell 33 writes once every nine trips, giving one output every 54 instructions.

For the [Whitespace polyglot](55960/), the bundled counter reads the 411 graphic bytes. External interpreters receive the complete file with all 516 whitespace bytes.

### Malbolge and 23

In the [polyglot](55960/23.mb), Malbolge runs the 371 graphic bytes from the [assembly](55960/23.chasm). The [formatter](55960/23.py) encodes a second program in 170 line lengths. The 23 program jumps over a seven-character table and reuses its entries, subtracting small differences to produce new characters.

Use [Winterberg’s 23 interpreter](https://web.archive.org/web/20070213142054/http://www.philipp-winterberg.de/software/23inte.php) in `23` mode. It reads the lines in reverse order and subtracts one from each length. Preserve all leading spaces and the final LF. Both languages print their respective sentences without a trailing newline.

## Input ranges and source counts

[Modulus summation](150563/150563.chasm) reads a positive decimal integer. A unary list stores the count, using linear space and quadratic time.

[Output the sign](103822/) reads the first character of a canonical decimal integer. A minus sign selects `-1`, zero selects `0` and any other leading digit selects `1`. The [option filter](273996/) echoes a member of the question’s explicit output list and prints nothing for other alphanumerics. That list omits `u` even though the synopsis contains it.

[Three-Three-Three!](108133/) requires at least three distinct characters in each of the source and output, with every count divisible by three. Run both targets with empty standard input.

The [nine-byte Dis program](108133/short.dis) meets the lower bound of three characters used three times each. The [weights](108133/short.cost) favor `|`, `_` and `^`. The program creates its own I/O instructions, writes 135 bytes spanning 14 values and halts after 2,831,399 instructions. The [earlier 12-byte version](108133/108133-dis.dis) writes `00 00 00 02 02 02 7b 7b 7b` in hexadecimal.

The [51-byte Unshackled program](108133/triple.mu) uses 17 distinct characters, three times each. It writes `00 00 00 23 23 23 27 27 27` in hexadecimal. The [assembly](108133/triple.chasm) specifies these bytes. The [build script](build.py) matches each unused slot to a legal character using the [weighted build](108133/triple.cost) while preserving the instructions and live data. The program halts on instruction 14.

The [previous 54-byte Unshackled program](108133/108133.mu) writes `00 00 00 21 21 21 29 29 29`. The [weights](108133/108133.cost) favor instruction positions that leave room for every source character to occur three times. The build script fills the 38 unused cells after the 16-byte image. Execution halts before the suffix and never reads it as data. The only rotation divides 123 by three exactly. The same bytes run on the reference Malbolge interpreter.

## Implement SKI combinator calculus

The [normalizer](205809/205809.chasm) reads one fully parenthesized term from standard input. Each term is `S`, `K`, `I` or `(xy)` for two terms `x` and `y`. Supply no internal whitespace. The program writes the full normal form without a trailing newline.

| Input | Output |
|---|---|
| `(((SI)I)K)` | `(KK)` |
| `((K(SS))S)` | `(SS)` |
| `((SK)K)` | `((SK)K)` |
| `((KI)(((SI)I)((SI)I)))` | `I` |
| `(((SI)I)((SI)I))` | Runs indefinitely without output |

The evaluator follows the left side of each application and stacks the arguments. `K` discards its second argument before evaluating it. `S` shares a reference to its third argument between both uses. When the second argument is `I`, both stack entries can point directly at the third argument. This lets the last example loop in constant space. An application with too few arguments keeps its head and normalizes its arguments recursively. Printing starts only when the entire result is ready.

The same source builds all three programs. Nodes and stack entries share 16,746 slots in Dis and 16,912 in Malbolge. These limits include the stack used to print the result. With `.onfull loop`, the allocator loops on exhaustion, even for a term that would otherwise terminate. If this happens during printing, the prefix already written remains. Unshackled uses a growing heap.

```sh
../chasm/chasm -golf -t all 205809/205809.chasm
printf '%s' '(((SI)I)K)' | ../chasm/tests/machine mb 205809/205809.mb
```

## Rebuilding individual programs

From the [sibling checkouts](README.md#build), use a directory, listing or output path. The script also applies the contest-specific formatting described above.

```sh
python3 build.py --check 108133 190133/190133.chasm 196824/196824.mb
```

## [Output two numbers](https://codegolf.stackexchange.com/q/242075)

[99999999](242075/99999999.mb) and [333333333](242075/333333333.mb) each use 13 bytes. They halt after writing decimal digits without a line feed. Run both with empty standard input. The second program reads EOF once to set the accumulator. The [published pair](https://codegolf.stackexchange.com/a/305067) has a provisional gap of **233,333,334**. The [first](242075/99999999.chasm) and [second](242075/333333333.chasm) listings both reach 13 bytes. The `.norm` files are test inputs for the [translator](190971/).

An [earlier entry](https://codegolf.stackexchange.com/a/242077) opened at 2 and was cracked. A program of at most the same length that prints an intermediate number reduces a pair’s score to zero. No pair is guaranteed safe.

```sh
../chasm/chasm -golf -t mb -o out 242075/99999999.chasm
../chasm/chasm -golf -t mb -o out 242075/333333333.chasm
```

## Golden ratio

[The CGCC listing](6781/6781.chasm) prints `1.61803398874989`, rounded to 15 significant figures. The separate [code.golf listing](code.golf/φ.chasm) retains the full precision required there.

## Interleaved digits of π and e

Both listings calculate π with Machin’s formula and e with a factorial series. The assembler evaluates them for each allowed input and emits a lookup. Give the [binary version](138547/binary.chasm) a one-based index from 1 to 100 as seven bits, most significant first. Use `(` for zero and `)` for one. The number of NUL bytes written is the digit. For example, index 12 gives 8.

```sh
printf '%s' '((())((' | ../chasm/tests/machine mu 138547/binary.mu | wc -c
```

The [decimal version](138547/138547.chasm) and its [program](138547/138547.mu) accept a zero-based index from 0 to 299 in decimal without leading zeros, with an optional line feed. They write one ASCII digit.

## Inventory sequence

The [CGCC listing](273438/273438.chasm) writes 250 precomputed terms with empty standard input. Each character represents one term in base 36, from `0` through `M` (22). The [code.golf listing](code.golf/inventory-sequence.chasm) writes 1,000 terms in decimal, one per line.

## Reused programs

The sizes below count the files in this repository. Earlier published answers may differ. Use ordinary `-golf` without character weights.

| Answer | Target | Bytes | Source or sample |
|---|---|---:|---|
| [Even primes](https://codegolf.stackexchange.com/a/305039) | `.mu` | 8 | [Print 2](90517/050.chasm) · [Image](90517/050.mu) |
| [Hello, World!](https://codegolf.stackexchange.com/a/305035) | `.dis` | 107 | [Greeting](55422/55422.chasm) |
| [Fixed text](https://codegolf.stackexchange.com/a/305040) | `.mb` | 522 | [Fixed text](117842/117842.chasm) |
| [Number spiral](https://codegolf.stackexchange.com/a/305036) | `.mb` | 1,401 | [Spiral](code.golf/number-spiral.chasm) |
| [Fizz Buzz](https://codegolf.stackexchange.com/a/305034) | `.mb` | 1,810 | [Fizz Buzz](code.golf/fizz-buzz.chasm) |
