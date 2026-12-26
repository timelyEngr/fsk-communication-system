import numpy as np

def int_to_bits(b, R=8):
    if b < 0 or b >= 2**R:
        raise(ValueError(f'{b} cannot be represented with {R} bits.'))

    res = np.zeros(R, dtype=np.uint8)

    p = 1
    for n in range(R):
        res[n] = (b & p) >> n
        p = p << 1

    return res


def bits_to_int(bit_seq):
    result = 0
    for i, bit in enumerate(bit_seq):
        result |= int(bit) << i
    return result


def string_to_bits(string):
    b = string.encode()

    res = np.zeros(8*len(b), dtype=np.uint8)

    start = 0
    for c in b:
        res[start : start+8] = int_to_bits(c)
        start = start + 8

    return res


def bits_to_string(bits):
    if len(bits) % 8 != 0:
        raise ValueError("Bit sequence length must be a multiple of 8")

    int_array = np.zeros(len(bits) // 8, dtype=np.uint8)
    for i in range(len(int_array)):
        int_array[i] = bits_to_int(bits[8*i : 8*(i+1)])

    return int_array.tobytes().decode("utf-8", "replace")


def fsk_modulator(bits, f0, f1, T, fs):
    """FSK modulate a sequence of bits
    
    Parameters:
    ------------
    bits - the sequence of bits to be sent (must all be 0 or 1)
    f0 - frequency for 0-bits
    f1 - frequency for 1-bits
    T - bit period
    fs - sample rate

    Returns:
    --------
    Numpy array representing sequence of samples
    """
    bits = np.asarray(bits)

    samples_per_bit = int(round(T * fs))

    local_time = np.arange(samples_per_bit) / fs
    
    signal = np.empty(bits.size * samples_per_bit, dtype=float)
    
    for k, bit in enumerate(bits):
        frequency = f1 if bit == 1 else f0
        start = k * samples_per_bit
        signal[start:start + samples_per_bit] = np.sin(
            2 * np.pi * frequency * local_time
        )
    return signal

def fsk_transmitter(string, f0, f1, T, fs):
    """Modulate a string into an FSK signal
    Parameters:
    ------------
    string - the text to be transmitted
    f0 - frequency for 0-bits
    f1 - frequency for 1-bits
    T - bit period
    fs - sample rate

    Returns:
    --------
    Numpy array representing sequence of samples
    
    """
    return fsk_modulator(string_to_bits(string), f0, f1, T, fs)

