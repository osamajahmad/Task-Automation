# Team: Osama Ahmad (764000269) and Muhammad Rashid (421007820)
# client.py
#1. Write import statements here

import socket
import sys
import xml.etree.ElementTree as ET


#2. Write code here to estalish connection with the server

SERVER_HOST = "127.0.0.1"  # talk to localhost on the Windows host
SERVER_PORT = 5000         # must match server.py

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_HOST, SERVER_PORT))


#3. Write code to get the XML file from the command-line argument 

if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <xml-file>")
    client_socket.close()
    sys.exit(1)

xml_file = sys.argv[1]

try:
    with open(xml_file, "r", encoding="utf-8") as f:
        request_xml = f.read()
except OSError as e:
    print(f"Error reading XML file '{xml_file}': {e}")
    client_socket.close()
    sys.exit(1)


#4. Write code to send the XML file to the server 

try:
    client_socket.sendall(request_xml.encode("utf-8"))

    # Tell the server we're done sending data
    try:
        client_socket.shutdown(socket.SHUT_WR)
    except OSError:
        # Some systems may not support shutdown on this socket
        pass


    #5. Write code to receive the response XML file from the server, 
    # and print the result to the screen 

    chunks = []
    while True:
        data = client_socket.recv(4096)
        if not data:
            break
        chunks.append(data)

    response_xml = b"".join(chunks).decode("utf-8", errors="replace")

    try:
        root = ET.fromstring(response_xml)
        result_elem = root.find("result")
        if result_elem is not None and result_elem.text is not None:
            print(result_elem.text.strip())
        else:
            print(response_xml)
    except ET.ParseError:
        print(response_xml)

finally:
    #6. Write code to close the connection
    client_socket.close()
