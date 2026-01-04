"""
WSGI config for student_project project.

It exposes the WSGI callable as a module-level variable named ``application``.
"""

import os
from django.core.wsgi import get_wsgi_application

# تحديد إعدادات Django الخاصة بالمشروع
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_project.settings')

# إنشاء callable يمكن للخادم استخدامه
application = get_wsgi_application()
