# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

from pymongo import MongoClient

class MongoDBPipeline:
    instance = None


    @classmethod
    def __new__(cls, *args, **kwargs):
        if cls.instance is None:
            cls.instance = super().__new__(*args, **kwargs)
        return cls.instance

    def __init__(self):
        self.db = None
        self.client = None
        self.mongo_db = 'scrapy'
        self.collection_name = None

    def open_spider(self, spider):
        self.client = MongoClient()
        self.db = self.client[self.mongo_db]
        self.collection_name = spider.name
        if spider.name == 'data':
                links = []
                loading = self.db['links'].find({'flag':False})
                for link in loading:
                    links.append(link['url'])
                spider.start_urls = links

    def close_spider(self, spider):
        self.client.close()

    def process_item(self, item, spider):
        if self.collection_name == 'links':
            self.db[self.collection_name].update_one({'url':item['url']}, {'$set': dict(item)},upsert=True)
        else:
            self.db['links'].find_one_and_update({'url': item['url']}, {'$set': {'flag': True}})
            self.db[self.collection_name].insert_one(dict(item))
            print('it is being saved...')
        return item