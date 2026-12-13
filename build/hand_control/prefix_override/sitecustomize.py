import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jacktepper/Desktop/Bionic-Hand-Project/install/hand_control'
