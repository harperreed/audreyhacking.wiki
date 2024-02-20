The [[default Audrey image]] uses DHCP to configure the [[USB Ethernet]] adapter's [[IP address]] on boot.  The software used for this is the **dhcp.client** daemon.

You can manually stop and restart this daemon from the [[root shell]] with the following commands:
<pre>
slay dhcp.client io-net
io-net -ddaisy -pttcpip -p pppmgr &
sleep 4
dhcp.client &
</pre>