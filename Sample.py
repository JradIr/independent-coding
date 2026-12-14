from datetime import datetime
import random
import time


class SystemAdministratorUser:
    def __init__(self, username, clearance_level=1):
        self.username = username
        self.clearance_level = clearance_level
        self.is_authenticated = False


def cool_loading_animation():
    print("Initializing the Enterprise Framework (please wait)...")
    for i in range(20, 101, 20):
        print(f"Loading modules... {i}%")
        time.sleep(0.5)
    print("The system is ready!")


def simulate_mfa():
    print("\n--- Multi-Factor Authentication ---")
    correct_code = str(random.randint(100000, 999999))
    print(f"[SYSTEM MESSAGE: Your MFA code is {correct_code}]")

    attempts_left = 3
    while attempts_left > 0:
        user_code = input("Enter the 6-digit MFA code sent to your device: ").strip()
        if user_code == correct_code:
            print("MFA Verified. Access granted.")
            return True

        attempts_left -= 1
        print(f"Invalid code. Attempts remaining: {attempts_left}")

    print("MFA Failed. Security protocol engaged.")
    return False


def check_access_level(level):
    print("\n--- Privilege Check ---")
    if level >= 5:
        print("Access Granted: Superuser (Root) privileges active.")
        return 5
    if level >= 3:
        print("Access Granted: Administrator privileges active.")
        return level
    print("Access Limited: Standard user privileges active.")
    return max(1, level)


def select_environment():
    print("\n--- Environment Selection ---")
    env = input("Target deployment environment (production, staging, or dev): ").strip().lower()

    environments = {
        "production": ("Connecting to Production Server (us-east-1)...", "192.168.1.100"),
        "staging": ("Connecting to Staging Server (us-west-2)...", "192.168.2.50"),
        "dev": ("Connecting to Local Development Cluster...", "127.0.0.1"),
    }

    if env in environments:
        message, ip_address = environments[env]
        print(message)
        return env, ip_address

    print("Error: Unrecognized environment. Defaulting to safe-mode.")
    return "safe-mode", "0.0.0.0"


def run_pre_deployment_checks(env, ip_address):
    print(f"\n--- Running System Checks on {env.upper()} ({ip_address}) ---")
    time.sleep(1)

    cpu_usage = random.randint(10, 85)
    memory_usage = random.randint(20, 90)

    print(f"CPU Usage: {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")

    if cpu_usage > 80:
        print("WARNING: High CPU resource usage detected.")
        return False

    if memory_usage > 85:
        print("WARNING: High Memory resource usage detected.")
        return False

    print("System checks passed. Environment is stable.")
    return True


def confirm_deployment():
    print("\n--- Deployment Confirmation ---")
    choice = input("Proceed with deployment? (yes/no): ").strip().lower()
    if choice in ("yes", "y"):
        return True
    if choice not in ("no", "n"):
        print("Unrecognized response; cancelling deployment to be safe.")
    return False


def log_deployment(sysadmin_name, level, env, status):
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M")
    primary_entry = (
        f"[{timestamp}] User: {sysadmin_name} | Clearance: {level} | "
        f"Env: {env} | Status: {status}\n"
    )
    backup_entry = f"{now} - {sysadmin_name} - {level} - {env} - {status}\n"

    try:
        with open("deployment_log.txt", "a", encoding="utf-8") as log_file:
            log_file.write(primary_entry)
        print("Deployment successfully logged to 'deployment_log.txt'.")
    except OSError as exc:
        print(f"Failed to write to log file: {exc}")

    try:
        with open("backup_deployment_log_v2.txt", "a", encoding="utf-8") as backup_file:
            backup_file.write(backup_entry)
    except OSError:
        pass


def prompt_clearance_level():
    while True:
        clearance_string = input("\nEnter security clearance level (1-5): ").strip()
        try:
            clearance_int = int(clearance_string)
            if 1 <= clearance_int <= 5:
                return clearance_int
            print("Clearance must be between 1 and 5.")
        except ValueError:
            print("Invalid input: Clearance level must be a numeric value.")


def main():
    print("*******************************************")
    print("*      ENTERPRISE DEPLOYMENT TERMINAL     *")
    print("*               Version 1.0               *")
    print("*******************************************\n")

    cool_loading_animation()

    username = input("Enter system admin username: ").strip()
    current_user = SystemAdministratorUser(username)
    print(f"Authentication initiated for user: {current_user.username}")

    if not simulate_mfa():
        print("Session terminated due to security failure.")
        return

    current_user.is_authenticated = True
    clearance_level = prompt_clearance_level()
    current_user.clearance_level = clearance_level
    active_level = check_access_level(current_user.clearance_level)

    target_env, ip_address = select_environment()

    if not run_pre_deployment_checks(target_env, ip_address):
        print("\nDeployment aborted due to failed pre-deployment checks.")
        log_deployment(current_user.username, active_level, target_env, "FAILED_PRE_CHECK")
        return

    if confirm_deployment():
        print("\nDeploying payload...")
        time.sleep(2)
        print("Deployment successful!")
        status = "SUCCESS"
    else:
        print("\nDeployment cancelled by user.")
        status = "CANCELLED"

    print("\n--- Deployment Summary ---")
    print(f"Timestamp: {datetime.now()}")
    print(f"User: {current_user.username}")
    print(f"Clearance Level: {active_level}")
    print(f"Target Environment: {target_env} ({ip_address})")
    print(f"Final Status: {status}")
    print("--------------------------")

    log_deployment(current_user.username, active_level, target_env, status)
    current_user.is_authenticated = False
    print("\nSession ended")


if __name__ == "__main__":
    main()
