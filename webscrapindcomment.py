from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import time
import os

driver = webdriver.Chrome()

try:
    while True:
        # Get video URL from user
        video_url = input("\nEnter YouTube video URL (or 'quit' to exit): ").strip()

        if video_url.lower() == "quit":
            print("Exiting...")
            break

        # Validate URL
        if not video_url.startswith("https://www.youtube.com/"):
            print("Invalid URL. Please enter a valid YouTube URL.")
            continue

        # Get custom filename from user
        csv_filename = input(
            "Enter CSV filename (without extension, e.g., 'comments'): "
        ).strip()
        if not csv_filename:
            csv_filename = "commentlist"
        csv_filename = f"{csv_filename}.csv"

        # Check if file already exists
        if os.path.exists(csv_filename):
            overwrite = (
                input(f"'{csv_filename}' already exists. Overwrite? (yes/no): ")
                .strip()
                .lower()
            )
            if overwrite != "yes":
                print(f"Skipping this URL. File not overwritten.")
                continue

        try:
            items = []
            driver.get(video_url)
            print(f"Loading comments from: {video_url}")

            # Scroll to load comments
            driver.execute_script("window.scrollTo(1, 500);")
            time.sleep(30)
            driver.execute_script("window.scrollTo(1, 3000);")

            # Wait for elements to appear (more reliable than sleep)
            wait = WebDriverWait(driver, 10)
            username_elems = wait.until(
                EC.presence_of_all_elements_located(
                    (By.XPATH, '//*[@id="author-text"]')
                )
            )
            comment_elems = driver.find_elements(By.XPATH, '//*[@id="content-text"]')

            for username, comment in zip(username_elems, comment_elems):
                items.append({"Author": username.text, "Comment": comment.text})

            # Save to CSV
            with open(csv_filename, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, ["Author", "Comment"])
                writer.writeheader()
                writer.writerows(items)

            print(f"Successfully saved {len(items)} comments to '{csv_filename}'")

        except Exception as e:
            print(f"Error processing URL: {e}")
            continue

finally:
    driver.quit()
