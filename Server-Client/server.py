# Team: Osama Ahmad (764000269) and Muhammad Rashid (421007820)
# server.py
#1. Write import statements here

import socket
import subprocess
import xml.etree.ElementTree as ET


#2. write code here to estalish connection with the client

HOST = "0.0.0.0"   # listen on all interfaces inside the VM
PORT = 5000        # must match client.py

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen()
print(f"Server listening on {HOST}:{PORT}")


#3. Write code here to start an infinite loop

while True:

    #4. write code here to accept client connect and receive XML file

    conn, addr = server_socket.accept()
    with conn:
        print("Connection from", addr)

        chunks = []
        while True:
            data = conn.recv(4096)
            if not data:
                break
            chunks.append(data)

        if not chunks:
            # No data received from this client, skip processing
            continue

        xml_text = b"".join(chunks).decode("utf-8", errors="replace")
        print("Received XML:")
        print(xml_text)


        #5. Write code here to parse XML file
        # then execute the proper method to get the result
        # remember that you have three possible methods: square, sum, and gcd 

        try:
            root = ET.fromstring(xml_text)
        except ET.ParseError:
            result_text = "Invalid XML"
        else:
            method_elem = root.find("method")
            if method_elem is None or method_elem.text is None:
                result_text = "Invalid request: missing method"
            else:
                method = method_elem.text.strip()
                args = [a.text.strip() for a in root.findall("arg") if a.text is not None]

                try:
                    if method == "square":
                        if len(args) != 1:
                            result_text = "square needs 1 argument"
                        else:
                            output = subprocess.check_output(["./square.sh", args[0]])
                            result_text = output.decode().strip()

                    elif method == "sum":
                        if not args:
                            result_text = "sum needs at least 1 argument"
                        else:
                            output = subprocess.check_output(["./sum.sh"] + args)
                            result_text = output.decode().strip()

                    elif method == "gcd":
                        if len(args) != 2:
                            result_text = "gcd needs 2 arguments"
                        else:
                            output = subprocess.check_output(["./gcd.sh", args[0], args[1]])
                            result_text = output.decode().strip()

                    else:
                        result_text = "Invalid Method"

                except subprocess.CalledProcessError as e:
                    result_text = f"Script error: {e}"


        #6. Write code here to wrap the result in an XML message and send it the client

        response_xml = f"<envelope><result>{result_text}</result></envelope>"
        conn.sendall(response_xml.encode("utf-8"))
        print("Sent response:", response_xml)
