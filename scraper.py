import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://www.espncricinfo.com"
MATCHES_URL = "https://www.espncricinfo.com/series/icc-men-s-t20-world-cup-2022-23-1298134/match-schedule-fixtures"

def get_match_links():
    response = requests.get(MATCHES_URL)
    soup = BeautifulSoup(response.text, "html.parser")
    
    links = []
    for tag in soup.find_all("a", href=True):
        if "/full-scorecard" in tag["href"]:
            links.append(BASE_URL + tag["href"])
    return list(set(links))

def scrape_match_data(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Teams
    teams = soup.find_all("span", class_="ds-text-tight-l ds-font-bold ds-uppercase")
    if len(teams) < 2:
        return None
    team1, team2 = teams[0].text, teams[1].text

    # Result
    result_tag = soup.find("p", class_="ds-text-tight-m ds-font-regular ds-truncate ds-text-typo")
    result = result_tag.text if result_tag else "No Result"

    return {"match_url": url, "team1": team1, "team2": team2, "result": result}

def scrape_player_stats(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    players = []

    tables = soup.find_all("table", class_="ds-w-full ds-table ds-table-md ds-table-auto")
    
    for table in tables:
        headers = [th.text.strip() for th in table.find_all("th")]
        for row in table.find_all("tr")[1:]:
            cols = [td.text.strip() for td in row.find_all("td")]
            if len(cols) > 0:
                players.append(dict(zip(headers, cols)))
    return players

def main_scraper():
    print("Fetching match links...")
    links = get_match_links()

    matches = []
    all_players = []

    for i, link in enumerate(links[:10]):  # limit to 10 matches for demo
        print(f"Scraping match {i+1}/{len(links)}: {link}")
        match_data = scrape_match_data(link)
        if match_data:
            matches.append(match_data)

        players = scrape_player_stats(link)
        for p in players:
            p["match_url"] = link
            all_players.append(p)

        time.sleep(2)  # avoid block

    pd.DataFrame(matches).to_csv("data/matches.csv", index=False)
    pd.DataFrame(all_players).to_csv("data/players.csv", index=False)

    print("✅ Data saved: data/matches.csv & data/players.csv")

if __name__ == "__main__":
    main_scraper()
