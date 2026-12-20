import os
import shutil
import re
import requests
from bs4 import BeautifulSoup


# 1. File Organizer
def organize_files():
    folder_path = input("Enter folder path: ").strip().strip('"')

    if not os.path.isdir(folder_path):
        print("Folder does not exist!")
        return

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):
            extension = os.path.splitext(file_name)[1][1:].lower()

            if not extension:
                extension = "Others"

            new_folder = os.path.join(folder_path, extension)
            os.makedirs(new_folder, exist_ok=True)

            destination = os.path.join(new_folder, file_name)

            if os.path.exists(destination):
                print(f"Skipped: {file_name} already exists.")
                continue

            shutil.move(file_path, destination)

    print("Files organized successfully!")


# 2. Email Extractor
def extract_emails():
    text = input("Enter text: ")

    emails = re.findall(
        r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
        text
    )

    if emails:
        print("\nEmail addresses found:")
        for email in sorted(set(emails)):
            print(email)
    else:
        print("No email addresses found.")


# 3. Webpage Title Scraper
def scrape_title():
    url = input("Enter webpage URL: ").strip()

    if not url.startswith(("http://", "https://")):
        print("Please enter a valid URL starting with http:// or https://")
        return

    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title

        if title:
            print("\nWebpage Title:", title.get_text(strip=True))
        else:
            print("No title found!")

    except requests.exceptions.RequestException as error:
        print("Error:", error)


# Main Menu
def main():
    while True:
        print("\n===== TASK AUTOMATION TOOL =====")
        print("1. File Organizer")
        print("2. Email Extractor")
        print("3. Webpage Title Scraper")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            organize_files()

        elif choice == "2":
            extract_emails()

        elif choice == "3":
            scrape_title()

        elif choice == "4":
            print("Thank you for using Task Automation Tool!")
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


if __name__ == "__main__":
    main()