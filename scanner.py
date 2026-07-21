import nmap
import csv

def scan_network(ip_range):
    scanner = nmap.PortScanner()
    print(f"Scanning {ip_range}... this may take a minute.")
    scanner.scan(hosts=ip_range, arguments='-sV -T4')

    results = []
    for host in scanner.all_hosts():
        state = scanner[host].state()
        for proto in scanner[host].all_protocols():
            ports = scanner[host][proto].keys()
            for port in ports:
                port_info = scanner[host][proto][port]
                results.append({
                    'ip': host,
                    'state': state,
                    'port': port,
                    'protocol': proto,
                    'service': port_info.get('name', ''),
                    'product': port_info.get('product', '')
                })
    return results

def save_to_csv(results, filename='scan_results.csv'):
    if not results:
        print("No open ports found.")
        return
    with open(filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    print(f"Results saved to {filename}")

if __name__ == '__main__':
    ip_range = '192.168.1.0/24'
    results = scan_network(ip_range)
    save_to_csv(results)