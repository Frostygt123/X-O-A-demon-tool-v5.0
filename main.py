import os
import subprocess
import time
import platform
import socket
import getpass

CLEAR = 'cls' if platform.system() == 'Windows' else 'clear'

# --- UTILITIES ---
def clear_screen():
    os.system(CLEAR)

def run_cmd(command):
    try:
        result = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
        return result.decode(errors='ignore')
    except subprocess.CalledProcessError as e:
        return f"Error:\n{e.output.decode(errors='ignore')}"
    except Exception as e:
        return f"Error:\n{str(e)}"

def print_tiny_art():
    print("               ______        ______\033[95m\033[0m")
    print("/\_\_\_\      /\  __ \      /\  __ \   \033[95m\033[0m")
    print("\\/_/\_\/_    \ \ \/\ \     \ \  __ \  033[95m\033[0m")
    print("\  /\_\/\_\    \ \_____\     \ \_\ \_\ 033[95m\033[0m")
    print("\  \/_/\/_/     \/_____/      \/_/\/_/ 033[95m\033[0m")
    print("\033[90m X O A ' S - DEMON TOOL V5 \033[0m\n")

def print_boxed_menu(title, options):
    max_len = max(len(title), *(len(opt) for opt in options)) + 2
    print("┌" + "─" * max_len + "┐")
    print("│" + title.center(max_len) + "│")
    print("├" + "─" * max_len + "┤")
    for opt in options:
        print("│ " + opt.ljust(max_len - 1) + "│")
    print("└" + "─" * max_len + "┘\n")

def pause():
    input("\nPress Enter to continue...")

# === CORE MENUS (from your original code, shortened for clarity here) ===

def nmap_scanner():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Full TCP Port Scan",
            "2. Stealth SYN Scan",
            "3. OS & Service Detection",
            "4. Aggressive All-Port Scan",
            "5. Save Report to File",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[NMAP SCANNER MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        target = input("Enter target IP or domain: ").strip()
        commands = {
            '1': f"nmap -Pn {target}",
            '2': f"nmap -sS {target}",
            '3': f"nmap -A {target}",
            '4': f"nmap -p- {target}",
            '5': f"nmap -A {target}"
        }
        output = run_cmd(commands.get(choice, ""))
        print(output)
        if choice == '5':
            filename = f"nmap_scan_{target.replace('.', '_')}.txt"
            with open(filename, "w") as f:
                f.write(output)
            print(f"Scan saved to {filename}")
        pause()

def live_pinger():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Continuous Ping",
            "2. Custom Ping (count, size, interval)",
            "3. Packet Loss Check",
            "4. Jitter Test",
            "5. Save Ping Log",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[PING MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        target = input("Enter target IP or domain: ").strip()
        if choice == '1':
            # Continuous ping
            if platform.system() == 'Windows':
                os.system(f"ping -t {target}")
            else:
                os.system(f"ping {target}")
            pause()
        else:
            # For other choices, get custom parameters
            try:
                packets_num = int(input("Number of packets to send (default 4): ") or 4)
            except:
                packets_num = 4
            try:
                packet_size = int(input("Packet size in bytes (default 32): ") or 32)
            except:
                packet_size = 32
            try:
                interval_ms = float(input("Interval between packets in ms (default 1000): ") or 1000)
            except:
                interval_ms = 1000
            # Prepare ping command depending on platform
            interval_s = interval_ms / 1000
            output = ""
            if platform.system() == 'Windows':
                # Windows ping does not support interval and size in same way, using size (-l), count (-n)
                cmd = f"ping -n {packets_num} -l {packet_size} {target}"
                output = run_cmd(cmd)
            else:
                # Linux/macOS supports -c, -s and -i
                cmd = f"ping -c {packets_num} -s {packet_size} -i {interval_s} {target}"
                output = run_cmd(cmd)
            if choice == '2':
                print(output)
            elif choice == '3':
                print(output)
                # Simple packet loss extraction from ping output
                loss_line = ""
                for line in output.splitlines():
                    if "packet loss" in line:
                        loss_line = line.strip()
                        break
                if loss_line:
                    print(f"Packet Loss Info: {loss_line}")
            elif choice == '4':
                # Jitter estimate from ping times (simple)
                import re
                times = []
                for line in output.splitlines():
                    m = re.search(r'time[=<]([\d\.]+) ?ms', line)
                    if m:
                        times.append(float(m.group(1)))
                if len(times) > 1:
                    diffs = [abs(times[i+1]-times[i]) for i in range(len(times)-1)]
                    avg_jitter = sum(diffs) / len(diffs)
                    print(f"Approximate Jitter: {avg_jitter:.2f} ms")
                else:
                    print("Not enough data to calculate jitter.")
                print(output)
            elif choice == '5':
                filename = f"ping_log_{target.replace('.', '_')}.txt"
                with open(filename, "w") as f:
                    f.write(output)
                print(output)
                print(f"Ping log saved to {filename}")
            pause()

def geo_lookup():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Hostname Lookup",
            "2. IP from Hostname",
            "3. ASN Lookup (using whois)",
            "4. Geolocation Lookup (using ipinfo.io)",
            "5. Save Output",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[GEOLOCATION MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        target = input("Enter IP or domain: ").strip()
        output = ""
        if choice == '1':
            try:
                output = socket.gethostbyaddr(target)[0]
            except Exception as e:
                output = f"Error: {e}"
        elif choice == '2':
            try:
                output = socket.gethostbyname(target)
            except Exception as e:
                output = f"Error: {e}"
        elif choice == '3':
            # Whois for ASN info
            output = run_cmd(f"whois {target}")
        elif choice == '4':
            # ipinfo.io public API
            try:
                import urllib.request, json
                with urllib.request.urlopen(f"https://ipinfo.io/{target}/json") as url:
                    data = json.loads(url.read().decode())
                output = json.dumps(data, indent=4)
            except Exception as e:
                output = f"Error fetching geolocation: {e}"
        elif choice == '5':
            filename = f"geo_info_{target.replace('.', '_')}.txt"
            with open(filename, "w") as f:
                f.write(output)
            print(f"Geolocation info saved to {filename}")
        print(output)
        pause()

def reverse_ip():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Resolve Hostname from IP",
            "2. MX Record Lookup",
            "3. Subdomain Lookup (Basic)",
            "4. Port Service Version Detection",
            "5. Save Output",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[REVERSE IP / DOMAIN MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        target = input("Enter IP or domain: ").strip()
        output = ""
        if choice == '1':
            try:
                output = socket.gethostbyaddr(target)[0]
            except Exception as e:
                output = f"Error: {e}"
        elif choice == '2':
            output = run_cmd(f"nslookup -query=mx {target}")
        elif choice == '3':
            # Basic subdomain lookup with hardcoded list (demo)
            subdomains = ['www', 'mail', 'ftp', 'test', 'dev']
            found = []
            for sub in subdomains:
                try:
                    full = f"{sub}.{target}"
                    ip = socket.gethostbyname(full)
                    found.append(f"{full} -> {ip}")
                except:
                    pass
            output = "\n".join(found) if found else "No subdomains found with the basic list."
        elif choice == '4':
            output = run_cmd(f"nmap -sV {target}")
        elif choice == '5':
            filename = f"reverse_info_{target.replace('.', '_')}.txt"
            with open(filename, "w") as f:
                f.write(output)
            print(f"Reverse info saved to {filename}")
        print(output)
        pause()

# === Additional menus you asked (File System, Network, User Info, Crypto) ===

def file_system_utilities_menu():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. List Current Directory Files",
            "2. Show Disk Usage",
            "3. Find Large Files (>10MB) in Current Directory",
            "4. Show File Permissions (Current Directory)",
            "5. Show Hidden Files",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[FILE SYSTEM UTILITIES MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        output = ""
        try:
            if choice == '1':
                cmd = "dir" if platform.system() == 'Windows' else "ls -lah"
                output = run_cmd(cmd)
            elif choice == '2':
                if platform.system() == 'Windows':
                    output = run_cmd("wmic logicaldisk get size,freespace,caption")
                else:
                    output = run_cmd("df -h")
            elif choice == '3':
                if platform.system() == 'Windows':
                    output = run_cmd('powershell "Get-ChildItem -Path . -Recurse | Where-Object {$_.Length -gt 10485760} | Select-Object FullName, Length"')
                else:
                    output = run_cmd("find . -type f -size +10M -exec ls -lh {} \\;")
            elif choice == '4':
                cmd = "powershell \"Get-Acl . | Format-List\"" if platform.system() == 'Windows' else "ls -l"
                output = run_cmd(cmd)
            elif choice == '5':
                cmd = "dir /A:H" if platform.system() == 'Windows' else "ls -d .?*"
                output = run_cmd(cmd)
            else:
                output = "Invalid choice."
        except Exception as e:
            output = f"Error: {e}"
        print(output)
        pause()

def network_utilities_menu():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Display Current IP Addresses",
            "2. Display Active Network Connections",
            "3. Show Open Listening Ports",
            "4. Test DNS Resolution",
            "5. Show Default Gateway",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[NETWORK UTILITIES MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        output = ""
        try:
            if choice == '1':
                output = run_cmd("ipconfig" if platform.system() == 'Windows' else "ip addr show")
            elif choice == '2':
                # Prefer ss if available, else netstat
                if platform.system() == 'Windows':
                    output = run_cmd("netstat -an")
                else:
                    output = run_cmd("ss -tunap") or run_cmd("netstat -tunap")
            elif choice == '3':
                if platform.system() == 'Windows':
                    output = run_cmd("netstat -an | findstr LISTENING")
                else:
                    output = run_cmd("ss -ltnp") or run_cmd("netstat -ltnp")
            elif choice == '4':
                domain = input("Enter domain for DNS test: ").strip()
                output = run_cmd(f"nslookup {domain}")
            elif choice == '5':
                if platform.system() == 'Windows':
                    output = run_cmd("ipconfig | findstr /i \"Default Gateway\"")
                else:
                    output = run_cmd("ip route | grep default")
            else:
                output = "Invalid choice."
        except Exception as e:
            output = f"Error: {e}"
        print(output)
        pause()

def user_account_info_menu():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Current Logged In User",
            "2. List All Users (Local)",
            "3. Show User Groups",
            "4. Last Login Info",
            "5. User Environment Variables",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[USER ACCOUNT INFO MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        output = ""
        try:
            if choice == '1':
                output = run_cmd("whoami")
            elif choice == '2':
                output = run_cmd("net user") if platform.system() == 'Windows' else run_cmd("cut -d: -f1 /etc/passwd")
            elif choice == '3':
                if platform.system() == 'Windows':
                    output = run_cmd("net user %username% | findstr /B /C:\"Local Group Memberships\"")
                else:
                    output = run_cmd("groups")
            elif choice == '4':
                output = "Last login info not available on Windows." if platform.system() == 'Windows' else run_cmd("last -n 5")
            elif choice == '5':
                output = "\n".join(f"{k}={v}" for k,v in os.environ.items())
            else:
                output = "Invalid choice."
        except Exception as e:
            output = f"Error: {e}"
        print(output)
        pause()

def crypto_tools_menu():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Generate Random Hex String",
            "2. Hash a String (MD5)",
            "3. Hash a String (SHA256)",
            "4. Base64 Encode",
            "5. Base64 Decode",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[CRYPTO TOOLS MENU]", options)
        choice = input("Select an option: ").strip()
        import base64
        import hashlib
        import random
        import string

        if choice == '0': break
        if choice == '1':
            length = input("Enter length of hex string (default 16): ").strip()
            try:
                length = int(length)
            except:
                length = 16
            rand_bytes = os.urandom(length)
            print(rand_bytes.hex())
        elif choice in ['2', '3']:
            s = input("Enter string to hash: ")
            if choice == '2':
                print(hashlib.md5(s.encode()).hexdigest())
            else:
                print(hashlib.sha256(s.encode()).hexdigest())
        elif choice == '4':
            s = input("Enter string to encode: ")
            encoded = base64.b64encode(s.encode()).decode()
            print(encoded)
        elif choice == '5':
            s = input("Enter base64 string to decode: ")
            try:
                decoded = base64.b64decode(s).decode()
                print(decoded)
            except Exception as e:
                print(f"Error decoding base64: {e}")
        else:
            print("Invalid choice.")
        pause()

# === New Nmap Menus (3 menus, 5 options each) ===

def nmap_udp_scans():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. UDP Scan Top 100 Ports",
            "2. UDP Scan Specific Ports",
            "3. UDP Scan with Version Detection",
            "4. UDP Scan with Script Discovery",
            "5. UDP Scan All Ports",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[NMAP UDP SCANS MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        target = input("Enter target IP or domain: ").strip()
        output = ""
        if choice == '1':
            output = run_cmd(f"nmap -sU --top-ports 100 {target}")
        elif choice == '2':
            ports = input("Enter UDP ports (comma-separated, e.g. 53,123): ").strip()
            output = run_cmd(f"nmap -sU -p {ports} {target}")
        elif choice == '3':
            output = run_cmd(f"nmap -sU -sV {target}")
        elif choice == '4':
            output = run_cmd(f"nmap -sU --script=discovery {target}")
        elif choice == '5':
            output = run_cmd(f"nmap -sU -p- {target}")
        else:
            output = "Invalid choice."
        print(output)
        pause()

def nmap_script_categories():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Default Scripts",
            "2. Vulnerability Scripts",
            "3. Auth Scripts",
            "4. Discovery Scripts",
            "5. Exploit Scripts",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[NMAP SCRIPT CATEGORIES MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        target = input("Enter target IP or domain: ").strip()
        scripts = {
            '1': "default",
            '2': "vuln",
            '3': "auth",
            '4': "discovery",
            '5': "exploit"
        }
        script = scripts.get(choice, "")
        if not script:
            print("Invalid choice.")
        else:
            output = run_cmd(f"nmap --script={script} {target}")
            print(output)
        pause()

def nmap_timing_performance():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Paranoid (Very Slow, Stealthy)",
            "2. Sneaky",
            "3. Polite",
            "4. Normal (Default)",
            "5. Aggressive (Fast)",
            "0. Return to Main Menu"
        ]
        print_boxed_menu("[NMAP TIMING & PERFORMANCE MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        target = input("Enter target IP or domain: ").strip()
        timings = {
            '1': "-T0",
            '2': "-T1",
            '3': "-T2",
            '4': "-T3",
            '5': "-T4"
        }
        timing = timings.get(choice, "")
        if not timing:
            print("Invalid choice.")
        else:
            output = run_cmd(f"nmap {timing} {target}")
            print(output)
        pause()

# === PASSWORD PROTECTION ===

def password_prompt():
    clear_screen()
    print_tiny_art()
    PASSWORD = "WE SEE ALL"
    attempt = getpass.getpass("Enter password to access: ")
    if attempt.strip().upper() != PASSWORD:
        print("Incorrect password. Exiting.")
        time.sleep(2)
        exit()

# === MAIN MENU ===

def main_menu():
    while True:
        clear_screen()
        print_tiny_art()
        options = [
            "1. Nmap Scanner",
            "2. Live Pinger",
            "3. Geolocation Lookup",
            "4. Reverse IP / Domain Lookup",
            "5. File System Utilities",
            "6. Network Utilities",
            "7. User Account Info",
            "8. Crypto Tools",
            "9. Nmap UDP Scans",
            "10. Nmap Script Categories",
            "11. Nmap Timing & Performance",
            "0. Exit"
        ]
        print_boxed_menu("[MAIN MENU]", options)
        choice = input("Select an option: ").strip()
        if choice == '0': break
        elif choice == '1':
            nmap_scanner()
        elif choice == '2':
            live_pinger()
        elif choice == '3':
            geo_lookup()
        elif choice == '4':
            reverse_ip()
        elif choice == '5':
            file_system_utilities_menu()
        elif choice == '6':
            network_utilities_menu()
        elif choice == '7':
            user_account_info_menu()
        elif choice == '8':
            crypto_tools_menu()
        elif choice == '9':
            nmap_udp_scans()
        elif choice == '10':
            nmap_script_categories()
        elif choice == '11':
            nmap_timing_performance()
        else:
            print("Invalid choice.")
            pause()

# === ENTRY POINT ===
if __name__ == "__main__":
    password_prompt()
    main_menu()
    print("Thank you for using WE SEE ALL V5. Goodbye!")
