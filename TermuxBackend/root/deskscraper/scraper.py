import time, json, threading
from flask import Flask, jsonify
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

app = Flask(__name__)
latest_data = {"status": "Initializing...", "timestamp": time.time()}

def start_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--user-data-dir=/root/chrome_profile")  # persist cookies/session
    options.add_argument("--remote-debugging-port=9222")
    driver = webdriver.Chrome(options=options)
    return driver

def scrape_loop():
    global latest_data
    driver = start_driver()
    print("Chrome started. Opening target site...")
    driver.get("https://example.com/login")

    print("🔑 Please log in manually in this browser session.")
    input("Press Enter once logged in successfully...")

    while True:
        try:
            driver.get("https://example.com/dashboard")
            # Example scrape: replace selector with real one
            element = driver.find_element("css selector", "h1")
            latest_data = {
                "status": element.text.strip(),
                "timestamp": time.strftime("%H:%M:%S")
            }
            print("✅ Updated:", latest_data)

            # persist cookies
            with open("/root/deskscraper/cookies.json", "w") as f:
                json.dump(driver.get_cookies(), f)

        except Exception as e:
            print("⚠️ Scrape error:", e)
            latest_data = {"status": "Error: " + str(e), "timestamp": time.strftime("%H:%M:%S")}

        time.sleep(60)  # re-scrape every 60 seconds

@app.route("/data")
def data():
    return jsonify(latest_data)

if __name__ == "__main__":
    threading.Thread(target=scrape_loop, daemon=True).start()
    app.run(host="0.0.0.0", port=5000)
