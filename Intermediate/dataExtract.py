import requests
from bs4 import BeautifulSoup
import csv

# Target website (example: BBC News)
url = "https://www.bbc.com/news"

# Send HTTP request
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Find headlines (BBC uses <h2> for headlines)
    headlines = soup.find_all("h2", {"data-testid": "card-headline"})

    # Open CSV file
    with open("headlines.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Headline"])  # header

        # Loop through headlines and write to CSV
        for headline in headlines:
            text = headline.get_text(strip=True)
            if text:  # avoid empty entries
                writer.writerow([text])

    print("Scraping completed. Data saved to headlines.csv")

else:
    print("Failed to retrieve the webpage")
    