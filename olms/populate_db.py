import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'olms.settings')
django.setup()

from courses.models import Course, Module, Lecture
from enrollments.models import Enrollment
from reviews.models import Review

print("Clearing database...")
Course.objects.all().delete()
Module.objects.all().delete()
Lecture.objects.all().delete()
Enrollment.objects.all().delete()
Review.objects.all().delete()

print("Generating premium dummy data...")

# Create Courses
c1 = Course.objects.create(
    title="Mastering Advanced Python & AI",
    description="Dive deep into Python architecture, machine learning algorithms, and agentic AI frameworks to build the tools of tomorrow.",
    price=199,
    level="Advanced",
    instructor=1,
    category=1,
    is_published=True
)

c2 = Course.objects.create(
    title="Full-Stack Engineering: Django to React",
    description="Learn how to build, deploy, and scale highly robust web applications utilizing Django REST Framework as a powerful backend API.",
    price=149,
    level="Intermediate",
    instructor=2,
    category=2,
    is_published=True
)

c3 = Course.objects.create(
    title="UI/UX Masterclass: Designing the Future",
    description="A breathtaking comprehensive guide to building beautiful, accessible, and ultra-premium modern interfaces without reliance on massive bloated frameworks.",
    price=299,
    level="Beginner",
    instructor=1,
    category=3,
    is_published=True
)

c4 = Course.objects.create(
    title="Ethical Hacking & Cloud Security",
    description="Secure your AWS architecture and understand the advanced infiltration tactics used by modern red-teams to protect your assets.",
    price=249,
    level="Advanced",
    instructor=3,
    category=4,
    is_published=True
)

# Modules for c1
m1 = Module.objects.create(course=c1.id, title="Python Architecture & Meta-programming")
m2 = Module.objects.create(course=c1.id, title="Neural Networks from Scratch")

# Lectures for c1
Lecture.objects.create(module=m1.id, title="Understanding Metaclasses", content="Deeply examining how Python constructs classes.")
Lecture.objects.create(module=m1.id, title="Decorators & Async Generators", content="Event loops and non-blocking architecture.")
Lecture.objects.create(module=m2.id, title="Backpropagation Theory", content="The core calculus powering deep learning.")
Lecture.objects.create(module=m2.id, title="Building the Output Layer", content="Implementing softmax cross-entropy.")

# Modules for c3
m3 = Module.objects.create(course=c3.id, title="Vanilla CSS Architecture")
Lecture.objects.create(module=m3.id, title="CSS Variables and Theming", content="Connecting dark/light modes.")
Lecture.objects.create(module=m3.id, title="Glassmorphism 2.0", content="Optimizing heavy blur filters for stable 60fps scrolling.")

# Enrollments (Assuming the current logged in testing student would have ID 1 or we just populate some data)
# Frontend mostly just fetches all enrollments directly in this mock application.
Enrollment.objects.create(student=1, course=c1.id, status="enrolled")
Enrollment.objects.create(student=1, course=c3.id, status="completed")
Enrollment.objects.create(student=2, course=c2.id, status="enrolled")

# Reviews
Review.objects.create(
    student=1, course=c1.id, rating=5, 
    comment="Absolutely mind-blowing course. The pacing is perfect and the AI engineering concepts are incredibly clear. Saved me months of research."
)
Review.objects.create(
    student=2, course=c1.id, rating=4, 
    comment="Very solid content, though a bit fast for absolute beginners. Requires strong OOP knowledge."
)
Review.objects.create(
    student=1, course=c3.id, rating=5, 
    comment="This completely transformed how I think about CSS architectures. The glassmorphism project is pure gold."
)
Review.objects.create(
    student=3, course=c2.id, rating=5, 
    comment="The best Django deployment tutorial on the internet right now."
)

print("Premium database population successful! You can now view the courses in the frontend.")
