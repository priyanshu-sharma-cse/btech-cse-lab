"""Computer Networks lab programs: subnetting, error detection/correction,
flow control and traffic shaping — implemented, not just described."""
import ipaddress

def subnet_info(cidr):
    """e.g. subnet_info('192.168.1.10/24') -> network, broadcast, host count."""
    net = ipaddress.ip_network(cidr, strict=False)
    return {
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "netmask": str(net.netmask),
        "total_hosts": max(net.num_addresses - 2, 0),
        "first_host": str(net.network_address + 1) if net.num_addresses > 2 else None,
        "last_host": str(net.broadcast_address - 1) if net.num_addresses > 2 else None,
    }

def _xor(a, b):
    return "".join("0" if x == y else "1" for x, y in zip(a, b))

def crc_remainder(data_bits, generator):
    """CRC division: returns the remainder to append to data_bits."""
    data = data_bits + "0" * (len(generator) - 1)
    rem = data[:len(generator)]
    for i in range(len(generator), len(data) + 1):
        if rem[0] == "1":
            rem = _xor(rem, generator)
        if i < len(data):
            rem = rem[1:] + data[i]
    return rem[1:]

def crc_check(codeword, generator):
    """True when dividing the full codeword leaves a zero remainder."""
    rem = codeword[:len(generator)]
    for i in range(len(generator), len(codeword) + 1):
        if rem[0] == "1":
            rem = _xor(rem, generator)
        if i < len(codeword):
            rem = rem[1:] + codeword[i]
    return set(rem[1:]) == {"0"}

def hamming_encode(data_bits):
    """Hamming(7,4)-style single-error-correcting code for any data length."""
    m = len(data_bits); r = 0
    while 2 ** r < m + r + 1: r += 1
    code = ["0"] * (m + r); j = 0
    for i in range(1, m + r + 1):
        if i & (i - 1):  # not a power of two -> data position
            code[i - 1] = data_bits[j]; j += 1
    for p in range(r):
        pos = 2 ** p
        parity = 0
        for i in range(1, m + r + 1):
            if i & pos and i != pos:
                parity ^= int(code[i - 1])
        code[pos - 1] = str(parity)
    return "".join(code)

def sliding_window(frames, window_size, drop_once=()):
    """Simulate Go-Back-N style sending. Returns (transmissions, delivered).
    Frames in drop_once are lost on first transmission and resent."""
    delivered, transmissions, dropped = [], 0, set()
    i = 0
    while i < len(frames):
        window = frames[i:i + window_size]
        for f in window:
            transmissions += 1
            if f in drop_once and f not in dropped:
                dropped.add(f)
                break  # go back: resend from the lost frame
            delivered.append(f)
        else:
            i += window_size
            continue
        i = frames.index(f)
    return transmissions, delivered

def leaky_bucket(packets, bucket_size, output_rate):
    """Return list of (sent, dropped) per time unit."""
    level, result = 0, []
    for incoming in packets:
        level += incoming
        dropped = max(0, level - bucket_size)
        level -= dropped
        sent = min(level, output_rate)
        level -= sent
        result.append((sent, dropped))
    return result
