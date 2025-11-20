# # # app.py

# # import os
# # from flask_cors import CORS
# # from flask import Flask, request, Response
# # from twilio.twiml.messaging_response import MessagingResponse
# # from twilio.rest import Client
# # from sqlalchemy import create_engine
# # from sqlalchemy.orm import sessionmaker
# # from dotenv import load_dotenv
# # from models import Review, Base

# # load_dotenv()

# # app = Flask(__name__)
# # CORS(app)  # <-- this allows requests from any origin

# # # Configure Twilio client
# # twilio_client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))

# # # Setup Postgres DB
# # DATABASE_URL = os.getenv("DATABASE_URL")
# # engine = create_engine(DATABASE_URL)
# # Base.metadata.create_all(engine)
# # DBSession = sessionmaker(bind=engine)

# # # Simple in-memory sessions for conversation state
# # sessions = {}

# # @app.route("/webhook/twilio", methods=['POST'])
# # def whatsapp_webhook():
# #     incoming_msg = request.form.get('Body', "").strip()
# #     sender = request.form.get('From', "")  # e.g., "whatsapp:+12345"
# #     resp = MessagingResponse()
# #     msg = resp.message()

# #     # Initialize session if not exists
# #     if sender not in sessions:
# #         sessions[sender] = {"step": "askProduct", "temp": {}}

# #     session = sessions[sender]
# #     step = session["step"]

# #     if step == "askProduct":
# #         msg.body("Which product is this review for?")
# #         session["step"] = "getProduct"
# #     elif step == "getProduct":
# #         session["temp"]["product_name"] = incoming_msg
# #         msg.body("What's your name?")
# #         session["step"] = "getName"
# #     elif step == "getName":
# #         session["temp"]["user_name"] = incoming_msg
# #         msg.body(f"Please send your review for {session['temp']['product_name']}.")
# #         session["step"] = "getReview"
# #     elif step == "getReview":
# #         session["temp"]["product_review"] = incoming_msg

# #         # Save to DB
# #         db = DBSession()
# #         rev = Review(
# #             contact_number=sender,
# #             user_name=session["temp"]["user_name"],
# #             product_name=session["temp"]["product_name"],
# #             product_review=session["temp"]["product_review"]
# #         )
# #         db.add(rev)
# #         db.commit()
# #         db.close()

# #         msg.body(f"Thanks {rev.user_name} — your review for {rev.product_name} has been recorded.")
# #         # reset session
# #         del sessions[sender]
# #     else:
# #         msg.body("Send ‘Hi’ to start.")

# #     return Response(str(resp), mimetype="application/xml")


# # @app.route("/api/reviews", methods=['GET'])
# # def get_reviews():
# #     db = DBSession()
# #     all_reviews = db.query(Review).order_by(Review.created_at.desc()).all()
# #     db.close()
# #     result = []
# #     for r in all_reviews:
# #         result.append({
# #             "id": r.id,
# #             "contact_number": r.contact_number,
# #             "user_name": r.user_name,
# #             "product_name": r.product_name,
# #             "product_review": r.product_review,
# #             "created_at": r.created_at.isoformat()
# #         })
# #     return {"reviews": result}


# # if __name__ == "__main__":
# #     app.run(port=int(os.getenv("FLASK_PORT", 3000)))

# # app.py

# import os
# from flask import Flask, request, Response
# from twilio.twiml.messaging_response import MessagingResponse
# from twilio.rest import Client
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from dotenv import load_dotenv
# from models import Review, Base

# load_dotenv()

# app = Flask(__name__)

# # Configure Twilio client
# twilio_client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))

# # Setup Postgres DB
# DATABASE_URL = os.getenv("DATABASE_URL")
# engine = create_engine(DATABASE_URL)
# Base.metadata.create_all(engine)
# DBSession = sessionmaker(bind=engine)

# # Simple in-memory sessions for conversation state
# sessions = {}

# @app.route("/webhook/twilio", methods=['POST'])
# def whatsapp_webhook():
#     incoming_msg = request.form.get('Body', "").strip()
#     sender = request.form.get('From', "")  # e.g., "whatsapp:+12345"
#     resp = MessagingResponse()
#     msg = resp.message()

#     # Initialize session if not exists
#     if sender not in sessions:
#         sessions[sender] = {"step": "askProduct", "temp": {}}

#     session = sessions[sender]
#     step = session["step"]

#     if step == "askProduct":
#         session["temp"]["product_name"] = incoming_msg
#         session["step"] = "askName"
#         msg.body("Which product is this review for?")
#     elif step == "askName":
#         session["temp"]["user_name"] = incoming_msg
#         session["step"] = "askReview"
#         msg.body("What's your name?")
#     elif step == "askReview":
#         session["temp"]["product_review"] = incoming_msg

#         # Save to DB
#         db = DBSession()
#         try:
#             rev = Review(
#                 contact_number=sender,
#                 user_name=session["temp"]["user_name"],
#                 product_name=session["temp"]["product_name"],
#                 product_review=session["temp"]["product_review"]
#             )
#             db.add(rev)
#             db.commit()
#             db.refresh(rev)  # refresh to prevent DetachedInstanceError

#             msg.body(f"Thanks {rev.user_name} — your review for {rev.product_name} has been recorded.")
#         except Exception as e:
#             db.rollback()
#             msg.body("Oops! Something went wrong while saving your review.")
#         finally:
#             db.close()

#         # reset session
#         del sessions[sender]
#     else:
#         msg.body("Send ‘Hi’ to start.")

#     return Response(str(resp), mimetype="application/xml")


# @app.route("/api/reviews", methods=['GET'])
# def get_reviews():
#     db = DBSession()
#     try:
#         all_reviews = db.query(Review).order_by(Review.created_at.desc()).all()
#         result = [
#             {
#                 "id": r.id,
#                 "contact_number": r.contact_number,
#                 "user_name": r.user_name,
#                 "product_name": r.product_name,
#                 "product_review": r.product_review,
#                 "created_at": r.created_at.isoformat()
#             }
#             for r in all_reviews
#         ]
#         return {"reviews": result}
#     finally:
#         db.close()


# if __name__ == "__main__":
#     app.run(port=int(os.getenv("FLASK_PORT", 3000)))


# app.py

import os
from flask import Flask, request, Response
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from models import Review, Base
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure Twilio client
twilio_client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))

# Setup Postgres DB
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)
DBSession = sessionmaker(bind=engine)

# Simple in-memory sessions for conversation state
sessions = {}

@app.route("/webhook/twilio", methods=['POST'])
def whatsapp_webhook():
    incoming_msg = request.form.get('Body', "").strip()
    sender = request.form.get('From', "")  # e.g., "whatsapp:+12345"
    resp = MessagingResponse()
    msg = resp.message()

    # Initialize session if not exists
    if sender not in sessions:
        sessions[sender] = {"step": "askStart", "temp": {}}

    session = sessions[sender]
    step = session["step"]

    if step == "askStart":
        session["step"] = "askProduct"
        msg.body("Which product is this review for?")
    elif step == "askProduct":
        session["temp"]["product_name"] = incoming_msg
        session["step"] = "askName"
        msg.body("What's your name?")
    elif step == "askName":
        session["temp"]["user_name"] = incoming_msg
        session["step"] = "askReview"
        product_name = session["temp"]["product_name"]
        msg.body(f"Please send your review for {product_name}.")
    elif step == "askReview":
        session["temp"]["product_review"] = incoming_msg

        # Save to DB
        db = DBSession()
        try:
            rev = Review(
                contact_number=sender,
                user_name=session["temp"]["user_name"],
                product_name=session["temp"]["product_name"],
                product_review=session["temp"]["product_review"]
            )
            db.add(rev)
            db.commit()
            db.refresh(rev)  # prevent DetachedInstanceError

            msg.body(f"Thanks {rev.user_name} — your review for {rev.product_name} has been recorded.")
        except Exception as e:
            db.rollback()
            msg.body("Oops! Something went wrong while saving your review.")
        finally:
            db.close()

        # reset session
        del sessions[sender]
    else:
        msg.body("Send ‘Hi’ to start.")

    return Response(str(resp), mimetype="application/xml")


@app.route("/api/reviews", methods=['GET'])
def get_reviews():
    db = DBSession()
    try:
        all_reviews = db.query(Review).order_by(Review.created_at.desc()).all()
        result = [
            {
                "id": r.id,
                "contact_number": r.contact_number,
                "user_name": r.user_name,
                "product_name": r.product_name,
                "product_review": r.product_review,
                "created_at": r.created_at.isoformat()
            }
            for r in all_reviews
        ]
        return {"reviews": result}
    finally:
        db.close()


if __name__ == "__main__":
    app.run(port=int(os.getenv("FLASK_PORT", 3000)))
