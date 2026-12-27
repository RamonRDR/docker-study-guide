# Read the pressure sensor

The sensor sends a text such as `P=2.4`. This program shows a warning above 3 bar:

    :::python
    value = float(line.removeprefix("P="))
    if value > 3:
        print("stop the pump")

Back to the [index](index.md).
