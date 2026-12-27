import argparse
import os
from urllib.parse import quote

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PROFILE_DIR = os.path.join(os.path.expanduser("~"), "wa_profile")


def send_whatsmsg(phone: str, msg: str) -> bool:
    driver = None
    try:
        options = webdriver.ChromeOptions()
        options.add_argument(f"--user-data-dir={PROFILE_DIR}")
        driver = webdriver.Chrome(options=options)

        driver.get("https://web.whatsapp.com")
        # The chat panel appears only after login
        WebDriverWait(driver, 120).until(
            EC.presence_of_element_located((By.ID, "side")))

        driver.get(f"https://web.whatsapp.com/send?phone={phone.lstrip('+')}&text={quote(msg)}")
        WebDriverWait(driver, 60).until(EC.element_to_be_clickable((
            By.CSS_SELECTOR,
            'span[data-icon="send"], span[data-icon="wds-ic-send-filled"]',
        ))).click()

        answer = input("Do you see the message with at least one tick? (y/n): ")
        return answer.strip().lower() == "y"
    except TimeoutException:
        print("Not logged in, or the chat did not load in time.")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False
    finally:
        if driver:
            driver.quit()


def main():
    parser = argparse.ArgumentParser(description="script for sending whatsapp message")
    parser.add_argument("-p", "--phone", help="Phone number with country code")
    parser.add_argument("-m", "--message", dest="msg", help="Message to be sent")
    args = parser.parse_args()

    phone = args.phone or input("Phone number (e.g. +254XXXXXXXXX): ")
    phone = phone.replace(" ", "").replace("-", "")
    msg = (args.msg or input("Message: ")).strip()

    if not (phone.startswith("+") and phone[1:].isdigit()) or not msg:
        print("Enter a number with + and country code, and a non-empty message.")
        raise SystemExit(1)

    if send_whatsmsg(phone, msg):
        print("Confirmed: message sent.")
    else:
        print("Message not confirmed as sent.")
        raise SystemExit(1)


if __name__ == "__main__":
    main()