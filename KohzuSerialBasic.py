# This program demonstrates the minimum settings needed to communicate
# with a Kohzu SC-410 stage controller.
# Kohzu stage controllers need special characters that are not easy to send with programs
# such as PuTTy
# Eric Bennett, research engineer, National Institutes of Health, NHLBI, 
# Electronic Fabrication and Design Lab
# May 13, 2026

import serial

print("Start of program")
ser = serial.Serial('com4', 38400,8,"N",1,timeout=1)    # Verify that the hardware switches
# on your controller match with your port settings on this line.
# Also, check which com port your computer is using and change to that number.
ser.write(b'\x02')  # This sends the ASCII STX (start text) which is needed by the controller
ser.write(b'IDN\r\n')   # The controller needs both carraige return and newline '\r' and '\n'
print(ser.readline().decode().strip())  # if everything is working, you should see
# something like 'C       IDN0    410     3000' Your numbers may be different
ser.close()
print("End of program")