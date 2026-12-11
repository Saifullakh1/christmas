## How to install application for the first time

1. From terminal run command `https://github.com/Saifullakh1/christmas`
2. After clone run `cd store`
3. From terminal run command `python3 -m venv env`
4. Then run `source env/bin/activate`
5. Then run `pip install -r requirements.txt` for install all requirements
6. Then run `python3 manage.py makemigrations`
7. Then run `python3 manage.py migrate`
8. Create `python3 manage.py createsuperuser` superuser

## How to run app on your local machine


1. Run `python3 manage.py runserver` you should have running app in your machine

## In-app holiday greetings

Run `python manage.py migrate` before starting the server with the new pages.

Create two accounts with different email addresses. While signed into one account, enter the other account's email address in the greeting form. Sign into the recipient's account and open the bell in the header to read the greeting. Delivery uses the site's notifications, so SMTP setup is unnecessary.
