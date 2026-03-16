# Django

## cmds
- create a project `django-admin startproject <projectname>`
- run server `python manage.py runserver`
- create a new app `django-admin startapp <appname>`
- migrations are the operations that we perform on the db
- To apply migrations to the DB run `python manage.py migrate`
- create a superuser `python manage.py createsuperuser`
- django uses ORM (object relational model) for custom modules
- To create migrations for a new model or a app use `python manage.py makemigrations`
- we have to configure which models we can edit from the admin UI
- To open the django shell `python manage.py shell`
- after opening the shell we can get the data from the models and query it as we like
    - we can filter, exclude, create, ...