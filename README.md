# Basic Control Command for Kohzu SC Controllers Using the Serial Port

This is a demonstration of the exact ASCII codes needed to communicate
with a Kohzu SC-410 or SC-210 controller using the RS-232 serial port.

Additionally, the cable needed between the computer and and controller 
does indeed need to be a null-modem cable.  There is conflicting information
about this online.

These controllers have dip switches in the back to control the port settings.
The port settings that you specify in this Python program should be changed to 
match the settings that you have the hardware set for.  There is no flow control used.

This is deliberately kept minimal to make the needed settings obvious.  It is not intended as a finished control program.