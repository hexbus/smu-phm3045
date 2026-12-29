# How I got the BASIC listings back

I used my PHM 3045 dump and the two SMUDATA disks from the Barry Harmsen collection. I let the TI in JS99'er load each program, then read the line table in video memory. The convenient place to stop was GROM address `>691C`.

| If you want to know… | Look here |
|---|---|
| Which CALLs did each program use? | [Calls by program](calls.csv). These count statements. A loop only counts once. |
| What did the TI have in memory? | [BASIC records](records.csv), in the order I found them |
| Where does each cartridge routine start? | [Both GROM directories](directory.csv), starting with the link at `>600A` |
| Which files did I use? | [SMU cartridge and disks](inputs.json) and [BASIC Support files](archive.csv) |

## Reading a line

Take [Program 10](../smu/listings/CA_10.bas). Here's line 110.

```basic
110 DEF ID=((4.3-V)/R1)-VBE/R2
```

Look for `CA_10,110` in the records. The table entry at `>3B57` holds `>006E` (110) and `>1AC4`, the address of the first token. The byte just before the tokens counts them plus the zero at the end.

At `>1AC4` I found `89 49 44 BE`. That's `DEF`, I, D and the equals sign. The saved link at `>0B51` points to `>231F`. The equals sign is at `>1AC7`. I left the archived program alone.

## Inside SLIP and PCHECK

`CALL SLIP` starts at `>6580`. It makes room for one byte at the top of BASIC memory. It slides the line table and program text down one byte, then subtracts one from every statement address in the table. The two words at `>8330` and `>8332` give the first and last bytes of the table.

`CALL PCHECK` starts at `>668F`. It uses expansion RAM at `>A000` while it rearranges the table and text. That's why I used 32K expansion when I made my lessons.

Three details matter if you're reading the listings.

- The module writes `>7FFF` over the first line number. The statement survives. I gave it line 1 so it sorts first.
- It moves the `DATA` entries and sets the high bit on their line numbers and on explicit `RESTORE` targets.
- In a `CALL` name it changes the leading `@` from `>40` to `>80`.

I put those details back when I [checked the listings](../tools/README.md). The original bytes are in the records. Keep the spaces at the ends of the `REM` lines.

## About that second GROM

My file has 6K at `>6000` and 6K at `>8000`, with a 2K gap. GROM 3 has the BASIC calls, the loader and the speech routines. At `>6010` it says `812508`. I don't know what that stands for.

All 6,144 bytes of GROM 4 match the same area in *Statistics*, PHM 3014. MAME lists the same hash for both cartridges in `hash/ti99_cart.xml` and questions the SMU dump or its CRC. Those copies could have come from the same read.

I traced both menus and all ten lessons in JS99'er. The instruction at `>6906` in GROM 3 read data from GROM 4 on every load. I saw it read that GROM again when I used `CALL PCHECK` to save my Ohm's law lesson. I didn't see the TI execute any GPL instructions in GROM 4 during those tests.

### What happens if I leave GROM 4 out?

I ran each original disk twice in JS99'er, changing only the cartridge image. With GROM 4 omitted, the emulator returned zero for reads from that area. I left the chips in my cartridge alone.

| Disk | Both GROMs | GROM 3 only |
|---|---|---|
| SMUDATA1 | Menu for programs 1-5 | `* INCORRECT STATEMENT IN 150` |
| SMUDATA2 | Menu for programs 6-10 | `* BAD NAME IN 16790` |

Both disks still loaded `DSK1.MAIN`. Neither got as far as reading `DSK1.SMUDAT` for the logo. The part that caught my eye was the line number on disk 2. [That menu](../smu/listings/MAIN2.bas) ends at line 480. There is no line 16790.

That tells me the original course depends on the contents of GROM 4. It doesn't tell me whether TI intended it as copy protection.

I'd like to read `>8000` through `>97FF` again on my cartridge. The SHA-1 to compare is `abcca5a95e0d0a938af280183767384278281097`.

[SMU](../smu/README.md) · [BASIC Support](../basic-support/README.md)
