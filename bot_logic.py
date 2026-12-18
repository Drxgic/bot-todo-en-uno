import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)

    return password

def flip_coin():
    return random.choice(["CARA", "CRUZ"])

def gen_emodji():
    emodji = ["\U0001f600", "\U0001f642", "\U0001f61c", "\U0001f60e", "\U0001f914", "\U0001f973", "\U0001f525", "\u2728"]
    return random.choice(emodji)

