**/proc** is a special filesystem in [[QNX]] which allows interaction between processes with a file metaphor.  In other words, the files in /proc are not real files on disk - they represent processes running in the operating system.  For [[shell]] users, there are a few interesting items here:
* [[/proc/ipstats]] &mdash; A file that can be [[cat]]ted or [[more]]d to see network information
* [[/proc/asound]] &mdash; Interaction with the sound driver (directory)
* [[/proc/boot]] &mdash; System boot files (directory)
* [[/proc/mount]] &mdash; Mounted filesystem information (directory)
* [[/proc/self]] &mdash; The kernel process (directory)