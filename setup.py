"""
Setup script for Electronic Library Management System.
Run this once to set up the database, create a superuser, and add sample data.

Usage: python setup.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')

# Setup Django
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.core.management import call_command
from django.contrib.auth.models import User
from library.models import Category, Author, Book, StudentProfile


def run_setup():
    print("=" * 60)
    print("  Electronic Library Management System - Setup")
    print("=" * 60)

    # Step 1: Run migrations
    print("\n[1/4] Running migrations...")
    call_command('makemigrations', 'library')
    call_command('migrate')
    print("✓ Migrations complete!")

    # Step 2: Create superuser
    print("\n[2/4] Creating admin superuser...")
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@elibrary.com',
            password='admin123',
            first_name='Admin',
            last_name='User'
        )
        print("✓ Superuser created: username='admin', password='admin123'")
    else:
        print("✓ Superuser 'admin' already exists.")

    # Step 3: Create sample categories
    print("\n[3/4] Adding sample categories and authors...")
    categories_data = [
        ('Programming', 'programming', 'Books about software development and programming languages'),
        ('Science', 'science', 'Scientific books covering physics, chemistry, biology, and more'),
        ('Mathematics', 'mathematics', 'Books on mathematics, algebra, calculus, and statistics'),
        ('Literature', 'literature', 'Classic and modern literary works'),
        ('History', 'history', 'Historical books and analyses'),
        ('Business', 'business', 'Business, management, and entrepreneurship'),
        ('Psychology', 'psychology', 'Books about the human mind and behavior'),
        ('Engineering', 'engineering', 'Engineering textbooks and references'),
    ]

    for name, slug, desc in categories_data:
        Category.objects.get_or_create(
            slug=slug,
            defaults={'name': name, 'description': desc}
        )
    print(f"✓ {len(categories_data)} categories created!")

    # Authors
    authors_data = [
        ('Robert C. Martin', 'Author of Clean Code and Clean Architecture. Known as "Uncle Bob".'),
        ('Martin Fowler', 'British author and international speaker on software development.'),
        ('Eric Evans', 'Creator of Domain-Driven Design methodology.'),
        ('Andrew Hunt', 'Co-author of The Pragmatic Programmer.'),
        ('Stephen Hawking', 'Renowned theoretical physicist and cosmologist.'),
        ('Yuval Noah Harari', 'Israeli historian and professor at the Hebrew University of Jerusalem.'),
        ('Dale Carnegie', 'American writer and lecturer on self-improvement and salesmanship.'),
        ('Thomas H. Cormen', 'Professor of computer science, co-author of Introduction to Algorithms.'),
    ]

    for name, bio in authors_data:
        Author.objects.get_or_create(
            name=name,
            defaults={'bio': bio}
        )
    print(f"✓ {len(authors_data)} authors created!")

    # Step 4: Create sample books
    print("\n[4/4] Adding sample books...")
    books_data = [
        {
            'title': 'Clean Code',
            'slug': 'clean-code',
            'author_name': 'Robert C. Martin',
            'category_slug': 'programming',
            'isbn': '9780132350884',
            'description': 'Even bad code can function. But if code isn\'t clean, it can bring a development organization to its knees. Every year, countless hours and significant resources are lost because of poorly written code. This book presents a practical guide to writing clean, maintainable code.',
            'total_copies': 5,
            'available_copies': 3,
            'pages': 464,
            'language': 'English',
        },
        {
            'title': 'The Pragmatic Programmer',
            'slug': 'the-pragmatic-programmer',
            'author_name': 'Andrew Hunt',
            'category_slug': 'programming',
            'isbn': '9780135957059',
            'description': 'The Pragmatic Programmer is one of those rare tech books you\'ll keep coming back to. It cuts through the increasing specialization and technicalities of modern software development to examine the core process.',
            'total_copies': 3,
            'available_copies': 2,
            'pages': 352,
            'language': 'English',
        },
        {
            'title': 'Domain-Driven Design',
            'slug': 'domain-driven-design',
            'author_name': 'Eric Evans',
            'category_slug': 'programming',
            'isbn': '9780321125217',
            'description': 'Leading software designers have recognized domain modeling and design as critical topics for practical software development. This book provides a broad framework for making design decisions.',
            'total_copies': 2,
            'available_copies': 2,
            'pages': 560,
            'language': 'English',
        },
        {
            'title': 'Refactoring',
            'slug': 'refactoring',
            'author_name': 'Martin Fowler',
            'category_slug': 'programming',
            'isbn': '9780134757599',
            'description': 'Fully revised and updated with new refactoring techniques and examples. Martin Fowler\'s guide to reworking existing code remains the definitive reference.',
            'total_copies': 4,
            'available_copies': 4,
            'pages': 448,
            'language': 'English',
        },
        {
            'title': 'A Brief History of Time',
            'slug': 'a-brief-history-of-time',
            'author_name': 'Stephen Hawking',
            'category_slug': 'science',
            'isbn': '9780553380163',
            'description': 'A landmark volume in science writing by one of the great minds of our time. Stephen Hawking explores the mysteries of the universe in a way accessible to all readers.',
            'total_copies': 6,
            'available_copies': 5,
            'pages': 212,
            'language': 'English',
        },
        {
            'title': 'Sapiens: A Brief History of Humankind',
            'slug': 'sapiens-brief-history-humankind',
            'author_name': 'Yuval Noah Harari',
            'category_slug': 'history',
            'isbn': '9780062316097',
            'description': 'From a renowned historian comes a groundbreaking narrative of humanity\'s creation and evolution that explores the ways in which biology and history have defined us.',
            'total_copies': 4,
            'available_copies': 3,
            'pages': 498,
            'language': 'English',
        },
        {
            'title': 'How to Win Friends and Influence People',
            'slug': 'how-to-win-friends',
            'author_name': 'Dale Carnegie',
            'category_slug': 'psychology',
            'isbn': '9780671027032',
            'description': 'The classic self-help book that has sold millions of copies worldwide. Dale Carnegie\'s timeless advice on building relationships and influencing people.',
            'total_copies': 3,
            'available_copies': 2,
            'pages': 288,
            'language': 'English',
        },
        {
            'title': 'Introduction to Algorithms',
            'slug': 'introduction-to-algorithms',
            'author_name': 'Thomas H. Cormen',
            'category_slug': 'mathematics',
            'isbn': '9780262033848',
            'description': 'The comprehensive textbook on algorithms, covering a broad range of algorithms in depth. Widely used as the textbook for algorithms courses at universities worldwide.',
            'total_copies': 5,
            'available_copies': 4,
            'pages': 1312,
            'language': 'English',
        },
        {
            'title': 'Clean Architecture',
            'slug': 'clean-architecture',
            'author_name': 'Robert C. Martin',
            'category_slug': 'programming',
            'isbn': '9780134494166',
            'description': 'Robert C. Martin presents the universal rules of software architecture that will help you dramatically improve developer productivity throughout the life of any software system.',
            'total_copies': 3,
            'available_copies': 3,
            'pages': 432,
            'language': 'English',
        },
        {
            'title': '21 Lessons for the 21st Century',
            'slug': '21-lessons-21st-century',
            'author_name': 'Yuval Noah Harari',
            'category_slug': 'history',
            'isbn': '9780525512172',
            'description': 'Yuval Noah Harari takes us on a thrilling journey through today\'s most urgent issues as we move into the uncharted territory of the future.',
            'total_copies': 2,
            'available_copies': 2,
            'pages': 372,
            'language': 'English',
        },
    ]

    for bdata in books_data:
        author = Author.objects.get(name=bdata.pop('author_name'))
        category = Category.objects.get(slug=bdata.pop('category_slug'))
        Book.objects.get_or_create(
            slug=bdata['slug'],
            defaults={**bdata, 'author': author, 'category': category}
        )
    print(f"✓ {len(books_data)} sample books created!")

    print("\n" + "=" * 60)
    print("  Setup Complete! ✓")
    print("=" * 60)
    print(f"\n  Admin Login:")
    print(f"    URL:      http://127.0.0.1:8000/admin/")
    print(f"    Username: admin")
    print(f"    Password: admin123")
    print(f"\n  Start the server with:")
    print(f"    python manage.py runserver")
    print(f"\n  Then open: http://127.0.0.1:8000/")
    print("=" * 60)


if __name__ == '__main__':
    run_setup()
