from django.contrib import admin
from .models import Category, Author, Book, StudentProfile, Borrowing, Review, ContactMessage, SiteVisit


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0
    readonly_fields = ('user', 'rating', 'comment', 'created_at')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'book_count', 'created_at')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'book_count', 'date_of_birth', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'isbn', 'total_copies', 'available_copies', 'is_available', 'average_rating', 'created_at')
    list_filter = ('category', 'author', 'language', 'created_at')
    search_fields = ('title', 'author__name', 'isbn', 'description')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('available_copies', 'total_copies')
    inlines = [ReviewInline]
    fieldsets = (
        ('Book Information', {
            'fields': ('title', 'slug', 'author', 'category', 'isbn', 'description')
        }),
        ('Details', {
            'fields': ('cover_image', 'pages', 'language', 'published_date')
        }),
        ('Availability', {
            'fields': ('total_copies', 'available_copies')
        }),
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_id', 'phone', 'active_borrowings_count', 'max_borrow_limit', 'created_at')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'student_id')
    list_filter = ('created_at',)


@admin.register(Borrowing)
class BorrowingAdmin(admin.ModelAdmin):
    list_display = ('student', 'book', 'borrow_date', 'due_date', 'return_date', 'is_returned', 'is_overdue')
    list_filter = ('is_returned', 'borrow_date', 'due_date')
    search_fields = ('student__username', 'book__title')
    list_editable = ('is_returned',)
    readonly_fields = ('borrow_date',)

    def is_overdue(self, obj):
        return obj.is_overdue()
    is_overdue.boolean = True
    is_overdue.short_description = 'Overdue?'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('user__username', 'book__title', 'comment')
    readonly_fields = ('created_at',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    list_editable = ('is_read',)
    readonly_fields = ('created_at',)


@admin.register(SiteVisit)
class SiteVisitAdmin(admin.ModelAdmin):
    list_display = ('path', 'ip_address', 'user', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('path', 'ip_address')
    readonly_fields = ('path', 'ip_address', 'user', 'timestamp')


# Customize admin site header
admin.site.site_header = '📚 Library Management System'
admin.site.site_title = 'Library Admin'
admin.site.index_title = 'Administration Dashboard'
