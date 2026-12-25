"""Temporary: puts other sockets into internal/udpbind to compare them."""
import sys


def swap(path, old, new):
    text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    assert text.count(old) == 1, (path, old)
    open(path, "w", encoding="utf-8", newline="\n").write(text.replace(old, new))


variant = sys.argv[1]
if variant == "first":
    swap("internal/udpbind/ring_windows.go", "if rb.drain(deadline) {", "if true {")
elif variant == "std":
    swap("internal/udpbind/bind_windows.go", "if !winrio.Initialize() {", "if !winrio.Initialize() || true {")
elif variant == "stock":
    swap("internal/udpbind/bind_windows.go", "steady{new(ringBind)}", "steady{conn.NewDefaultBind()}")
else:
    assert variant == "fixed"
print("variant", variant)
