# SMU Circuit Analysis I (PHM 3045)

[The listings](#the-basic-listings) · [The CALLs](calls.md) · [Try it](#try-it) · [Make a lesson](#make-your-own-lesson)

I dumped my SMU Electrical Engineering Library cartridge. Then I took a look at the first course disk. Seven files. Five are lessons. `MAIN` is a 34-line TI BASIC menu. That leaves `SMUDAT`. What's in it?

## Where the SMU logo comes from

Take a look at [MAIN on disk 1](listings/MAIN1.bas).

```basic
170 A=2
180 L=8*256
185 CALL SCREEN(16)
190 D$="DSK1.SMUDAT"
200 CALL @LOAD(D$,L,A,ZERO)
210 CALL @VDRPUT(VDR,SCRON)
```

There's the title screen. Line 150 turned the display off. Line 200 loads 2,048 bytes into video memory starting at address 2. Line 210 turns the display back on.

After the logo, the menu puts the regular TI characters back.

```basic
260 CALL CLEAR
270 G=8192+28
280 CALL @GSUB(G)
```

Do the math on line 270. That's 8220, or `>201C` in hex. Line 280 calls a GPL routine in the console GROM right from TI BASIC.

## What happens when you press 1?

```basic
400 A$="DSK1.CA_"&CHR$(N)
405 CALL CLEAR
410 CALL CHAIN(A$)
```

`CALL KEY` gave us 49 for the 1 key. `CHR$(49)` gives us “1” so the filename becomes `DSK1.CA_1`. `CHAIN` loads the lesson with its variables already set and picks up where the author left off.

How do you select 10 on [disk 2](listings/MAIN2.bas)? Look at lines 430–480. After you press 1 the menu waits for the zero, sets `N` to 58 and goes back to line 410. `STR$(N-48)` gives it the two characters it needs.

## What's Statistics doing in my SMU cartridge?

When I compared my SMU dump with TI's *Statistics* cartridge (PHM 3014), all 6K of GROM 4 matched. So I tried leaving that GROM out in JS99'er.

The TI still gave me **DISKETTE PROGRAM** and read `DSK1.MAIN`. Neither disk made it to the SMU menu.

SMU appears to use the Statistics GROM as a lookup table when it saves and loads BASIC programs. Was that TI's way of copy protecting the course? **That's my theory.** I haven't found anything from TI that says why they did it.

[Here's what happened with each disk](../research/README.md#about-that-second-grom).

## The BASIC listings

| Disk 1 | Circuits | Disk 2 | Circuits |
|---|---|---|---|
| [MAIN](listings/MAIN1.bas) | Menu for 1–5 | [MAIN](listings/MAIN2.bas) | Menu for 6–10 |
| [1](listings/CA_1.bas) | 5 with resistors | [6](listings/CA_6.bas) | 3 with diodes |
| [2](listings/CA_2.bas) | 3 with resistors | [7](listings/CA_7.bas) | 2 with transistors |
| [3](listings/CA_3.bas) | 4 with resistors | [8](listings/CA_8.bas) | 1 with transistors |
| [4](listings/CA_4.bas) | 5 with diodes | [9](listings/CA_9.bas) | 1 with transistors |
| [5](listings/CA_5.bas) | 4 with diodes | [10](listings/CA_10.bas) | 1 with diodes and a transistor |

One thing surprised me. **All the `@` calls are in the menus.** I didn't find a single one in the ten lessons. [See the count for each program](../research/calls.csv).

I used line 1 for each program's first statement. SMU wrote `>7FFF` over the original number. [Here's how I put the listings back together](../research/README.md).

## Try it

I made a little [Ohm's law disk](examples/SMULESSON.dsk). In JS99'er, use the SMU cartridge, 32K expansion and a disk controller. Mount the disk in DSK1, reset, press a key and choose **DISKETTE PROGRAM**.

Press **1**. You've got 5 volts across 1,000 ohms. Try **2** and press ENTER. It'll let you try again. Type **5**, press ENTER and then press **M** for the menu.

## Make your own lesson

Let's change the battery to 9 volts. Put a **writable copy** of [LESSONSRC.dsk](examples/LESSONSRC.dsk) in DSK1. It has the [lesson](examples/OHMS.bas) and [menu](examples/MAIN.bas) ready to edit.

**1. Make the lesson.** Reset and choose **TI BASIC**. Type one line at a time. Press ENTER after each and wait for the prompt.

```text
OLD DSK1.OHMSSRC
120 V=9
CALL SLIP
RUN
```

When you see `* BREAKPOINT AT 150`, type this and press ENTER. Type `F$` just as you see it. Line 110 already set the filename.

```text
CALL PCHECK(F$)
```

The TI saves `OHMS` and starts it right away. Look for **VOLTS 9**. Leave the question unanswered.

**2. Make the menu.** Keep the same disk mounted. Reset and choose **TI BASIC** again.

```text
OLD DSK1.MENUSRC
CALL SLIP
RUN
```

At `* BREAKPOINT AT 160`, type

```text
CALL PCHECK(F$)
```

That saves `MAIN` and starts the menu.

**3. Try the new disk.** Reset with the disk still in DSK1. Choose **DISKETTE PROGRAM** this time. Press **1**. Now 5 is wrong and 9 is right. Press **M** to go back. Export the changed disk image from JS99'er to keep it.

**Want to keep the edited BASIC too?** The starter file `OHMSSRC` still says 5. To save a separate editable copy, type `SAVE DSK1.MYOHMS` just after changing line 120, before `CALL SLIP`. Use `OLD DSK1.MYOHMS` to load it later.

Use `CALL SLIP` once, after your last edit. If you need to change something afterward, start that program over with `OLD`.

[What SLIP and PCHECK do](calls.md) · [The same lesson on BASIC Support](../basic-support/README.md)
