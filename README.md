# Notes App

A simple Django and ReactJS notes app to take notes and user can login and logout also.
---

## Features

- View available notes
- Create your notes
- Delete your notes
- Login
- Logout
---

## Tech Stack

- Python 3
- Django 
- Mysql
- ReactJs

---

## Setup Instructions

1. **Clone the repository** (or unzip):
   ```bash
   git clone https://github.com/chebrolusrikanth/-i2Global.git
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate 
   ```

3. **Install Django**:
   ```bash
   pip install django
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Load seed data (optional)**:
   ```bash
   python manage.py loaddata seed_data.json
   ```

6. **Run the server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the app** at:
   ```
   http://127.0.0.1:8000/
   ```

8. **Creating react app**
   ```
   npx create-react-app 
   ```

9. **Run the server**:
   ```bash
   npm start
   ```
   
10. **Access the app** at:
   ```
   http://localhost:3000/
---

## Sample cURL Requests

### Creating account:
```bash
curl -X POST http://localhost:3000/register"
```

---

## Author

- Chebrolu Bala Sai Srikanth

## Images
![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)