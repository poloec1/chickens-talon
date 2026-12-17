os: mac
-
# Open the lo-fi music video and the Pomodoro timer video together in their own new Chrome window.
# The "t=0s" part makes each video start from the beginning instead of resuming.
# --new-window keeps them out of the window with the user's other tabs (first tab = lo-fi, second = Pomodoro).
study vibes: user.system_command_nb('"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --new-window "https://www.youtube.com/watch?v=7o5d868Gjf8&t=0s" "https://www.youtube.com/watch?v=Thwi4MajzUI&list=RDThwi4MajzUI&start_radio=1&t=0s"')
