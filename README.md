# ANSI Log Cleaner

Remove ANSI CSI styling/cursor sequences, OSC terminal titles/hyperlinks, and nonprinting control characters from a local UTF-8 text log. Both ESC-prefixed and 8-bit C1 CSI/OSC forms are recognized. Line breaks and tabs are preserved. The source file is read only; output is written atomically to another path.

```powershell
py -3.12 .\ansi_log_cleaner.py .\colored.log .\plain.log
py -3.12 -m unittest discover -s tests -v
```

This handles common CSI and OSC sequences, not every terminal protocol extension. Malformed escapes lose the ESC control character while remaining text is kept.
