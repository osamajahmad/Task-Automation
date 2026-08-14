# TCP/XML Task Automation

A Python-based client-server application that demonstrates **TCP socket communication, XML-based messaging, subprocess execution, and basic task automation**.

The system allows a client to send a structured XML request to a server. The server reads the requested operation, validates the provided arguments, executes the corresponding task, and returns the result as an XML response.

---

## Project Overview

This project was created to demonstrate how two applications can communicate over a network using TCP sockets.

The client reads a request from an XML file and sends it to the server.

The server then:

1. Receives the request
2. Parses the XML
3. Identifies the requested operation
4. Validates the arguments
5. Executes the corresponding task
6. Generates an XML response
7. Sends the result back to the client

The client receives the response, extracts the result, and displays it to the user.

---

## Features

* TCP client-server communication
* XML request parsing
* XML response generation
* Command-line file input
* UTF-8 network communication
* Input validation
* Error handling
* External script execution using `subprocess`
* Support for multiple operations

---

## Supported Operations

The server currently supports three mathematical operations.

| Operation | Required Arguments | Description                                           |
| --------- | -----------------: | ----------------------------------------------------- |
| `square`  |                  1 | Calculates the square of a number                     |
| `sum`     |          1 or more | Calculates the sum of the provided numbers            |
| `gcd`     |                  2 | Calculates the greatest common divisor of two numbers |

---

## Architecture

```text
XML Request File
       │
       ▼
   client.py
       │
       │ TCP Connection
       │ Port 5000
       ▼
   server.py
       │
       ▼
   Parse XML
       │
       ▼
Validate Method
and Arguments
       │
       ▼
Execute Task
       │
       ▼
Generate XML
Response
       │
       ▼
   client.py
       │
       ▼
 Display Result
```

---

## Technologies Used

* Python 3
* TCP/IP
* Python `socket` module
* XML
* `xml.etree.ElementTree`
* Python `subprocess`
* Command-line arguments
* Shell scripting

---

## Repository Structure

```text
Task-Automation/
│
├── Server-Client/
│   ├── client.py
│   └── server.py
│
└── README.md
```

---

## XML Request Format

The client sends requests using XML.

A request contains:

* A `method`
* One or more `arg` elements

---

## Square Example

Request:

```xml
<envelope>
    <method>square</method>
    <arg>5</arg>
</envelope>
```

The server processes:

```text
5 × 5
```

and returns:

```text
25
```

---

## Sum Example

Request:

```xml
<envelope>
    <method>sum</method>
    <arg>5</arg>
    <arg>10</arg>
    <arg>15</arg>
</envelope>
```

The expected result is:

```text
30
```

---

## Greatest Common Divisor Example

Request:

```xml
<envelope>
    <method>gcd</method>
    <arg>24</arg>
    <arg>18</arg>
</envelope>
```

The expected result is:

```text
6
```

---

## XML Response Format

The server returns the result using XML.

Example:

```xml
<envelope>
    <result>25</result>
</envelope>
```

The client parses the response and prints the value inside the `result` element.

---

## Communication Flow

The client-server workflow operates as follows:

1. The server creates a TCP socket.
2. The server binds to port `5000`.
3. The server waits for incoming client connections.
4. The client reads an XML request file.
5. The client connects to the server.
6. The XML request is encoded using UTF-8.
7. The client sends the request.
8. The server receives the XML data.
9. The server parses the request.
10. The requested method is identified.
11. The arguments are validated.
12. The corresponding task is executed.
13. The result is placed inside an XML response.
14. The server sends the response to the client.
15. The client parses and displays the result.

---

## Running the Project

### Prerequisites

You will need:

* Python 3
* A terminal or command prompt
* A system capable of executing the scripts used by the server

---

## 1. Start the Server

Navigate to the server directory:

```bash
cd Server-Client
```

Run:

```bash
python server.py
```

The server listens on:

```text
0.0.0.0:5000
```

---

## 2. Create an XML Request

Create a file such as:

```text
request.xml
```

Example:

```xml
<envelope>
    <method>square</method>
    <arg>8</arg>
</envelope>
```

---

## 3. Run the Client

Open another terminal and navigate to the same directory.

Run:

```bash
python client.py request.xml
```

The client connects to:

```text
127.0.0.1:5000
```

The request is sent to the server and the returned result is displayed in the terminal.

---

## Validation

The server validates both the requested method and the number of supplied arguments.

Examples of validation include:

### Missing Method

```text
Invalid request: missing method
```

### Unsupported Method

```text
Invalid Method
```

### Incorrect Square Arguments

```text
square needs 1 argument
```

### Incorrect GCD Arguments

```text
gcd needs 2 arguments
```

### Invalid XML

```text
Invalid XML
```

This prevents malformed requests from being processed as valid operations.

---

## Subprocess Execution

The server uses Python's `subprocess` module to execute predefined operations.

The implementation references shell scripts for the supported tasks, including:

```text
square.sh
sum.sh
gcd.sh
```

These scripts perform the requested calculation and return the result to the Python server.

> If these scripts are not included in the repository, they must be added before the related operations can execute successfully.

---

## Security Considerations

This project was developed as an **educational networking exercise** and is intended primarily for local use.

The server currently binds to:

```text
0.0.0.0
```

which means it may be reachable from other devices on the same network depending on firewall settings.

A production implementation should include additional protections such as:

* Authentication
* Authorization
* TLS encryption
* Stronger input validation
* Rate limiting
* Request logging
* Network restrictions
* Process isolation
* Command allowlisting

The server should never allow untrusted clients to provide arbitrary commands for execution.

---

## Skills Demonstrated

This project demonstrates experience with:

* Python programming
* Client-server architecture
* TCP sockets
* Network ports
* XML parsing
* XML generation
* UTF-8 encoding and decoding
* Command-line arguments
* File handling
* Subprocess execution
* Input validation
* Error handling
* Remote task execution
* Separation of client and server responsibilities

---

## Project Scope

This project was created for educational purposes to demonstrate networking and task automation concepts.

It is not intended to be deployed as a public production service without additional security controls and infrastructure.

---

## Status

**Completed Educational Networking & Task Automation Project**
