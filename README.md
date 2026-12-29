# Automation

Send a WhatsApp message from the command line using Python, Selenium and WhatsApp Web.


## Motivation

Automate sending WhatsApp messages, with a login check and a manual confirmation so that unsent messages aren't reported as sent.

## Requirements

- Python 3
- Google Chrome
- A WhatsApp account on your phone
- A desktop session (needed to scan the QR code and view the chat)

## Quick Start

```bash
git clone https://github.com/paulnjoroge23/Automation
cd Automation
pip install -r requirements.txt
python send.py
```

On the first run, scan the QR code within 2 minutes: **WhatsApp > Linked Devices > Link a device**.

## Usage

Run without arguments to be asked for the number and message, or pass them directly:

```bash
python send.py -p +254XXXXXXXXX -m "Hello from Python"
```

| Option | Description |
|---|---|
| `-p`, `--phone` | Recipient number, starting with `+` and the country code |
| `-m`, `--message` | Message to send |

After clicking send, the script asks whether you see the message with at least one tick. Answer `y` or `n`.

## Login Data

Your session is saved in `wa_profile` in your home folder. It gives access to your WhatsApp, so never share or commit it. To log out, remove the device under **Linked Devices** and delete the folder.

## Troubleshooting

- **Not logged in or chat did not load:** scan the QR code, and check that the number is on WhatsApp.
- **Database error:** close the automated Chrome window, delete `wa_profile`, and try again. This may not fix it.
- **Send button not found:** WhatsApp Web may have changed its page. Update the selectors in `send.py`.

## Contributing

Fork the repo, create a branch, make your changes, and open a pull request.
