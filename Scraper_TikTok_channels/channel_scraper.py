from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
import pyautogui
import numpy as np
import os
import subprocess
import csv
import keyboard

# CONSTS #
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
helper_file = "helper_channel.js"
user_data_dir = r"C:\ChromeDebugProfile"

port = "9222"
rows = [[]]
user = "name"

# VARS #

channel_urls = [
    # Enter channel urls:
    "https://www.tiktok.com/@[nickname]"
]


# FUNCS #
def main():

    driver.get(current_url)

    count = 0
    while count < 200:
        pyautogui.scroll(-10000)
        count += 1
        if keyboard.is_pressed('q'):
            print("Scrolling interrupted by user (q pressed).")
            break

        time.sleep(0.5)


    result = scrape_page(driver)
    print(result)
    if result is not None:
        print(result)
        for row in result:
            rows.append(row)
    else:
        print("Warning: scrape_page returned None, skipping appending rows.")

    with open('channel_urls_authors.csv', 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(rows)

    rows.clear() # Reset rows for the next URL

def cmd():
    if not os.path.exists(user_data_dir):
        os.makedirs(user_data_dir)

    command = [chrome_path,
           f"--remote-debugging-port={port}",
           f"--user-data-dir={user_data_dir}"]
    subprocess.Popen(command)

def piggyback():
    options = Options()
    options.debugger_address = "127.0.0.1:9222"
    driver = webdriver.Chrome(options=options)
    print('driver created')
    return driver

def scrape_page(driver):
    with open(helper_file, 'r', encoding='utf-8-sig') as f:
        js_new = f.read()
    return driver.execute_script(js_new)

def jitter(pos, mu_x=0, sigma_x=10, mu_y=0, sigma_y=10, t=1):
    x, y = pos
    target_pos = (x + np.random.normal(mu_x, sigma_x), y + np.random.normal(mu_y, sigma_y))
    pyautogui.moveTo(target_pos, duration=t)

# EXEC # 
if __name__ == '__main__':
    cmd()
    driver = piggyback()

    #for current_url in channel_urls:
    for current_url in channel_urls:
        print(f"Processing URL: {current_url}")
        main()
