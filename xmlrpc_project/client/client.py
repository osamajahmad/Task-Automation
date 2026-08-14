# client.py
import socket
import sys
import xml.etree.ElementTree as ET

SERVER_HOST = "127.0.0.1"  # talk to localhost on the Windows host
SERVER_PORT = 5000         # must match Vagrantfile + server.py


def main():
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} <xml-file>")
        sys.exit(1)

    xml_file = sys.argv[1]

    # Read XML request from file
    try:
        with open(xml_file, "r", encoding="utf-8") as f:
            request_xml = f.read()
    except OSError as e:
        print(f"Error reading XML file '{xml_file}': {e}")
        sys.exit(1)

    # Open TCP connection
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.connect((SERVER_HOST, SERVER_PORT))

        # Send XML as bytes
        sock.sendall(request_xml.encode("utf-8"))

        # Tell server we're done sending
        try:
            sock.shutdown(socket.SHUT_WR)
        except OSError:
            pass

        # Receive all response data
        chunks = []
        while True:
            data = sock.recv(4096)
            if not data:
                break
            chunks.append(data)

        response_xml = b"".join(chunks).decode("utf-8", errors="replace")

    finally:
        sock.close()

    # Try to parse the <result> from response
    try:
        root = ET.fromstring(response_xml)
        result_elem = root.find("result")
        if result_elem is not None and result_elem.text is not None:
            print(result_elem.text.strip())
        else:
            print(response_xml)
    except ET.ParseError:
        print(response_xml)


if __name__ == "__main__":
    main()
