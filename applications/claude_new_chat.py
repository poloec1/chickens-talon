"""Open a new Claude Code session in a chosen folder: say "chat <repo>".

The first time a folder is opened on a computer, Claude asks whether to trust
it. The last Enter would answer that prompt, so it is skipped on a folder's
first run and the user answers it themselves. Folders already opened are
remembered in Talon's storage, which persists between restarts.
"""

from talon import Module, actions, storage

mod = Module()

mod.list("claude_repo", desc="Folders that 'chat <repo>' can open a Claude Code session in")

STORAGE_KEY = "chickens.claude_opened_folders"


@mod.action_class
class Actions:
    def claude_chat_in(path: str):
        """Open a new Claude Code session in path, leaving the first-run trust prompt to the user"""
        opened = list(storage.get(STORAGE_KEY, []))
        first_run = path not in opened

        actions.user.switcher_focus("Claude")
        actions.sleep("500ms")
        actions.user.menu_select("Go|Code")
        actions.sleep("500ms")
        actions.key("cmd-n")
        actions.sleep("500ms")
        actions.key("cmd-shift-o")
        actions.sleep("800ms")
        actions.key("cmd-shift-g")
        actions.sleep("400ms")
        actions.insert(path)
        actions.key("enter")
        actions.sleep("600ms")
        actions.key("enter")

        if first_run:
            storage.set(STORAGE_KEY, opened + [path])
            actions.app.notify("Claude", f"First time in {path}: answer the trust prompt")
            return

        actions.sleep("600ms")
        actions.key("enter")

    def claude_chat_forget(path: str):
        """Forget that path was opened, so its next run skips the last Enter again"""
        opened = [p for p in storage.get(STORAGE_KEY, []) if p != path]
        storage.set(STORAGE_KEY, opened)
