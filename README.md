# Intro

This code combines hardware and telegram bot on one server. It is very useful in places where are power cutoffs and you 
want to know about them. It uses ESP32S(MicroPython), with optocouplers(PC817), transistors(S8050, but they can be different), 
resistors(100KOhm, 22Ohm 1KOhm) and capacitors(100µF). The server is written with fastapi and database to save telegram bot users. 

# Case

The case is drawn in FreeCAD and was printed on 3d printer.
It's a small box which can be attached to the wall with a door. I recomend to use a thick wire instead of plastic shaft from the case folder.

![Circuit diagram](images/circuit.png)