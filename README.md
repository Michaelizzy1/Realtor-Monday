# Jaswill Properties — Land Specialist Website

A Django-powered land listing website for Jaswill Properties.

---

## Quick Setup

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run database migrations
python manage.py migrate

# 4. Create an admin user
python manage.py createsuperuser

# 5. Start the development server
python manage.py runserver
```

Visit: http://127.0.0.1:8000

Admin panel: http://127.0.0.1:8000/admin

---

## Adding Listings

1. Go to the admin panel and log in
2. Click **Lands → Add Land**
3. Fill in: title, type, status, price, location, size, description
4. Tick **Is featured** to show a listing on the homepage
5. Upload an image (optional but recommended)

---

## Project Structure

```
jaswill/
├── manage.py
├── requirements.txt
├── jaswill/             ← Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── lands/               ← The main app
│   ├── models.py        ← Land + Enquiry models
│   ├── views.py         ← 3 views: home, list, detail
│   ├── admin.py         ← Admin config
│   └── urls.py
└── templates/jaswill/
    ├── base.html        ← Shared navbar + footer
    ← home.html         ← Homepage with hero, featured, services, contact
    ├── land_list.html   ← All listings with filters
    └── land_detail.html ← Single listing + enquiry form
```

## Models

**Land** — title, type, status, price, location, size_sqm, description, features, image, is_featured

**Enquiry** — name, email, phone, message, linked to a Land (optional)

All enquiries are managed via the admin panel. Mark them as read as you respond.

---

## Deployment Notes

- Change `SECRET_KEY` in settings.py to a real secret (use environment variables)
- Set `DEBUG = False` in production
- Run `python manage.py collectstatic` for static files
- Use gunicorn + nginx in production
