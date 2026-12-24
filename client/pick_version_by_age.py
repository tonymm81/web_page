import sys
from datetime import datetime, timedelta

def is_valid_package(line):
    return '├──' in line

def parse_line(line):
    parts = line.split('├──')
    if len(parts) > 1:
        package_name = parts[1].strip()
        return package_name
    return None

def get_outdated_packages(cutoff_date, node_modules_path):
    outdated_packages = []
    with open(node_modules_path, 'r') as file:
        for line in file:
            if is_valid_package(line):
                package_name = parse_line(line)
                if package_name:
                    outdated_packages.append(package_name.split('@')[0].strip())
    return outdated_packages

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 pick_version_by_age.py <cutoff_date>")
        sys.exit(1)

    cutoff_date_str = sys.argv[1]
    cutoff_date = datetime.strptime(cutoff_date_str, '%Y-%m-%d')
    node_modules_path = 'node_modules.txt'

    outdated_packages = get_outdated_packages(cutoff_date, node_modules_path)
    for package in outdated_packages:
        print(package)
