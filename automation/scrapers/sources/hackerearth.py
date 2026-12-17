
"""
HackerEarth Challenges Scraper (BE-78).
Extracts public hiring challenges and hackathon details.
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from automation.scrapers.base import BaseScraper



class HackerEarthScraper(BaseScraper):

    def fetch(self, url: str) -> str:
        """Fetch the HackerEarth webpage."""

        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )

        response.raise_for_status()
        return response.text

    def parse(self, content: str) -> list:
        """Extract challenge details from HTML."""

        soup = BeautifulSoup(content, "html.parser")
        challenges = []

        cards = soup.select(
            ".challenge-card, .challenge-card-wrapper, "
            ".challenge-list-item, article"
        )

        for card in cards:

            title_element = card.select_one(
                ".challenge-title, h2, h3"
            )

            if not title_element:
                continue

            title = title_element.get_text(strip=True)

            link_element = card.select_one("a[href]")

            source_url = ""
            if link_element:
                source_url = urljoin(
                    self.base_url,
                    link_element.get("href", "")
                )

            organization = card.select_one(
                ".organization-name, .company-name, .organizer"
            )

            description = card.select_one(
                ".challenge-description, .description, p"
            )

            location = card.select_one(
                ".location, .event-location"
            )

            start_date = card.select_one(
                ".start-date, [data-start-date], time"
            )

            end_date = card.select_one(
                ".end-date, [data-end-date]"
            )

            challenges.append({
                "organization_name": (
                    organization.get_text(strip=True)
                    if organization else ""
                ),
                "title": title,
                "description": (
                    description.get_text(strip=True)
                    if description else ""
                ),
                "event_location": (
                    location.get_text(strip=True)
                    if location else ""
                ),
                "event_start_date": (
                    start_date.get("datetime")
                    or start_date.get("data-start-date")
                    or start_date.get_text(strip=True)
                    if start_date else ""
                ),
                "event_end_date": (
                    end_date.get("datetime")
                    or end_date.get("data-end-date")
                    or end_date.get_text(strip=True)
                    if end_date else ""
                ),
                "source_url": source_url,
                "source_name": "hackerearth"
            })

        return challenges

        
