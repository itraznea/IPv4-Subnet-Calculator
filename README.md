# IPv4 Subnetting Calculator (Pure Code, No Libraries)

A pure Python IPv4 subnetting calculator with no external dependencies. This project was developed entirely from scratch as a practical exercise to deeply understand **Cisco CCNA** networking concepts and bit-level data manipulation.

## What Makes This Project Special?
This tool calculates subnet information for an IPv4 address and prefix length (CIDR notation).
Unlike most subnet calculators that rely on Python's built-in `ipaddress` library, this tool is built using **pure code**. All decimal-to-binary conversions, string slicing for network boundaries, and IP incrementing/decrementing logic were implemented manually using custom algorithms.

## Features & Outputs
The program takes any IPv4 address in CIDR notation (e.g., `192.168.1.50/24`) as input and instantly generates a complete, clean-aligned technical report:
*   **IPv4 address validation**
*   **Network Address** The starting address identifying the subnet.
*   **Broadcast Address** The final address used to send data to all hosts.
*   **First Usable Host Address** The first IP assignable to a device.
*   **Last Usable Host Address** The last IP assignable to a device.
*   **Netmask Address** The standard subnet mask in dotted-decimal format.
*   **Wildcard Mask** The inverse mask used for Cisco ACLs and OSPF configurations.
*   **Prefix length validation (0-32)** The official CCNA terminology for the CIDR notation slash-value.
*   **Total Usable Hosts** Exact count of assignable IPs, including safe handling of edge cases like `/31` and `/32`.

## Python Concepts Applied
This script implements clean and highly optimized programming practices:
*   **List Comprehensions:** Used for fast octet parsing and data conversion.
*   **String Slicing (`[:]`):** Leveraged to handle automated bit manipulation without redundant loops.
*   **Memory Efficiency:** Iteration is optimized using `.items()` on dictionaries to fetch keys and values simultaneously, preventing costly repeated memory lookups.
*   **Self-Defensive Design:** Comprehensive input validation at the "front gate" prevents runtime crashes from malformed inputs.

## How to Run
Ensure you have Python installed, open your terminal in the project directory, and execute:
```bash
python subnet\_calculator.py
```
