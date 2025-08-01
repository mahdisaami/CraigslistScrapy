class LinksParser:

    @staticmethod
    def parse_link(response):
        links = response.css('li.cl-static-search-result a::attr(href)').getall()
        return links


class DataParser:
    def __init__(self):
        self.response = None


    @property
    def title(self):
        title = self.response.css('#titletextonly::text').get()
        if title:
            return title
        return None

    @property
    def price(self):
        price = self.response.css('body > section > section > h1 > span > span.price::text').get()
        if price:
            return price
        return None

    @property
    def body(self):
        body = self.response.css('#postingbody::text').getall()
        if body:
            return ' '.join([d.strip() for d in body if d.strip()])
        return None


    @property
    def post_id(self):
        post_id = self.response.css('body > section > section > section > div.postinginfos > p:nth-child(1)::text').get()

        if post_id:
            return post_id.replace('post id: ', '')
        return None


    @property
    def created_time(self):
        created_time = self.response.css(
            'body > section > section > section > div.postinginfos > p:nth-child(2) > time::attr(datetime)').get()

        if created_time:
            return created_time
        return None

    def parse(self, response):
        self.response = response
        data = dict(
            title = self.title, price = self.price, body = self.body, post_id = self.post_id,
            created_time = self.created_time,
            modified_time = None, images = None
        )
        return data