# server.py
import socket
import subprocess
import xml.etree.ElementTree as ET

HOST = "0.0.0.0"   # listen on all interfaces inside the VM
PORT = 5000        # must match Vagrantfile and client.py


def handle_request(xml_text: str) -> str:
    """
    Parse XML request, call the correct shell script, return result string.
    Expected format:
      <envelope>
        <method>square|sum|gcd</method>
        <arg>...</arg>
        <arg>...</arg>
      </envelope>
    """
    root = ET.fromstring(xml_text)

    method_elem = root.find("method")
    if method_elem is None or method_elem.text is None:
        return "Invalid request: missing <method>"

    method = method_elem.text.strip()
    args = [a.text.strip() for a in root.findall("arg") if a.text is not None]

    try:
        if method == "square":
            if len(args) != 1:
                return "square needs 1 argument"
            output = subprocess.check_output(["./square.sh", args[0]])

        elif method == "sum":
            if not args:
                return "sum needs at least 1 argument"
            output = subprocess.check_output(["./sum.sh"] + args)

        elif method == "gcd":
            if len(args) != 2:
                return "gcd needs 2 arguments"
            output = subprocess.check_output(["./gcd.sh", args[0], args[1]])

        else:
            return "Invalid Method"

        result = output.decode().strip()
        return result

    except subprocess.CalledProcessError as e:
        return f"Script error: {e}"


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Server listening on {HOST}:{PORT}")

    while True:
        conn, addr = server_socket.accept()
        with conn:
            print("Connection from", addr)

            # Receive all XML data until client closes the write side
            chunks = []
            while True:
                data = conn.recv(4096)
                if not data:
                    break
                chunks.append(data)

            if not chunks:
                print("No data received")
                continue

            xml_text = b"".join(chunks).decode("utf-8", errors="replace")
            print("Received XML:")
            print(xml_text)

            # Process request
            result_text = handle_request(xml_text)

            # Wrap in reply XML
            response_xml = f"<envelope><result>{result_text}</result></envelope>"
            conn.sendall(response_xml.encode("utf-8"))
            print("Sent response:", response_xml)


if __name__ == "__main__":
    main()