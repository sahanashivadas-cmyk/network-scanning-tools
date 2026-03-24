import subprocess
import re
import platform

def get_arp_table():
    os_type = platform.system().lower()

    if os_type == "windows":
        cmd = ["arp", "-a"]
    else:
        cmd = ["arp", "-a"]

    result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True)
    return result.stdout


def parse_arp(output):
    pattern = r'(\d+\.\d+\.\d+\.\d+)[^\n]*?(([a-fA-F0-9]{2}[:\-]){5}[a-fA-F0-9]{2})'
    matches = re.findall(pattern, output)

    return matches


def display(results):
    print("\nIP Address\t\tMAC Address")
    print("----------------------------------------")

    for match in results:
        print(f"{match[0]}\t{match[1]}")

    print("\nTotal entries:", len(results))


if __name__ == "__main__":
    print("=== ARP Scanner ===")

    output = get_arp_table()
    results = parse_arp(output)

    display(results)
