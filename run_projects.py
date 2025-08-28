#!/usr/bin/env python3
#installation
# pip install selenium,pip install webdriver-manager,pip install pyfiglet

import subprocess
import time
import webbrowser
import os
import pyfiglet
import shutil
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException


FRONTEND_PATH = "/home/finstein-emp/Documents/Project/NOQU/noqu-client"
BACKEND_PATH = "/home/finstein-emp/Documents/Project/NOQU/noqu-server"
MOBILE_PATH = '/home/finstein-emp/Documents/Project/NOQU/noqumobile'

CODE_OPEN_CMD = "code ." 
FRONTEND_COMMAND = "ng s -o"       
BACKEND_COMMAND = "npm run start:dev" 
MOBILE_COMMAND = "ionic serve"      

LINKS_TO_OPEN = [
    "https://teams.microsoft.com/v2/",  #teams
    "https://hrms.finstein.ai/Admin/UserHomeScreen",  # HRMS
    "https://taskswift.finstein.ai/home" ,  # taskSwift
    "https://finsteinadvizory-my.sharepoint.com/:x:/g/personal/divyapriya_s_finstein_ai/ET7hbxEimR9DmsM0PTb2XuMBcq0hULe8GT2ZA1OD778KdA?wdOrigin=TEAMS-WEB.p2p_ns.rwc&wdExp=TEAMS-TREATMENT&wdhostclicktime=1732360844118&web=1",#excel
    "https://outlook.office365.com/mail/" #outlook
]

def initialize_driver():
    """Initialize WebDriver."""
    try:
        driver = webdriver.Chrome()  # Add path to ChromeDriver if not in PATH
        driver.maximize_window()
        return driver
    except Exception as e:
        print(f"Error initializing WebDriver: {e}")
        raise

def run_in_split_terminal(command, working_dir, terminal_title):
    """
    Run a command in a new terminal split, ensuring the terminal doesn't close on Ctrl + C.
    """
    try:
        subprocess.Popen(
            [
                "gnome-terminal",
                "--tab",
                "--title",
                terminal_title,
                "--working-directory",
                working_dir,
                "--",
                "bash",
                "-c",
                (
                    f"trap 'echo \"Ctrl+C detected. Press Enter to close or run another command.\";' SIGINT; "
                    f"{command}; echo 'Press Enter to close the terminal...'; read; exec bash"
                )
            ]
        )
        print(f"Started process: {command} in {working_dir} with terminal title: {terminal_title}")
    except Exception as e:
        print(f"Error starting {command} in terminal: {e}")


def run_command(command, working_dir):
    """
    Run a command in the current terminal without opening a new one.
    """
    try:
        print(f"Running: {command} in {working_dir}")
        subprocess.run(command, shell=True, cwd=working_dir, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command} in {working_dir}: {e}")


def print_success_message():

    terminal_size = shutil.get_terminal_size()
    max_width = terminal_size.columns
    success_text = pyfiglet.figlet_format("SUCCESS!", width=max_width, justify="center")
    print("\033[92m" + success_text + "\033[0m")  
    message = "🎉 Everything ran smoothly! 🎉"
    sub_message = "🙌 Hey bro! Start your work! 🙌"
    print("\033[93m" + message.center(max_width) + "\033[0m") 
    print("\033[94m" + sub_message.center(max_width) + "\033[0m")  


def open_links(links):
    """
    Open the specified links in the default web browser.
    """
    for link in links:
        try:
            webbrowser.open(link)
            print(f"Opened link: {link}")
        except Exception as e:
            print(f"Error opening link {link}: {e}")


def print_automation_starting():
    terminal_size = shutil.get_terminal_size()
    max_width = terminal_size.columns
    starting_text = pyfiglet.figlet_format("Automation", font="big", width=max_width)
    starting_text += pyfiglet.figlet_format("Starting", font="digital", width=max_width)
    loading_states = ["|", "/", "-", "\\"]
    os.system('clear' if os.name == 'posix' else 'cls') 
    print("\033[97m" + starting_text + "\033[0m")  
    print("\033[97m" + "Please wait...".center(max_width) + "\033[0m")
    for _ in range(10): 
        for state in loading_states:
            print("\033[97m" + f"Loading {state}".center(max_width) + "\033[0m", end="\r")
            time.sleep(0.1)
    os.system('clear' if os.name == 'posix' else 'cls')
    print("\n\033[97m🎉 Automation is ready to go! 🎉\033[0m\n")

def ask_user_confirmation(message):
    while True:
        response = input(f"{message} (yes/no): ").strip().lower()
        if response in ['yes', 'no']:
            return response == 'yes'
        print("Invalid input. Please enter 'yes' or 'no'.")

            
def login_to_Hrms(driver, username, password):
    """Perform login to the NOQU application."""
    try:
        driver.get("https://hrms.finstein.ai/")
        wait = WebDriverWait(driver, 50)

        username_field = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='loginId']")))
        password_field = driver.find_element(By.XPATH, "//input[@id='password']")
        username_field.send_keys(username)
        password_field.send_keys(password)

        login_button = driver.find_element(By.XPATH, "//button[@id='btn-login']")
        login_button.click()

        wait.until(EC.url_changes("https://hrms.finstein.ai/"))
        View_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Regularize']")))
        # View_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='btnSubmit_checkin']")))
        View_button.click()
        time.sleep(10)
        print("Login and navigation successful.")
        print_success_message()
    except Exception as e:
        print(f"Error during login: {e}")
        driver.save_screenshot("login_error.png")
        raise
    
    

def main():
    print_automation_starting()
    run_in_split_terminal(CODE_OPEN_CMD, FRONTEND_PATH,"Frontend_code")
    time.sleep(2) 
    run_command(CODE_OPEN_CMD, BACKEND_PATH)
    time.sleep(2)  
    run_command(CODE_OPEN_CMD, MOBILE_PATH)
    time.sleep(2) 
    time.sleep(5)
    run_in_split_terminal(FRONTEND_COMMAND, FRONTEND_PATH, "Frontend")
   
    run_in_split_terminal(BACKEND_COMMAND, BACKEND_PATH, "Backend")

    if ask_user_confirmation("Do you want to open in chrome links?"):
     open_links(LINKS_TO_OPEN)

    username = os.getenv("NOQU_USERNAME", "santhosh.n@finstein.ai")
    password = os.getenv("NOQU_PASSWORD", "@889aPYe")

    if ask_user_confirmation("Do you want to log in to HRMS?"):
        driver = initialize_driver()  # Initialize WebDriver
        try:
            login_to_Hrms(driver, username, password)  # Perform login
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Ensure the browser is closed after execution
            driver.quit()

if __name__ == "__main__":
    main()
