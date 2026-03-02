import requests
import csv

class FacebookScraper:
    def __init__(self, keywords):
        self.keywords = keywords

    def search_posts(self, group_id):
        # Placeholder for search function
        posts = []  # This should be populated with retrieved posts
        return posts

    def filter_posts(self, posts):
        filtered_posts = [post for post in posts if any(keyword in post.lower() for keyword in self.keywords)]
        return filtered_posts

    def save_to_csv(self, posts, filename='posts.csv'):
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Post Content'])  # Adjust headers as needed
            for post in posts:
                writer.writerow([post])

if __name__ == '__main__':
    keywords = ['room', 'rent', 'rental', 'want', 'for rental', 'rent to rent']
    scraper = FacebookScraper(keywords)
    # Example usage (note: group_id should be valid):
    # posts = scraper.search_posts(group_id='<group_id>')
    # filtered = scraper.filter_posts(posts)
    # scraper.save_to_csv(filtered, 'filtered_posts.csv')
