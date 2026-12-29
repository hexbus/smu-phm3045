# What can you CALL from SMU?

I found 45 names in the cartridge. If you're writing a lesson, start with these three.

| What I wanted to do | What I used |
|---|---|
| Get my edited program ready | `CALL SLIP` at the TI BASIC prompt, once before `RUN`. It moves the program down one byte and fixes up the addresses. |
| Save it at a breakpoint | `CALL PCHECK(F$)` at the prompt. It saves the program, variables and place to resume, then starts it again. |
| Go to another lesson | `CALL CHAIN(F$)` in the program. It replaces the running program with the one named in `F$`. |

[Try those three calls on the starter disk](README.md#make-your-own-lesson). You can see why the variables matter. The battery voltage is set **before** the breakpoint. When the student loads the lesson, it's already there.

## Putting something on the screen

Here's a handy one from [my menu](examples/MAIN.bas). Pick the row and column, then give it a string.

```basic
120 R=8
130 C=7
140 T$="MY FIRST SMU LESSON"
150 BREAK 160
160 CALL CLEAR
170 CALL @AT(R,C,T$)
```

Line 170 puts the title at row 8, column 7. Use variables for the arguments. Write the `@` just as you see it here. When you save with `PCHECK`, SMU changes that character in the call name to the byte its GROM expects.

| Call | Where I saw it work |
|---|---|
| `CALL CLEAR` | Same spelling as TI BASIC. I watched the TI go to the SMU routine at `>684A`. |
| `CALL @AT(R,C,T$)` | Writes the title in my example. Rows and columns start at 1. |
| `CALL @VDRPUT(R,V)` | Writes value V to video register R. The original menu uses register 1 to hide the screen while it loads. |
| `CALL @LOAD(D$,L,A,ZERO)` | Reads L bytes into video memory at A. The two extra bytes at the start of the file are a tag. The SMU logo uses zero. |
| `CALL @GSUB(G)` | Calls GPL at address G. The menu uses it to restore the character set. |

[Follow the original menu](README.md) · [Look up a GROM address](../research/directory.csv)

## What else did TI put in there?

I used the cartridge and pages 2–9 of the preliminary *BASIC Support Library User's Guide* to sort these out. I haven't tried every argument. Put `CALL` before each name.

### Files and programs

| Name | What it does |
|---|---|
| `CHECK(F$)` | Saves an ordinary BASIC checkpoint. I used this one on BASIC Support. |
| `@SAVE` | The code suggests `(Name$,Length,Address,Tag)`. It uses the two bytes before the block for the tag. The printed source gives a different order. I haven’t tried this one. |
| `COPY` | Reads a saved program, waits for a key and writes a copy. |
| `@EXIT` | Leaves BASIC. |

### Moving things around

Read `V` as video memory, `C` as CPU memory and `G` as GROM. For example, `CALL @G2V(L,S,D)` copies L bytes from GROM address S to video address D.

| Name | What it does |
|---|---|
| `@G2V` and `@G2C` | Copy from GROM to video or CPU memory. |
| `@V2V` and `@V2C` | Copy from video memory to video or CPU memory. |
| `@C2V` and `@C2C` | Copy from CPU memory to video or CPU memory. |
| `@LOC(V,A)` | Put the address of V in A. |
| `@VADD(Length,Delta,Address)` | Add a number to each byte in a stretch of video memory. |
| `@VAND(L,A,B)` and `@VOR(L,A,B)` | Combine two blocks of video memory with AND or OR. The result goes in the second block. |

### Bits and numbers

| Name | What it does |
|---|---|
| `@ON(V,B)`, `@OFF(V,B)`, `@TEST(V,B,R)` | Set, clear or read bit B in variable V. `@TEST` puts the answer in R. |
| `@VON`, `@VOFF`, `@VTEST` | Do the same thing at an address in video memory. |
| `@PUTB(A(I),B)` and `@GETB(B,A(I))` | Pack eight byte values into one variable or unpack them. |
| `@PUTW(A(I),B)` and `@GETW(B,A(I))` | Do the same with four 16-bit words. |
| `@MEM(A)` | Tell you how much space BASIC has left. |
| `@MAXI(A)` and `@MINI(A)` | Put the largest positive or most negative number in A. |
| `@EPS(A)` and `@BIGI(A)` | Get the smallest positive number or the largest integer before BASIC starts skipping whole numbers. |

### Sound, speech and hardware

| Name | What it does |
|---|---|
| `@PLABK(A)` and `@PLAY(A)` | Save sound data after a `CALL SOUND` and play a sound table. |
| `SAY` and `SPGET` | Speak or retrieve speech data. Neither appears in the course listings. |
| `@CRIN(A,B,D)` and `@CROUT(A,B,D)` | Read or write B bits at CRU address A. D holds the data. |
| `@CEX` and `@CEXP` | `@CEX(R0,R1,R2)` runs TMS9900 code from a 48-byte block copied from video address `>07D0`. I haven’t checked all the arguments for `@CEXP`. |

## Which calls are peculiar to SMU?

Of those 45 names, only `SLIP` and `PCHECK` are missing from the working 4K BASIC Support Module's list of callable names. The two cartridges handle the `@` in a call differently, too. SMU stores it as `>80`. BASIC Support uses the usual `>40`.

[Inside SLIP and PCHECK](../research/README.md#inside-slip-and-pcheck) · [Compare with BASIC Support](../basic-support/README.md)
