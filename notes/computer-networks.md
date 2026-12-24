# Computer Networks — revision notes

- **OSI vs TCP/IP:** OSI has 7 layers (Physical to Application); TCP/IP merges
  them into 4 (Link, Internet, Transport, Application).
- **TCP vs UDP:** TCP = reliable, ordered, connection-oriented (web, email).
  UDP = fast, no guarantee (video, gaming, DNS).
- **Subnetting:** /24 = 256 addresses, 254 usable hosts. Network address has
  host bits 0, broadcast has host bits 1. See `python/networks.py`.
- **Error detection:** CRC divides the frame by a generator polynomial; a zero
  remainder means no detected error. Hamming code adds parity bits to also
  *correct* a single-bit error.
- **Flow control:** Sliding window lets the sender send several frames before
  waiting for ACKs. Go-Back-N resends from the lost frame; Selective Repeat
  resends only the lost frame.
- **Routing:** Dijkstra finds shortest paths from one node (link-state, OSPF);
  Bellman-Ford is distance-vector (RIP).
- **DNS** maps names to IPs; **DHCP** assigns IPs automatically; **NAT** lets
  many private IPs share one public IP.
