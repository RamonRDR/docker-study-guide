"""Print shelf labels in Spanish, with the standard library only."""
import gettext

translate = gettext.translation("messages", "locale", languages=["es"]).gettext
for name in ("bolt", "washer"):
    print(name, "=", translate(name))
