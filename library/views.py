from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg, Count
from django.utils import timezone
from datetime import timedelta

from .models import Book, Author, Category, StudentProfile, Borrowing, Review, SiteVisit
from .forms import StudentRegistrationForm, StudentProfileForm, ReviewForm, ContactForm


# ─── PUBLIC VIEWS ─────────────────────────────────────────────

def home(request):
    """Home page with featured books and stats."""
    books = Book.objects.select_related('author', 'category').all()
    featured_books = books[:6]
    latest_books = books.order_by('-created_at')[:4]
    categories = Category.objects.annotate(num_books=Count('books'))[:8]

    stats = {
        'total_books': Book.objects.count(),
        'total_authors': Author.objects.count(),
        'total_categories': Category.objects.count(),
        'total_borrowings': Borrowing.objects.count(),
    }

    context = {
        'featured_books': featured_books,
        'latest_books': latest_books,
        'categories': categories,
        'stats': stats,
    }
    return render(request, 'library/home.html', context)


def book_list(request):
    """Book listing with search, filter, sort, and pagination."""
    books = Book.objects.select_related('author', 'category').all()

    # Search
    query = request.GET.get('q', '')
    if query:
        books = books.filter(
            Q(title__icontains=query) | Q(author__name__icontains=query)
        )

    # Filter by category
    category_slug = request.GET.get('category', '')
    if category_slug:
        books = books.filter(category__slug=category_slug)

    # Sort
    sort = request.GET.get('sort', 'newest')
    if sort == 'oldest':
        books = books.order_by('created_at')
    elif sort == 'rating':
        books = books.annotate(avg_rating=Avg('reviews__rating')).order_by('-avg_rating')
    elif sort == 'title':
        books = books.order_by('title')
    else:  # newest
        books = books.order_by('-created_at')

    # Pagination
    paginator = Paginator(books, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'query': query,
        'current_category': category_slug,
        'current_sort': sort,
    }
    return render(request, 'library/book_list.html', context)


def book_detail(request, slug):
    """Detailed view of a single book."""
    book = get_object_or_404(Book.objects.select_related('author', 'category'), slug=slug)
    reviews = book.reviews.select_related('user').all()
    related_books = Book.objects.filter(category=book.category).exclude(id=book.id)[:4]

    # Check if user has already reviewed
    user_has_reviewed = False
    user_has_borrowed = False
    user_active_borrowing = None
    if request.user.is_authenticated:
        user_has_reviewed = Review.objects.filter(user=request.user, book=book).exists()
        user_active_borrowing = Borrowing.objects.filter(
            student=request.user, book=book, is_returned=False
        ).first()
        user_has_borrowed = Borrowing.objects.filter(student=request.user, book=book).exists()

    review_form = ReviewForm()

    context = {
        'book': book,
        'reviews': reviews,
        'related_books': related_books,
        'review_form': review_form,
        'user_has_reviewed': user_has_reviewed,
        'user_has_borrowed': user_has_borrowed,
        'user_active_borrowing': user_active_borrowing,
    }
    return render(request, 'library/book_detail.html', context)


def author_list(request):
    """List all authors."""
    authors = Author.objects.annotate(num_books=Count('books')).all()
    context = {'authors': authors}
    return render(request, 'library/author_list.html', context)


def author_detail(request, pk):
    """Detail view for a single author."""
    author = get_object_or_404(Author, pk=pk)
    books = author.books.select_related('category').all()
    context = {'author': author, 'books': books}
    return render(request, 'library/author_detail.html', context)


def category_list(request):
    """List all categories."""
    categories = Category.objects.annotate(num_books=Count('books')).all()
    context = {'categories': categories}
    return render(request, 'library/category_list.html', context)


def contact(request):
    """Contact form page."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully! We will get back to you soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'library/contact.html', {'form': form})


def about(request):
    """About page."""
    stats = {
        'total_books': Book.objects.count(),
        'total_authors': Author.objects.count(),
        'total_categories': Category.objects.count(),
        'total_students': StudentProfile.objects.count(),
    }
    return render(request, 'library/about.html', {'stats': stats})


# ─── AUTH VIEWS ───────────────────────────────────────────────

def register_view(request):
    """Student registration."""
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.first_name}! Your account has been created successfully.')
            return redirect('dashboard')
    else:
        form = StudentRegistrationForm()
    return render(request, 'library/register.html', {'form': form})


def login_view(request):
    """Student login."""
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'library/login.html')


def logout_view(request):
    """Logout user."""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


# ─── STUDENT VIEWS ────────────────────────────────────────────

@login_required
def dashboard(request):
    """Student dashboard with personal stats."""
    try:
        profile = request.user.profile
    except StudentProfile.DoesNotExist:
        profile = StudentProfile.objects.create(
            user=request.user,
            student_id=f'STU-{request.user.id}'
        )

    active_borrowings = Borrowing.objects.filter(
        student=request.user, is_returned=False
    ).select_related('book')

    recent_activity = Borrowing.objects.filter(
        student=request.user
    ).select_related('book').order_by('-borrow_date')[:5]

    stats = {
        'active_borrowings': active_borrowings.count(),
        'total_borrowed': Borrowing.objects.filter(student=request.user).count(),
        'reviews_given': Review.objects.filter(user=request.user).count(),
        'overdue_count': sum(1 for b in active_borrowings if b.is_overdue()),
    }

    context = {
        'profile': profile,
        'active_borrowings': active_borrowings,
        'recent_activity': recent_activity,
        'stats': stats,
    }
    return render(request, 'library/dashboard.html', context)


@login_required
def edit_profile(request):
    """Edit student profile."""
    try:
        profile = request.user.profile
    except StudentProfile.DoesNotExist:
        profile = StudentProfile.objects.create(
            user=request.user,
            student_id=f'STU-{request.user.id}'
        )

    if request.method == 'POST':
        form = StudentProfileForm(request.POST, instance=profile)
        if form.is_valid():
            profile = form.save()
            # Update user fields
            request.user.first_name = form.cleaned_data['first_name']
            request.user.last_name = form.cleaned_data['last_name']
            request.user.email = form.cleaned_data['email']
            request.user.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('dashboard')
    else:
        form = StudentProfileForm(instance=profile, initial={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
        })

    return render(request, 'library/edit_profile.html', {'form': form, 'profile': profile})


@login_required
def borrow_book(request, pk):
    """Borrow a book."""
    book = get_object_or_404(Book, pk=pk)

    try:
        profile = request.user.profile
    except StudentProfile.DoesNotExist:
        messages.error(request, 'You need a student profile to borrow books.')
        return redirect('book_detail', slug=book.slug)

    # Check if already borrowed
    if Borrowing.objects.filter(student=request.user, book=book, is_returned=False).exists():
        messages.warning(request, 'You have already borrowed this book.')
        return redirect('book_detail', slug=book.slug)

    # Check borrowing limit
    if not profile.can_borrow():
        messages.error(request, f'You have reached your borrowing limit ({profile.max_borrow_limit} books).')
        return redirect('book_detail', slug=book.slug)

    # Check availability
    if not book.is_available():
        messages.error(request, 'This book is currently not available.')
        return redirect('book_detail', slug=book.slug)

    # Create borrowing
    Borrowing.objects.create(
        student=request.user,
        book=book,
        due_date=timezone.now() + timedelta(days=14)
    )
    book.available_copies -= 1
    book.save()

    messages.success(request, f'You have successfully borrowed "{book.title}". Due date: {(timezone.now() + timedelta(days=14)).strftime("%B %d, %Y")}')
    return redirect('dashboard')


@login_required
def return_book(request, pk):
    """Return a borrowed book."""
    borrowing = get_object_or_404(
        Borrowing, pk=pk, student=request.user, is_returned=False
    )

    borrowing.is_returned = True
    borrowing.return_date = timezone.now()
    borrowing.save()

    borrowing.book.available_copies += 1
    borrowing.book.save()

    messages.success(request, f'You have successfully returned "{borrowing.book.title}".')
    return redirect('dashboard')


@login_required
def add_review(request, pk):
    """Add a review to a book."""
    book = get_object_or_404(Book, pk=pk)

    if Review.objects.filter(user=request.user, book=book).exists():
        messages.warning(request, 'You have already reviewed this book.')
        return redirect('book_detail', slug=book.slug)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.book = book
            review.save()
            messages.success(request, 'Your review has been added successfully!')
        else:
            messages.error(request, 'Please correct the errors in your review.')

    return redirect('book_detail', slug=book.slug)


@login_required
def borrowing_history(request):
    """View borrowing history."""
    borrowings = Borrowing.objects.filter(
        student=request.user
    ).select_related('book', 'book__author').order_by('-borrow_date')

    paginator = Paginator(borrowings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {'page_obj': page_obj}
    return render(request, 'library/borrowing_history.html', context)
