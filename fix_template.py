import os

path = os.path.join(os.path.dirname(__file__), 'templates', 'library', 'book_list.html')

with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix all == without spaces in template tags
content = content.replace('current_category==cat.slug', 'current_category == cat.slug')
content = content.replace("current_sort=='newest'", "current_sort == 'newest'")
content = content.replace("current_sort=='oldest'", "current_sort == 'oldest'")
content = content.replace("current_sort=='rating'", "current_sort == 'rating'")
content = content.replace("current_sort=='title'", "current_sort == 'title'")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Done! File updated successfully.')
