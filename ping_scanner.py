import subprocess
import platform
import re

def ping_host(host):
    os_type = platform.system().lower()

    if os_type == "windows":
        param = "-n"
    else:
        param = "-c"

    try:
        result = subprocess.run(
            ["ping", param, "4", host],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            print(f"\nHost: {host}")
            print("Status: Reachable")

            # Extract average time
            output = result.stdout
            match = re.search(r'Average = (\d+)ms', output)
            if not match:
                match = re.search(r'avg = (\d+\.\d+)', output)

            if match:
                print("Average Time:", match.group(1), "ms")

        else:
            print(f"\nHost: {host}")
            print("Status: Unreachable")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    print("=== Ping Scanner ===")

    choice = input("Single or multiple hosts? (s/m): ")

    if choice == "s":
        host = input("Enter IP/hostname: ")
        ping_host(host)

    else:
        hosts = input("Enter multiple IPs (comma separated): ").split(",")

        for host in hosts:
            ping_host(host.strip())
