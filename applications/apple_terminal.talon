app: apple_terminal
-
quit: key(ctrl-c)
enter: key(enter)
suspend: key(ctrl-z)
resume:
    insert("fg")
    key(enter)
clone repo:
	insert("cd ~/Documents/repos")
	key(enter)
	sleep(100ms)
	insert("git clone ")
	sleep(100ms)
	key(cmd-v)
list repositories:
	insert("cd ~/Documents/repos")
	key(enter)
	sleep(100ms)
	insert("ls")
	key(enter)
reveal secrets:
	insert('ls -ld .?*')
	sleep(100ms)
	key(enter)
edit profile:
	insert('nano .zshrc')
	sleep(100ms)
	key(enter)
#VSCODE
code shortcut: 
	insert('code .')
	sleep(150ms)
	key(enter)
	sleep(350ms)
	user.switcher_focus('Code')

#CONTEXTS
get context:
	insert("kubectl config get-contexts")
	key(enter)
context prod:
	insert("kubectl config use-context loyalty-k8s-prod")
context dev:
	insert("kubectl config use-context loyalty-k8s-dev")

#FOOT PEDAL
key(f13): tracking.control_toggle()

#AWS
amazon agent:
	insert('kiro-cli')
	sleep(100ms)
	key(enter)

