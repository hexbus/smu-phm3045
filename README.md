# SMU - PHM 3045 - What's in the SMU cartridge?

I knew there was some TI BASIC in SMU's *Circuit Analysis I*. I didn't realize I could follow the whole course right down to the statements that draw the wires.

Here's my favorite example from [Program 1](smu/listings/CA_1.bas).

```basic
360 CALL CHAR(100,"00000000000000FF")
```

That last `FF` turns on all eight dots across the bottom of the character. Now look at line 1100.

```basic
1100 CALL HCHAR(Y-1,X+1,100,5)
```

Five copies side by side give you a wire 40 dots long. And the math?

```basic
1300 I=V/R
1310 P=V*I
```

## So what does the cartridge do?

- [Follow the menu from the SMU logo to the first lesson](smu/README.md). Both menus and all ten BASIC listings are there.
- [See what the 45 CALLs do](smu/calls.md).
- [Try my Ohm's law disk and make your own lesson](smu/README.md#try-it).

## This looked familiar

I found `SLIP` and `PCHECK` in my BASIC Support Module files too. Try either one on the working 4K version and TI BASIC says `BAD NAME`. [Here's why, and how I ran the same lesson on BASIC Support](basic-support/README.md).

[How I recovered the listings](research/README.md) · [Tools to read and check them](tools/README.md)

The original course is by Southern Methodist University and Texas Instruments. I kept the authors' and programmers' comments in the listings. Thanks to Rasmus Moustgaard for JS99'er and Ralph Benzinger for xdt99.
