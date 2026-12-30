""" gestures.py contains a dictionary of all gesture states for controller_node
    to access.
"""
# This is for servo driver 1 (bus 7). Containing joints and corresponding channels. (ex: joint_finger)
dict: driver1 = {
    mid_ring: 0
    mid_point: 1
    mid_thumb: 2
    bot_point: 3
    tip_thumb: 4
    tip_middle: 5
    tip_pinky: 6
    tip_point: 7
    wrist: 8
}

# This is for servo driver 1 (bus 7). Containing joints and corresponding channels.
dict: driver2 = {
    bot_thumb: 0 # vertically
    bot_middle: 1
    bot_thumb: 2 # horizontally
    mid_middle: 3
    bot_ring: 4
    bot_pinky: 5
    tip_ring: 6
    mid_pinky: 7
}