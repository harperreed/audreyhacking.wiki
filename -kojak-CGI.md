**/kojak/CGI** is the location for the executable files called by the [[Voyager server|Voyager web server]].  All of the files here can be called using URLs beginning with "http://localhost/cgi-bin/".

To actually make use of these programs, a new shtml file in [[/data/XML/]].  For example, create "led.shtml" containing:
<pre>
<html><head><title>LED</title></head><body>
<!--#exec cmd="SetLEDState $QUERY_STRING" -->
</body></html>
</pre>

Then access it with the following URLs to change the LED state:

* [http://localhost/led.shtml?0] &mdash; Turn the LED off
* [http://localhost/led.shtml?1] &mdash; Blink the LED
* [http://localhost/led.shtml?2] &mdash; Turn the LED on
==Contents==

* [[/kojak/CGI/AddToXMLPath]]
* [[/kojak/CGI/AddToXMLPathAndLoad]]
* [[/kojak/CGI/GetGlobalOptions]]
* [[/kojak/CGI/GetSystemValue]]
* [[/kojak/CGI/GetURLEnabled]]
* [[/kojak/CGI/GetURLOptions]]
* [[/kojak/CGI/GetURLSuffix]]
* [[/kojak/CGI/GetXMLAttribute]]
* [[/kojak/CGI/GetXMLImageSrc]]
* [[/kojak/CGI/GetXMLListValue]]
* [[/kojak/CGI/GetXMLPCData]]
* [[/kojak/CGI/GetXMLPath]]
* [[/kojak/CGI/LoadTemplate]]
* [[/kojak/CGI/SendMessage]]
* [[/kojak/CGI/SetGlobalOptions]]
* [[/kojak/CGI/SetLEDState]]
* [[/kojak/CGI/SetURLPreferences]]
* [[/kojak/CGI/SetXMLPath]]
* [[/kojak/CGI/SetXMLPathAndLoad]]
* [[/kojak/CGI/shellex]]