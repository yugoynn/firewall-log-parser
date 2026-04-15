import os

log_path = r"C:\Windows\System32\LogFiles\Firewall\pfirewall.log"

def parse_firewall_log(line):
    parts = line.split()
    if len(parts) < 8:
        return None
    
    log_data = {
        "date": parts[0],
        "time": parts[1],
        "connection": parts[2],
        "protocol": parts[3],
        "source_ip": parts[4],
        "destination_ip": parts[5],
        "source_port": parts[6],
        "destination_port": parts[7],
        "length": parts[8],
        "event": parts[-2] if len(parts) > 10 else "nothing"
    }
    return log_data

def log_firewall():
    if not os.path.exists(log_path):
        print(f"Error: Log file not found at: {log_path}")
        return
    

    filter_date = input("Enter date (YYYY-MM-DD) or leave blank: ").strip()
    start_time = input("Start Time (HH:MM:SS or HH:MM): ").strip()
    end_time = input("End Time (HH:MM:SS or HH:MM): ").strip()

    try:
        with open(log_path, 'r') as file:
            all_lines = file.readlines()
            
            if len(all_lines) <= 4:
                print("The log file exists but it is empty (only headers found).")
                return

            print(f"\n{'DATE':<12} | {'TIME':<10} | {'ACTION':<8} | {'SOURCE':<15} | {'DESTINATION':<15} | {'PORT'}")
            print("-" * 110)

            found = False
        
            for line in all_lines[4:]:
                res = parse_firewall_log(line.strip())
                
                if res:

                    match_date = not filter_date or res['date'] == filter_date
                    
                    match_time = True
                    if start_time and res['time'] < start_time:
                        match_time = False
                    if end_time and res['time'] > end_time:
                        match_time = False

                    if match_date and match_time:
                        print(f"{res['date']:<12} | {res['time']:<10} | {res['connection']:<8} | {res['source_ip']:<15} | {res['destination_ip']:<15} | {res['destination_port']} ({res['protocol']})")
                        found = True
            
            if not found:
                print(f"No records found for: Date[{filter_date}] between {start_time} and {end_time}")
                
    except PermissionError:
        print("Error: Permission denied. Please run as Administrator.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":

    log_firewall()