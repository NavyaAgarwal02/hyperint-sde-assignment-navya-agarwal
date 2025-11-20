# WhatsApp Product Review Collector

A full-stack project to collect product reviews via WhatsApp using **Twilio**, store them in a **PostgreSQL** database, and display them in a **React** frontend table.

---

## Table of Contents

- [Features](#features)  
- [Tech Stack](#tech-stack)  
- [Project Structure](#project-structure)  
- [Setup Instructions](#setup-instructions)  
- [Usage](#usage)  
- [Database](#database)  
- [Frontend](#frontend)  
- [Environment Variables](#environment-variables)  
- [Future Improvements](#future-improvements)  

---

## Features

- Interactive WhatsApp conversation flow to collect reviews:
- Store reviews in PostgreSQL using SQLAlchemy ORM.
- API endpoint to fetch reviews for frontend display or external use.
- Beautiful React table to display all collected reviews.

---

## Tech Stack

- **Backend:** Python, Flask, SQLAlchemy, Twilio API  
- **Database:** PostgreSQL  
- **Frontend:** React.js  
- **Deployment Tools:** Ngrok (for local testing), Twilio WhatsApp sandbox  

---

## Project Structure
```
whatsapp-review-python/
│
├─ backend/
│ ├─ app.py # Main Flask app
│ ├─ models.py # SQLAlchemy models
│ ├─ .env # Environment variables
│ └─ venv/ # Virtual environment
│
└─ frontend/
├─ src/
│ ├─ components/
│ │ └─ ReviewsTable.js # React table component
│ └─ App.js
├─ package.json
└─ .env
```

---

## Setup Instructions

### Backend

1. Clone the repository:
```bash
git clone <repo-url>
cd whatsapp-review-python/backend
```

2. Create and activate a virtual environment:

```
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Configure .env with your credentials:

```
TWILIO_ACCOUNT_SID=<your_twilio_sid>
TWILIO_AUTH_TOKEN=<your_twilio_auth_token>
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/reviewsDB
FLASK_PORT=3000
```

5. Create the PostgreSQL database (if not already created):

```
CREATE DATABASE reviewsDB;
```

6. Run the backend server:

```
python app.py
```

The server will run at http://127.0.0.1:3000.

### Frontend
1. Navigate to the frontend folder:

```
cd ../frontend
```

2. Install dependencies:
   
```
npm install
```

3. Configure .env:

```
PORT=3001
REACT_APP_API_BASE=http://localhost:3000
```

4. Start the React app:

```
npm start
```

The frontend will run at http://localhost:3001 (or another available port).

### Usage
1. Send a WhatsApp message to your Twilio sandbox number:
```
Hi
```
2. Follow the conversation flow:
```
Server asks: "Which product is this review for?"

You reply with product name.

Server asks: "What's your name?"

You reply with your name.

Server asks: "Please send your review for [product]."

You send your review.

Server confirms: "Thanks [Name] — your review for [Product] has been recorded."
```

3. View all reviews in the frontend table.

### Database

- The backend automatically creates the reviews table using SQLAlchemy models.

- To verify or manage the table in pgAdmin:

   ##### 1.  Open pgAdmin.
   ##### 2.  Right-click Servers → Create → Server…
   ##### 3.  Under General, name it WhatsappReviewsDB.
   ##### 4.  Switch to Connection tab:

   - Host: ```localhost```
   - Port: ```5432```
   - Maintenance DB: ```reviewsDB```
   - Username: ```postgres```
   - Password: ```your password```

   ##### 5. Connect and expand the database → Schemas → public → Tables → review table.

- To delete all entries:

```DELETE FROM review;```

### Environment Variables
#### Backend (.env)

```
TWILIO_ACCOUNT_SID=<your_twilio_sid>
TWILIO_AUTH_TOKEN=<your_twilio_auth_token>
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/reviewsDB
FLASK_PORT=3000
```

#### Frontend (.env)

```
PORT=3001
REACT_APP_API_BASE=http://localhost:3000
```
### Future Improvements
- Add authentication for admin to view or delete reviews.

- Pagination and search in React table.

- Deploy backend with Docker and frontend on Netlify/Vercel.

- Add sentiment analysis on collected reviews.







