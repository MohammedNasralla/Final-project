@echo off
REM ============================================
REM  Git Setup Script - Electronic Library
REM  Feature Branches with Split Commits
REM ============================================

echo ============================================
echo   Git Setup - Electronic Library Project
echo ============================================

REM Initialize repo
git init
git remote add origin git@github.com:MohammedNasralla/Final-project.git

REM ── BRANCH 1: Project Setup ──
echo.
echo [1/7] Creating branch: feature/project-setup
git checkout -b feature/project-setup
git add .gitignore requirements.txt manage.py
git commit -m "feat: add project configuration files (.gitignore, requirements, manage.py)"
git add library_project/__init__.py library_project/settings.py library_project/urls.py library_project/wsgi.py library_project/asgi.py
git commit -m "feat: configure Django project settings, URLs, WSGI/ASGI"
git checkout -b main
git merge feature/project-setup --no-ff -m "Merge branch 'feature/project-setup' into main"

REM ── BRANCH 2: Models ──
echo.
echo [2/7] Creating branch: feature/models
git checkout -b feature/models
git add library/__init__.py library/apps.py library/migrations/__init__.py
git commit -m "feat: initialize library app with AppConfig"
git add library/models.py
git commit -m "feat: add database models (Book, Author, Category, Borrowing, Review, etc.)"
git checkout main
git merge feature/models --no-ff -m "Merge branch 'feature/models' into main"

REM ── BRANCH 3: Admin Panel ──
echo.
echo [3/7] Creating branch: feature/admin-panel
git checkout -b feature/admin-panel
git add library/admin.py
git commit -m "feat: customize Django Admin with filters, search, and inline reviews"
git checkout main
git merge feature/admin-panel --no-ff -m "Merge branch 'feature/admin-panel' into main"

REM ── BRANCH 4: Forms & Auth ──
echo.
echo [4/7] Creating branch: feature/forms-and-auth
git checkout -b feature/forms-and-auth
git add library/forms.py
git commit -m "feat: add student registration, profile, review, and contact forms"
git checkout main
git merge feature/forms-and-auth --no-ff -m "Merge branch 'feature/forms-and-auth' into main"

REM ── BRANCH 5: Views, URLs, Middleware ──
echo.
echo [5/7] Creating branch: feature/views-and-urls
git checkout -b feature/views-and-urls
git add library/views.py library/urls.py
git commit -m "feat: implement 16 function-based views with search, filter, pagination"
git add library/middleware.py
git commit -m "feat: add visit logging middleware for site analytics"
git add library/templatetags/__init__.py library/templatetags/library_filters.py
git commit -m "feat: add custom template filters for star ratings and date utilities"
git checkout main
git merge feature/views-and-urls --no-ff -m "Merge branch 'feature/views-and-urls' into main"

REM ── BRANCH 6: Templates ──
echo.
echo [6/7] Creating branch: feature/templates
git checkout -b feature/templates
git add templates/base.html
git commit -m "feat: add base template with Bootstrap 5 navbar, footer, and messages"
git add templates/library/home.html templates/library/book_list.html templates/library/book_detail.html
git commit -m "feat: add home page, book listing with filters, and book detail templates"
git add templates/library/author_list.html templates/library/author_detail.html templates/library/category_list.html
git commit -m "feat: add author and category page templates"
git add templates/library/register.html templates/library/login.html
git commit -m "feat: add registration and login page templates"
git add templates/library/dashboard.html templates/library/edit_profile.html templates/library/borrowing_history.html
git commit -m "feat: add student dashboard, profile edit, and borrowing history templates"
git add templates/library/contact.html templates/library/about.html
git commit -m "feat: add contact form and about page templates"
git checkout main
git merge feature/templates --no-ff -m "Merge branch 'feature/templates' into main"

REM ── BRANCH 7: Static Files & Setup ──
echo.
echo [7/7] Creating branch: feature/static-and-setup
git checkout -b feature/static-and-setup
git add static/css/style.css
git commit -m "feat: add custom CSS with design tokens, animations, and responsive styles"
git add static/js/main.js
git commit -m "feat: add JavaScript for alerts, scroll animations, and interactivity"
git add setup.py
git commit -m "feat: add database setup script with sample data"
git checkout main
git merge feature/static-and-setup --no-ff -m "Merge branch 'feature/static-and-setup' into main"

REM ── Push Everything ──
echo.
echo Pushing all branches to GitHub...
git push -u origin main
git push origin feature/project-setup
git push origin feature/models
git push origin feature/admin-panel
git push origin feature/forms-and-auth
git push origin feature/views-and-urls
git push origin feature/templates
git push origin feature/static-and-setup

echo.
echo ============================================
echo   Done! All branches pushed to GitHub.
echo ============================================
echo   Repo: git@github.com:MohammedNasralla/Final-project.git
echo ============================================
pause
