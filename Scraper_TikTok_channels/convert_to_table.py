from collections import defaultdict

channel_urls_finished = [
    # Enter channel urls to be scraped. E.g.:
    "https://www.tiktok.com/@[nickname]"
]


def create_markdown_table(urls):
    # Group URLs by channel

    # Create table header
    table = "Channel Name | Link |\n|---------|-------------|----------|\n"

    # Add rows for each URL
    for url in urls:
        channel_name = url.split("@")[1] if "@" in url else url.split("/")[-1]
        table += f"| {channel_name} | ({url}) |\n"

    return table

# Execute when running the script
if __name__ == "__main__":
    with open("channel_scraper.py", "r") as file:
        content = file.read()
        # Extract the channel_urls_finished list
        start = content.find("channel_urls_finished = [")
        end = content.find("]", start) + 1
        urls_text = content[start:end]
        # Execute the string to get the list
        exec(urls_text)
        # Create and print the table
        print(create_markdown_table(channel_urls_finished))