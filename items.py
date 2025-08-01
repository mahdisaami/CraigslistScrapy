# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class LinksItem(scrapy.Item):
    url = scrapy.Field()
    flag = scrapy.Field()


class DataItem(scrapy.Item):
    title = scrapy.Field()
    price = scrapy.Field()
    body =scrapy.Field()
    post_id = scrapy.Field()
    created_time =scrapy.Field()
    modified_time = scrapy.Field()
    images = scrapy.Field()
    url = scrapy.Field()

