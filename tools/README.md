# Checking the BASIC listings

You can [read the programs](../smu/README.md#the-basic-listings) without installing anything. I use these two Python scripts when I want to compare the listings with the [bytes I saved from the TI](../research/records.csv).

Both scripts use `xbas99.py` from xdt99. I keep `xdt99` beside this project. If yours is elsewhere, set `XDT99` to the folder containing `xbas99.py`.

From the top of this project, I use PowerShell.

```powershell
py tools/verify.py
```

That turns the BASIC back into tokens and checks each record, including its line number and the spaces at the end of a `REM`.

To go the other way, pick a new folder name.

```powershell
py tools/recover.py tmp/recovered
py tools/verify.py tmp/recovered
```

This reads the saved records and writes the twelve listings to `tmp/recovered`. It leaves the originals alone. [How I read the line table](../research/README.md)
