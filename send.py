import pywhatkit as wt
import pyautogui as pg
import time
from pynput.keyboard import Key, Controller
import pywhatkit.core.core as core
import argparse

keyboard = Controller()

def send_whatsmsg(phone:str, msg:str):
    try:
        wt.sendwhatmsg_instantly(
        phone_no = phone,
        message = msg,
        tab_close = True,
        wait_time = 40,
        close_time = 3
        )
        #time.sleep(5)
        #pg.click()
        #time.sleep(0.5)
        #keyboard.press(Key.enter)
        #keyboard.release(Key.enter)
        print('Message sent')

    except Exception as e:
        print(str(e))

def main():
    parser = argparse.ArgumentParser(description = 'script for sending whatsapp message')
    parser.add_argument('-p', '--phone', dest = 'phone', type = str, help = 'Enter phone number recipient', required = True)
    parser.add_argument('-m','--message', dest = 'msg', type = str , help = 'Enter message to be sent', required = True)
    args = parser.parse_args()
    send_whatsmsg(args.phone,args.msg)


if __name__ == '__main__':
    main()
