os: mac
-
# Apple dictation in any app (Control-Option-D); Talon sleeps so it does not react to speech.
# The Claude app has its own "hey listen" that overrides this one.
hey listen:
	speech.disable()
	key(ctrl-alt-d)
