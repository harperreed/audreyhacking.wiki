Original Article: http://www.alancf.com/viewtopic.asp?id=6104

All You Need To Know To Hack the Audrey!

First: You need to download some things

CFutils (Goto The Original Article: http://www.alancf.com/viewtopic.asp?id=6104)

Infinity's Ulitmate 1 (Goto The Original Article: http://www.alancf.com/viewtopic.asp?id=6104)

You will also need:
 A 32MB CompactFlash Card(There cheap on EBay)
IT MUST BE 32MB EXACT OR IT WILL NOT WORK!!!!

A PC (With Windows)

A way of Read/Writing the CompactFlash Card on the PC

Now, Let's Hack The Audrey!

Open Windows Explorer and find out the drive letter of your CF card
IF THE DRIVE LETTER IS NOT CORRECT IT COULD ERASE YOUR DATA!!!!!!!!

Unzip CFutils to C:\cfutils

unzip Infinity's Ulitmate 1 to C:\cfutils


open a command prompt Start-->Run-->Type "CMD"-->Click OK

D: ASSUMES THAT YOUR CF CARDS DRIVE LETTER IS "D" Change D:
to be your drive letter:

[BELOW THIS WILL BE COMMANDS YOU WILL TYPE INTO THE COMMAND
PROMPT LINE BY LINE]
cd C:\cfutils
ntrw read size.cf D:

REM Wait until you see C:\CFutils>

REM REPLACE 32112640 with the number above were the cursor
is in the command prompt now


mkcf infinityultimate1.1.cf image.cf 32112640

ntrw write image.cf D:


[END OF COMMANDS]

after that is done:
If audrey is plugged in, unplug it

remove the CompactFlash Card

insert it into the CompactFlash socket at the bottom
left of the audrey(there is a snap-on cover)
plug audrey in WHILE HOLDING THE TOP(datebook) BUTTON

WARNING: Unpluging Audrey while the CompactFlash
card is in audrey will erase the CompactFlash Card!!!

Have Fun!