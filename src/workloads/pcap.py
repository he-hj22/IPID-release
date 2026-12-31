"""Read classic microsecond Ethernet PCAP without converting epoch times to float."""

from struct import Struct


def frames(stream, *, anomalies=None):
    """For verified archives optionally record mismatched lengths by frame.

    The physical record length determines framing. Guard allocation before
    reading. Invalid clocks, truncation and oversize records always fail.
    """
    header = stream.read(24)
    endian = {b"\xd4\xc3\xb2\xa1": "<", b"\xa1\xb2\xc3\xd4": ">"}.get(header[:4])
    if len(header) != 24 or not endian:
        raise ValueError("expected microsecond PCAP")
    major, minor, _, _, snap, link = Struct(endian + "HHIIII").unpack_from(header, 4)
    if (major, minor, link) != (2, 4, 1):
        raise ValueError("expected PCAP 2.4 Ethernet")
    fmt = Struct(endian + "IIII")
    index = 0
    while raw := stream.read(fmt.size):
        if len(raw) != fmt.size:
            raise ValueError("truncated record header")
        seconds, micros, size, original = fmt.unpack(raw)
        index += 1
        if size > (1 << 20) or micros >= 1_000_000:
            raise ValueError(f"invalid PCAP record {index}")
        if size > original or size > snap:
            if anomalies is None:
                raise ValueError(f"PCAP length mismatch in record {index}")
            anomalies[index] = (size, original, snap)
        data = stream.read(size)
        if len(data) != size:
            raise ValueError("truncated PCAP record")
        yield seconds * 1_000_000 + micros, data
