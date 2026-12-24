import feedparser
from datetime import datetime

sources = [
    "https://www.vogue.com/feed/rss",
    "https://www.theguardian.com/fashion/rss"
]

news = []

print("FASHION TRENDS DIGEST")
print("=" * 40)

for source in sources:
    feed = feedparser.parse(source)

    for entry in feed.entries[:5]:
        news.append({
            "title": entry.title,
            "link": entry.link
        })

news = news[:5]

with open("daily_digest.txt", "w", encoding="utf-8") as file:

    file.write("DAILY FASHION TRENDS DIGEST\n")
    file.write(str(datetime.now()) + "\n\n")

    for i, item in enumerate(news, 1):
        print(f"\n{i}. {item['title']}")
        print(item["link"])

        file.write(f"{i}. {item['title']}\n")
        file.write(item["link"] + "\n\n")

    file.write("\nSOCIAL MEDIA POST IDEAS\n")
    file.write("1. Share today's biggest fashion trend.\n")
    file.write("2. Create a trending outfit inspiration post.\n")
    file.write("3. Discuss sustainable fashion.\n")

print("\nDigest saved successfully!")