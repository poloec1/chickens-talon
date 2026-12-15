os: mac
mode: sleep
-
# Ends Apple dictation, wakes Talon, and removes the typed "stop listening".
stop listening:
	key(ctrl-alt-d)
	speech.enable()
	sleep(600ms)
	key(backspace:16)
