os: mac
-
# Personal changes to community behavior, kept here so community stays unmodified.
settings():
	# Hide the cursor when enabling zoom mouse (community default: false)
	user.mouse_wake_hides_cursor = true

# Same as community's "focus <app>"
open <user.running_applications>: user.switcher_focus(running_applications)
