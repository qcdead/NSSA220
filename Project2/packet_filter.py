import ipaddress
import compute_metrics
HEADER_LABELS = "No.     Time           Source                Destination           Protocol Length Info" 

# Logical flow:
# Packet#1:
# # Line 1 # HEADER_LABELS is in line, so next_is_header_content is set to true, first_packet is true so just continue
# # Line 2 # HEADER_LABELS is NOT in line, next_is_header_content is true, first_packet is set to false, text file header line contents are pulled out (id, timestamp, etc), running list for this packet's contents is created
# # Line 3 # Neither flag is set, split the columns to remove the ascii and label columns, then add each byte to the running list for this packet
# # Repeat for other lines
# Once we see the next HEADER_LABELS in line again, we know we're at the second packet.
# Packet#2:
# # Line 1 # HEADER PABELS is in line, so next_is_header_content is set to true, first_packet is is FALSE!  So BEFORE we move on to process packet#2's header, we check if packet#1 was an ICMP request/reply packet, 
# #         # If so, parse the collected hex contents from packet#1 and convert as needed to save into packet#1's dictionary
# #         # Once we've parsed all of the packet's parameters and added them to the dictionary, we add to the master packets dictionary with the key of the packet#1's id and value of packet#1's dictionary.
# #         # Now the loop continues to the next line of packet#2
# # Line 2 # HEADER_LABELS is NOT in line, next_is_header_continue is true,
# # Line 3 # Neither flag is set, split the columns to remove the ascii and label columns, then add each byte to the running list for this packet
# # Repeat for other lines
# Repeat for remaining packets
#
# TO USE:
# # Simply call filter_file with a Project 2 Node's text file and capture the returned master dict of {packet_id:packet_dict}

def parse_packet_params(packet_hex_content, current_packet_dictionary):
    """Updates parses Eth2/IP/ICMP params out of packet_hex_content, and updates current_packet_dictionary with them.
    
    :param list[str] packet_hex_content: A list of individual hex bytes from the node's text file.
    :param dict current_packet_dictionary: Dictionary for the current packet which will be filled with the params contained in packet_hex_contents
    :returns None:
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

def extract_header_content(header_content):
    """Extracts header content from the given line

    :param str header_content: Header data values all as one string seperated by spaces
    :returns current_packet_dictionary: Dictionary of the packet's header keys and values (timestamp, source, destination, protocol, packet_length, info)
    :returns str packet_id: Returned for use in making make master dictionary entry
    :returns str packet_protocol: Returned for use in filtering down to ICMP packets
    :returns str packet_info: Returned for use in filtering down to specifically reply/request packets
    :rtype dict:
    """
    header_values = header_content.split()
    packet_id = header_values[0]
    packet_timestamp = header_values[1]
    packet_source = header_values[2]
    packet_destination = header_values[3]
    packet_protocol = header_values[4]
    packet_length = header_values[5]
    packet_info = " ".join(header_values[6:])  # Everything else, only really used to look inside and see if request or reply is present later on
    
    current_packet_dictionary = {"id": packet_id, "timestamp": packet_timestamp, "source": packet_source, "destination": packet_destination, "protocol": packet_protocol, "length": packet_length, "info": packet_info}

    return current_packet_dictionary, packet_id, packet_protocol, packet_info

def export_filtered_packet(node_filename, header_content, packet_content_lines):
    """
    Takes in the filename, header content, and original read-in packet contents for a single packet and appends them to the filtered export for that node.
    Pass only packets that have already been filtered in.
    
    :param str node_filename: Ex. Node1.txt.  Strips any directory paths    
    :param str header_content: pre-formatted (as read in) Header line contents
    :param list[str] packet_content_lines: List of the content lines for the given packet

    :returns None:
    
    """
    export_filename = f"{node_filename.split(".")[0]}_filtered.txt"  # Node1.txt > Node1
    # mainly for testing but also prevents outputs from being created in a different directory than the file is ran in
    if "/" in export_filename:
        export_filename = export_filename.split("/")[-1]
    elif "\\" in export_filename:
        export_filename = export_filename.split("\\")[-1]

    with open(export_filename, "a") as file:
        file.write(f"{HEADER_LABELS}\n")
        file.write(f"{header_content}\n")
        file.write("\n")
        for export_content_line in packet_content_lines:
            file.write(f"{export_content_line}\n")
        file.write("\n")


def filter_file(filename):
    """Filters only ICMP echo request and echo reply traffic from Project 2 node text files, discards junk columns, pulls out params, and converts as needed from hexadecimal before saving to a dictionary.
    
    :param str filename: Project 2 Node .txt File
    :returns packets: A master dictionary where the key is the packet id and the value is a dictionary of all of that packet's parameters 
    :rtype: dict
    """
    with open(filename) as f:
        # Master packets dictionary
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
                        parse_packet_params(current_packet_content, current_packet_dictionary)
                        export_filtered_packet(filename, current_packet_original_header_content, current_packet_original_output)
                        
                        # Finally, add the now completed packet to the dictionary of packets
                        packets[packet_id] = current_packet_dictionary

                        # Clear for next packet to keep my sanity in the debugger
                        current_packet_dictionary = dict()
                continue

            # If this line was marked as header content, pull out said content
            elif next_is_header_content:
                first_packet = False

                # Grab the contents of this packet's header line
                current_packet_dictionary, packet_id, packet_protocol, packet_info = extract_header_content(line)

                current_packet_content = list() # Reset to blank list to clear the last packet's content data
                current_packet_original_header_content = line
                current_packet_original_output = list()

                # Reset flag
                next_is_header_content = False
            
            # If this line is part of a packet's content and not blank
            elif not next_is_header_content and HEADER_LABELS not in line and line != "":
                current_packet_original_output.append(line)
                line = line.split("   ")[0]  # Remove the ascii line (only place where 3 seperating spaces occur in the file) seperately bc some of the lines have spaces in their ascii conversions
                for byte in line.split()[1:]: # Discard the unneeded identifer column from the export
                    current_packet_content.append(byte)

        return packets # Return master dict of packets


def main():
    returned = filter_file("Captures/Node1.txt")
    # print(returned)
    # for key in returned.keys():
    #     print(f"{key}: {returned[key]}")
    # returned = filter_file("Project2/Captures/Node1.txt")
    print(compute_metrics.compute(returned, "192.168.100.1"))
if __name__ == "__main__":
    main()