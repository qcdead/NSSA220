import ipaddress

def parse_packet_params(packet_hex_content, current_packet_dictionary):
    """Updates parses Eth2/IP/ICMP params out of packet_hex_content, and updates current_packet_dictionary with them.
    
    :param list[str] packet_hex_content: A list of individual hex bytes from the node's text file.
    :param dict current_packet_dictionary: Dictionary for the current packet which will be filled with the params contained in packet_hex_contents
    :returns current_packet_dictionary:  Updated packet dictionary with all params parsed
    """
    eth_dest_mac = "".join(packet_hex_content[0:6])
    current_packet_dictionary["eth_dest_mac"] = eth_dest_mac
    
    eth_src_mac = "".join(packet_hex_content[6:12])
    current_packet_dictionary["eth_src_mac"] = eth_src_mac
    
    eth_pckt_type = "".join(packet_hex_content[12:14])
    current_packet_dictionary["eth_pckt_type_hex"] = eth_pckt_type
    
    ip_version = "".join(packet_hex_content[14])
    current_packet_dictionary["ip_version_hex"] = ip_version
    
    ip_service_type = "".join(packet_hex_content[15])
    current_packet_dictionary["ip_service_type_hex"] = ip_service_type
    
    ip_length = "".join(packet_hex_content[16:18])
    current_packet_dictionary["ip_length"] = int(ip_length, 16)
    
    ip_ident = "".join(packet_hex_content[18:20])
    current_packet_dictionary["ip_ident_hex"] = ip_ident
    
    ip_flags = "".join(packet_hex_content[20:22])
    current_packet_dictionary["ip_flags_hex"] = ip_flags
    
    ip_ttl = "".join(packet_hex_content[22])
    current_packet_dictionary["ip_ttl"] = int(ip_ttl, 16)
    
    ip_protocol = "".join(packet_hex_content[23]) # 1 = ICMP!!
    current_packet_dictionary["ip_procotol"] = int(ip_protocol, 16)
    
    ip_header_checksum = "".join(packet_hex_content[24:26])
    current_packet_dictionary["ip_header_checksum_hex"] = ip_header_checksum
    
    ip_src_ip = "".join(packet_hex_content[26:30]) 
    # I looked up how to do the conversion without having to manually do each octet individually
    ip_src_ip_translated = str(ipaddress.IPv4Address(int(ip_src_ip, 16)))  # 16 param bc converting from hex
    current_packet_dictionary["ip_src_ip"] = ip_src_ip_translated
    
    ip_dest_ip = "".join(packet_hex_content[30:34]) 
    ip_dest_ip_translated = str(ipaddress.IPv4Address(int(ip_dest_ip, 16)))  # 16 param bc converting from hex
    current_packet_dictionary["ip_dest_ip"] = ip_dest_ip_translated
    
    icmp_type = "".join(packet_hex_content[34]) 
    current_packet_dictionary["icmp_type"] = int(icmp_type, 16)
    
    icmp_code = "".join(packet_hex_content[35]) 
    current_packet_dictionary["icmp_code"] = int(icmp_code, 16)
    
    icmp_checksum = "".join(packet_hex_content[36:38]) 
    current_packet_dictionary["icmp_checksum_hex"] = icmp_checksum
    
    icmp_ident = "".join(packet_hex_content[38:40]) 
    current_packet_dictionary["icmp_ident"] = int(icmp_ident, 16)
    
    icmp_sequence = "".join(packet_hex_content[40:42]) 
    current_packet_dictionary["icmp_sequence"] = int(icmp_sequence, 16)
    
    icmp_raw_payload_contents = packet_hex_content[42:]
    current_packet_dictionary["icmp_raw_payload_contents"] = icmp_raw_payload_contents
    
    icmp_payload_readable_contents = ""

    for byte in icmp_raw_payload_contents:
        translated = bytes.fromhex(byte).decode()
        icmp_payload_readable_contents = f"{icmp_payload_readable_contents}{translated}"
    current_packet_dictionary["icmp_payload_readable_contents"] = icmp_payload_readable_contents

    return current_packet_dictionary