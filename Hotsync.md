The Audrey can synchronize with a [[Palm]] PDA.

==Deleting==
Not many people use this functionality anymore, so many simply delete this functionality.  Follow these steps:
# Delete the PalmUsers line from [[/kojak/SystemPanel.init]]
# Delete the PalmUsers, hotsync_daemon, and hotsync_manager lines from [[/config/rm-apps]]
# Remove hotsync_daemon and hotsync_manager from the single line in [[/kojak/stop]]
# Reboot
# Delete [[/kojak/PalmUsers]], [[/kojak/str/PalmUsersStrings.txt]], [[/kojak/str/hotsyncstrings.txt]], [[/kojak/hotsync_daemon]], and [[/kojak/hotsync_manager]]