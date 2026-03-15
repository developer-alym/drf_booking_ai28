from django.contrib.admin.templatetags.admin_list import pagination

1. pip install django
2. pip install djangorestframework
3. django-admin startproject mysite
4. cd mysite
5. python manage.py startapp hotel_app
6. settings.py
7. models.py
8. python manage.py makemigrations & migrate
9. python manage.py createsuperuser
10. serializers.py -> __all__
11. views.py -> viewsets
12. urls.py -> router
13. расширение
14. modeltranslation(en, ky)
15. admin.py -> inline
16. filters: search, ordering, filter.py
17. pagination - нагрузка/куч келбеш учун - Server(backend)
18. swagger -> авто докментация(backend) -> (backend+frontend)
19. serializers.py -> list/detail, related_name
20. views.py -> list/detail, generics
21. urls.py - > list/detail, path
22. расширение -> serializers.py --> hotel_detail(images, rooms, review), review(user, username)
23. authorization -> jwt token
24. postman -> testing(backend)
25. permission -> review(user, CheckReviewOwner)
26. permission -> hotel (owner, CheckOwner)
27. method(функция) -> hotel(count_ratin, avg_rating)
28. pip freeze > requirements.txt
29. Booking -> Github -> AWS(Server)








