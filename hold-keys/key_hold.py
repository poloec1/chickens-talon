"""Hold keys by voice.

Two kinds of holding:
- Repeating (letters, arrows): "hold air" presses the key, then keeps
  re-pressing it like a held-down key until "release air" / "release all held".
- Toggled (symbols, function, special, keypad keys, modifiers): "hold shift"
  presses the key down and keeps it down; saying "hold shift" again lets it up.
  Useful for shift-clicking or cmd-clicking with the eye tracker.

"release all held" stops every repeat and lets up every toggled key.
"""

from talon import Module, actions, cron

REPEAT_DELAY = "250ms"
REPEAT_RATE = "32ms"

mod = Module()

# key -> cron job for keys that are repeating
repeated_key_jobs = {}
# keys currently pressed down by toggle_hold_key, in the order they went down
toggled_keys = []


def _cancel_repeat(key: str):
    job = repeated_key_jobs.pop(key, None)
    if job is not None:
        cron.cancel(job)


@mod.action_class
class Actions:
    def key_hold(key: str):
        """Simulate holding a key with repeated key presses"""
        # Saying it twice must not start a second repeat that can't be stopped.
        _cancel_repeat(key)
        actions.key(key)

        def add_interval():
            repeated_key_jobs[key] = cron.interval(
                REPEAT_RATE,
                lambda: actions.key(key),
            )

        repeated_key_jobs[key] = cron.after(REPEAT_DELAY, add_interval)

    def key_release(key: str):
        """Stop repeating key"""
        _cancel_repeat(key)

    def toggle_hold_key(key: str):
        """Press a key (or modifier combo like cmd-shift) down, or let it up if already down"""
        if key in toggled_keys:
            toggled_keys.remove(key)
            actions.key(f"{key}:up")
        else:
            toggled_keys.append(key)
            actions.key(f"{key}:down")

    def release_held_keys():
        """Stop all repeating keys and let up every key held with toggle_hold_key"""
        for key in list(repeated_key_jobs):
            _cancel_repeat(key)
        # Let up in reverse order, so modifiers go up after the keys they modify.
        while toggled_keys:
            actions.key(f"{toggled_keys.pop()}:up")
