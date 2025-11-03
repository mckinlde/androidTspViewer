ermux backend (Python + Selenium + Flask)

Runs headless Chrome to scrape and serves results over http://127.0.0.1:5000/data.


📁 Files in Termux (inside Ubuntu proot)
/root/deskscraper/
├── scraper.py
└── requirements.txt


💡 How to run it in Termux

Install dependencies

pkg install proot-distro
proot-distro install ubuntu
proot-distro login ubuntu
apt update
apt install python3-pip chromium-browser chromium-chromedriver
pip install -r /root/deskscraper/requirements.txt


Run

cd /root/deskscraper
python3 scraper.py


Login

When Chrome opens the login page, complete sign-in.

Press Enter in the terminal once logged in.

The backend now:

Scrapes every minute

Persists cookies and data

Serves JSON at:
👉 http://127.0.0.1:5000/data