"""Double-tap Option to open Claude's quick entry from any app.

Talon's key(alt) does not produce the modifier-change events that Claude
listens for, so we post real flags-changed events for the left Option key.
Talon's Python has no pyobjc, so the macOS event functions are called
directly through ctypes.
"""

import ctypes
import time

from talon import Module

mod = Module()

LEFT_OPTION = 58
FLAGS_CHANGED = 12  # kCGEventFlagsChanged
OPTION_MASK = 0x00080000  # kCGEventFlagMaskAlternate
HID_EVENT_TAP = 0  # kCGHIDEventTap

_cg = ctypes.CDLL(
    "/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices"
)
_cf = ctypes.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")

_cg.CGEventCreateKeyboardEvent.restype = ctypes.c_void_p
_cg.CGEventCreateKeyboardEvent.argtypes = [ctypes.c_void_p, ctypes.c_uint16, ctypes.c_bool]
_cg.CGEventSetType.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
_cg.CGEventSetFlags.argtypes = [ctypes.c_void_p, ctypes.c_uint64]
_cg.CGEventPost.argtypes = [ctypes.c_uint32, ctypes.c_void_p]
_cf.CFRelease.argtypes = [ctypes.c_void_p]


def _post_option(down: bool):
    ev = _cg.CGEventCreateKeyboardEvent(None, LEFT_OPTION, down)
    _cg.CGEventSetType(ev, FLAGS_CHANGED)
    _cg.CGEventSetFlags(ev, OPTION_MASK if down else 0)
    _cg.CGEventPost(HID_EVENT_TAP, ev)
    _cf.CFRelease(ev)


@mod.action_class
class Actions:
    def claude_quick_entry():
        """Tap Option twice to open Claude's quick entry from any app."""
        for i in range(2):
            _post_option(True)
            time.sleep(0.05)
            _post_option(False)
            if i == 0:
                time.sleep(0.1)
