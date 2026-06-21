def is_valid_ip(ip):
    parts = ip.split(".")

    if len(parts) != 4:
        return False
    
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
        except ValueError:
            return False
    
    return True

def is_valid_prefix(prefix):
    try:
        prefix_num = int(prefix)
        return 0 <= prefix_num <= 32
    except ValueError:
        return False

def ip_to_binary(ip):
    parts = ip.split(".")
    
    binary = ""

    for part in parts:
        num = int(part)
        binary += format(num, '08b')

    return binary

def binary_to_ip(binary_str_ip):
    parts = []

    for i in range(0, 32, 8):
        octet = binary_str_ip[i:i+8]
        parts.append(str(int(octet, 2)))
    
    return ".".join(parts)

def get_netmask(prefix):
    
    binary = '1' * prefix + '0' * (32 - prefix)

    return binary_to_ip(binary)

def get_wildcard_mask(prefix):

    binary = '0' * prefix + '1' * (32 - prefix)

    return binary_to_ip(binary)

def get_network_address(ip, prefix):

    ip_binary = ip_to_binary(ip)

    network_binary = ip_binary[0:prefix] + '0' * (32 - prefix)

    return binary_to_ip(network_binary)

def get_broadcast_address(ip, prefix):
    
    ip_binary = ip_to_binary(ip)

    broadcast_binary = ip_binary[0:prefix] + '1' * (32 - prefix)

    return binary_to_ip(broadcast_binary)

def increment_ip(ip):
    parts = [int(part) for part in ip.split(".")]

    parts[3] += 1

    for i in range(3, -1, -1):
        if parts[i] > 255:
            parts[i] = 0
            if i > 0:
                parts[i - 1] += 1

    return ".".join(map(str, parts))

def decrement_ip(ip):
    parts = [int(part) for part in ip.split(".")]

    parts[3] -= 1

    for i in range(3, -1, -1):
        if parts[i] < 0:
            parts[i] = 255
            if i > 0:
                parts[i - 1] -= 1

    return ".".join(map(str, parts))

def calculate_subnet(ip, prefix):
    network_addr = get_network_address(ip, prefix)

    broadcast_addr = get_broadcast_address(ip, prefix)

    first_usable_addr = increment_ip(network_addr)

    last_usable_addr = decrement_ip(broadcast_addr)

    netmask = get_netmask(prefix)

    wildcard = get_wildcard_mask(prefix)

    if prefix == 32:
        total_usable_hosts = '1 or 0, depends on context'
    elif prefix == 31:
        total_usable_hosts = '2'
    else:
        total_usable_hosts = str(2 ** (32 - prefix) - 2)

    results = {
        'Network Address': network_addr,
        'Broadcast Address': broadcast_addr,
        'First Usable Host Address': first_usable_addr,
        'Last Usable Host Address': last_usable_addr,
        'Netmask': netmask,
        'Wildcard': wildcard,
        'Total Usable Hosts': total_usable_hosts,
        'Prefix Length': f"/{prefix}"
    }

    return results


def display_results(results):
    # display the results in a nice format

    print("\n" + "=" * 60)
    print("IPv4 SUBNETTING CALCULATOR (Pure Code, No Libraries)")
    print("=" * 60 + "\n")
    

    for key, value in results.items():
        print(f"{key:<35}: {value}")

    print("\n" + "=" * 60)

def main():
    print("IPv4 SUBNETTING CALCULATOR (Pure Code, No Libraries)")
    print("Input Example: 192.168.1.0/24\n")

    user_input = input("Enter IP Address as shown above: ").strip()

    if '/' not in user_input:
        print("Invalid Input")
        return
    
    parts = user_input.split("/")

    if len(parts) != 2:
        print("Invalid Input")
        return
    
    ip = parts[0].strip()
    prefix = parts[1].strip()

    if not is_valid_ip(ip):
        print("Invalid IP Input")
        return

    if not is_valid_prefix(prefix):
        print("Invalid Prefix Input")
        return

    prefix = int(prefix)

    results = calculate_subnet(ip, prefix)

    display_results(results)
    
if __name__ == "__main__":
    main()