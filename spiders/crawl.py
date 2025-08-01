import scrapy
from scrapy.crawler import CrawlerProcess

from craigslist.items import LinksItem, DataItem
from craigslist.pipelines import MongoDBPipeline
from craigslist.spiders.parse import LinksParser, DataParser
from scrapy.utils.project import get_project_settings



class LinksSpider(scrapy.Spider):
    name = "links"
    allowed_domains = ["bakersfield.craigslist.org"]
    start_urls = ["https://bakersfield.craigslist.org/search/apa#search=2~gallery~0"]
    parser = LinksParser()


    def parse(self, response):
        links = self.parser.parse_link(response)
        for link in links:
            item = LinksItem()
            item['url'] = link
            item['flag'] = False
            yield item
            print(f'{link} SAVED')


class DataSpider(scrapy.Spider):
    mongo = MongoDBPipeline()
    name = "data"
    allowed_domains = ["bakersfield.craigslist.org"]
    start_urls = []

    def __init__(self):
        super().__init__()
        self.parser = DataParser()

    def parse(self, response):
        data = self.parser.parse(response)
        item = DataItem()
        item['title'] = data['title']
        item['price'] = data['price']
        item['post_id'] = data['post_id']
        item['created_time'] = data['created_time']
        item['modified_time'] = data['modified_time']
        item['images'] = data['images']
        item['url'] = response.url
        yield item






if __name__ == "__main__":
    process = CrawlerProcess(get_project_settings())
    process.crawl(DataSpider)
    process.start()