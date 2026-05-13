import scrapy


class ThreatIpsSpider(scrapy.Spider):
    name = "threat_ips"
    start_urls = ["https://raw.githubusercontent.com/stamparm/ipsum/master/ipsum.txt"]

    def parse(self, response):
        for line in response.text.splitlines():
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split()

            if len(parts) >= 1:
                ip_address = parts[0]

                yield{
                    "type": "ip",
                    "indicator": ip_address,
                    "source": response.url
                }