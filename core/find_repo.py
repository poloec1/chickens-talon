from talon import Module, actions

mod = Module()


@mod.action_class
class Actions:
    def type_kebab(text: str):
        """Type the dictated words joined with dashes (kebab-case)."""
        words = text.lower().split()
        print(f"type_kebab: {'-'.join(words)!r}")
        if words:
            actions.insert("-".join(words))
