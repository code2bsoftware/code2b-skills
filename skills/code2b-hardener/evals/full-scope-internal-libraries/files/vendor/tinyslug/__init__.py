# Vendored from upstream "tinyslug" 1.2.0 (MIT). Do not modify; update by re-vendoring.


def slugify(text):
    out = []
    for ch in text.lower():
        if ch.isalnum():
            out.append(ch)
        elif out and out[-1] != "-":
            out.append("-")
    return "".join(out).strip("-")
