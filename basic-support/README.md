# The TI BASIC Support Module

I wondered if I could take the [menu](../smu/examples/MAIN.bas) and [Ohm's law lesson](../smu/examples/OHMS.bas) I wrote for SMU and run them on BASIC Support. I didn't have to change a line of BASIC. I did have to change what I typed at the prompt.

[Try it](#try-it) · [Make a disk](#make-your-own-lesson) · [Which version do I have?](#which-version-do-i-have)

## Why does TI BASIC say BAD NAME?

Open the working 4K file in a hex editor. There's `SLIP`, plain as day. Look at the byte right before it.

```text
SMU            04 53 4C 49 50
BASIC Support  00 53 4C 49 50
                  S  L  I  P
```

That byte tells the TI how many letters are in the name. **Zero letters.** Same thing with `PCHECK`. The two entries point to other code, so changing the lengths alone wouldn't give us the missing routines.

| What I tried | BASIC Support, 4K | SMU, PHM 3045 |
|---|---|---|
| Prepare the edited program | `RUN` | `CALL SLIP` then `RUN` |
| Save at the breakpoint | `CALL CHECK(F$)` | `CALL PCHECK(F$)` |
| Switch programs | `CALL CHAIN(F$)` | `CALL CHAIN(F$)` |
| Put up a title | `CALL @AT(R,C,T$)` | `CALL @AT(R,C,T$)` |
| Clear the screen | `CALL CLEAR` fills with `>20` | `CALL CLEAR` fills with `>80` |
| Names the TI can find | 43 | 45 |

Both directories have the same 45 slots in the same order. Even the 1,280 bytes of speech code and data from `>6B00` through `>6FFF` match. I still don't know which version came first.

[Compare the directories](../research/directory.csv) · [What the shared CALLs do](../smu/calls.md)

## Try it

I used the 4K file named `basic support module.bin` in JS99'er with 32K expansion and a disk controller. Mount [BSMLESSON.dsk](examples/BSMLESSON.dsk) in DSK1. Reset, press a key and choose **DISKETTE PROGRAM**.

Press **1**, type **5** and press ENTER. Press **M** for the menu. The title still says MY FIRST SMU LESSON. That's the same BASIC program running on both cartridges.

## Make your own lesson

Let's change the battery from 5 volts to 9. I used the [same starter disk as SMU](../smu/examples/LESSONSRC.dsk). Put a **fresh writable copy** in DSK1.

**1. Make the lesson.** Reset and choose **TI BASIC**. Press ENTER after each line and wait for the prompt.

```text
OLD DSK1.OHMSSRC
120 V=9
RUN
```

When you see `* BREAKPOINT AT 150`, type this and press ENTER. Line 110 already set `F$` to `DSK1.OHMS`.

```text
CALL CHECK(F$)
```

The TI saves the lesson and starts it right away. Look for **VOLTS 9**. Leave the question unanswered.

**2. Make the menu.** Keep the same disk mounted. Reset and choose **TI BASIC** again.

```text
OLD DSK1.MENUSRC
RUN
```

At `* BREAKPOINT AT 160`, type

```text
CALL CHECK(F$)
```

The TI saves `MAIN` and starts the menu.

**3. Try the new disk.** Reset with the same disk in DSK1. Choose **DISKETTE PROGRAM** this time. Press **1**. Now 5 is wrong and 9 is right. Press **M** to go back. Export the changed disk image from JS99'er to keep it.

To keep an editable copy too, type `SAVE DSK1.MYOHMS` just after changing line 120, before `RUN`. You can load it later with `OLD DSK1.MYOHMS`.

## Which version do I have?

The working 4K file is my best candidate for the dump of my board. `BSM.BIN` is mostly `>FF`. `bsm-8k.bin` is two copies of the working file. The reconstruction has its own doubled image. [Check the filenames and hashes](../research/archive.csv).

The printed source says **Phase 1 Final Version**, dated November 26, 1980. The assembler printed it on October 14, 1983. Neither date tells me when somebody programmed my EPROM.

The listing has disk sector calls and entries for CPU and GPL programs. My working file has the cassette and diskette menus. The preliminary user's guide actually fits my file better than the listing that came with it.

<details>
<summary>What I found in the transcription and the board photos</summary>

In the WHTech scan *BASIC Support Module Adobe 6.pdf*, see printed listing pages 1, 14 and 15 (PDF pages 11, 24 and 25).

| Item | Printed listing | 4K reconstruction |
|---|---|---|
| `PROG1` | `>667D` | `>6670` |
| `CRIN` | `>6025` | `>6026` |
| `>602C–>602E` | `52 49 4E` spells RIN | Three zeros. The transcription skipped these bytes. |

`BASICSUP.jpg` turned out to be 6K of binary data. The first link misses the next entry by one byte. Everything after `>66D3` is zero, including the area where the speech routines should be. I've kept it as an incomplete copy.

My board has a Mostek MK4802P-1 marked 8129 and a windowed Hitachi part. Jim's has an HM6116P-3 and a TI TMS2532 marked 8231. Those markings tell us about the parts. I'd need fresh EPROM reads to identify the software on each board.

</details>

[Back to SMU Circuit Analysis](../smu/README.md)
