
def compute(data: list[str], node_ip):
    requests_sent = 0
    requests_received = 0
    replies_sent = 0
    replies_received = 0
    request_bytes_sent = 0
    request_bytes_received = 0
    request_data_sent = 0
    request_data_received = 0
    rtt_total = 0
    reply_delay_total = 0
    hop_total = 0
    requests = {}

    for packet in data.values():
        source = packet["ip_src_ip"]
        destination = packet["ip_dest_ip"]
        identifier = packet["icmp_ident"]
        sequence = packet["icmp_sequence"]
        timestamp = float(packet["timestamp"])

        if packet["icmp_type"] == 8:
            key = (source, destination, identifier, sequence)
            requests[key] = timestamp
            frame_length = packet["ip_length"] + 14
            payload_length = packet["ip_length"] - 28

            if source == node_ip:
                requests_sent += 1
                request_bytes_sent += frame_length
                request_data_sent += payload_length
            else:
                requests_received += 1
                request_bytes_received += frame_length
                request_data_received += payload_length

        elif packet["icmp_type"] == 0:
            key = (destination, source, identifier, sequence)
            elapsed = timestamp - requests[key]

            if destination == node_ip:
                replies_received += 1
                rtt_total += elapsed
                hop_total += 128 - packet["ip_ttl"] + 1
            else:
                replies_sent += 1
                reply_delay_total += elapsed

    ouput = {
        "Requests Sent": requests_sent,
        "Requests Received": requests_received,
        "Replies Sent": replies_sent,
        "Replies Received": replies_received,
        "Request Bytes Sent": request_bytes_sent,
        "Request Bytes Received": request_bytes_received,
        "Request Data Sent": request_data_sent,
        "Request Data Received": request_data_received,
        "Average RTT (ms)": round(rtt_total / replies_received * 1000, 2),
        "Request Throughput (kB/sec)": round(request_bytes_sent / rtt_total / 1000, 1),
        "Request Goodput (kB/sec)": round(request_data_sent / rtt_total / 1000, 1),
        "Average Reply Delay (us)": round(reply_delay_total / replies_sent * 1000000, 2),
        "Average Request Hop Count": round(hop_total / replies_received, 2),
    }
    return ouput

