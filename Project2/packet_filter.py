import ipaddress
HEADER_LABELS = "No.     Time           Source                Destination           Protocol Length Info" 

def read_file(filename):
    with open(filename) as f:
        i = 0
        packets = dict()
        first_packet = True

        for line in f:
            line = line.strip()
            # If this line is a header label
            if HEADER_LABELS in line:
                # Mark that the next line is the header and shouldn't be processed as content
                next_is_header_content = True
                # If we already saw a header line, this is now the start of the next packet, so all existing content belongs to the last one
                if not first_packet:
                    if line != "" and packet_protocol.lower() == "icmp" and ("reply" in packet_info.lower() or "request" in packet_info.lower()):
                        # print(packet_protocol)
                        # print(packet_id)
                        packet_hex_content = current_packet_content # Skip the first col and leave out the translation
                        # print(packet_hex_content)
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
                        
                        # print(icmp_raw_payload_contents)
                        # print(icmp_payload_readable_contents)
                        # for key in current_packet_dictionary.keys():
                            # print(f"{key}: {current_packet_dictionary[key]}")

                        # Finally, add the now completed packet to the dictionary of packets
                        packets[packet_id] = current_packet_dictionary
                continue

            # If this line was marked as a header, pull out its content
            elif next_is_header_content:
                first_packet = False
                # print("Header content:")
                header_content = line
                header_values = header_content.split()
                # print(header_values)
                packet_id = header_values[0]
                packet_timestamp = header_values[1]
                packet_source = header_values[2]
                packet_destination = header_values[3]
                packet_protocol = header_values[4]
                packet_length = header_values[5]
                packet_info = " ".join(header_values[6:])
                current_packet_content = list() # Reset to blank list to clear the last packet's data
                # print(packet_info)
                # print("HEADER CONTENT LINE")
                current_packet_dictionary = {"id": packet_id, "timestamp": packet_timestamp, "source": packet_source, "destination": packet_destination, "protocol": packet_protocol, "length": packet_length, "info": packet_info}
                next_is_header_content = False
            
            # If this line is part of a packet's content AND if the packet is ICMP and (a reply or request)
            elif not next_is_header_content and HEADER_LABELS not in line and line != "" and packet_protocol.lower() == "icmp" and ("reply" in packet_info.lower() or "request" in packet_info.lower()):
                line = line.split("   ")[0]  # Remove the ascii line seperately bc some of the lines have spaces in their ascii conversions
                for byte in line.split()[1:]:
                    current_packet_content.append(byte)
        return packets


def main():
    returned = read_file("Project2/Captures/Node1.txt")
    # print(returned)
    for key in returned.keys():
        print(f"{key}: {returned[key]}")
        break

if __name__ == "__main__":
    main()