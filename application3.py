
import streamlit as st

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="UPI Fraud Detection Awareness",
    page_icon="🔐",
    layout="centered"
)

# ==========================================
# 2. MAIN HEADER
# ==========================================

st.title("🔐 UPI Fraud Detection Awareness")

st.subheader("Stay Alert – Stay Safe – Protect Your Money")

st.write(
    "Welcome to the UPI Fraud Awareness Assistant! "
    "This chatbot helps you understand common UPI scams, "
    "identify suspicious activities and learn how to "
    "make digital payments safely."
)

# ==========================================
# 3. EDUCATIONAL DISCLAIMER
# ==========================================

st.info(
    "📚 EDUCATIONAL PURPOSE: "
    "This chatbot is developed as a student educational "
    "project to spread awareness about UPI frauds and "
    "digital payment safety. It provides basic guidance "
    "and is not an official banking or fraud detection service."
)

# ==========================================
# 4. IMPORTANT SAFETY TIPS
# ==========================================

st.subheader("🛡️ 5 Golden Rules for Safe UPI Payments")

with st.container(border=True):

    st.markdown("""
    1. 🔑 **Never share your UPI PIN or OTP** with anyone.

    2. 💰 **PIN is required to SEND money, not to RECEIVE money.**

    3. 📱 **Never install unknown applications** sent through links.

    4. 🔍 **Always verify payment requests** before clicking APPROVE.

    5. 🚫 **Never scan an unknown QR code** to receive money.
    """)

st.warning(
    "⚠️ Never share your UPI PIN, OTP, password "
    "or banking details with anyone!"
)

st.success(
    "💡 Think Before You Click, Scan or Pay!"
)

# ==========================================
# 5. FRAUD WARNING MESSAGES
# ==========================================

warning1 = """
⚠️ **WARNING 1: RECEIVE MONEY / UPI PIN SCAM**

**Fraud Type:** Entering a UPI PIN to receive cashback
or lottery winnings.

**Chatbot:**

This is a scam! You never need to enter your UPI PIN
or scan a QR code to receive money.

A UPI PIN is used to authorise payments from your account.

Do not enter your PIN. Decline the request immediately
and block or report the sender.
"""

warning2 = """
⚠️ **WARNING 2: FAKE PAYMENT REQUEST SCAM**

**Fraud Type:** A random pop-up request asking you
to approve a payment.

**Chatbot:**

This may be a scam. A stranger has sent you a
Payment Request disguised as a refund or prize.

If you click APPROVE, money may be deducted
from your bank account.

Do not approve this transaction. Decline the request
immediately.
"""

# ==========================================
# 6. OTHER SCENARIO RESPONSES
# ==========================================

email_response = """
⚠️ **EMAIL PHISHING / FAKE KYC SCAM**

Someone has sent you an email asking you to update
your bank KYC through a link.

Please enter the sender's Email-ID below so that
I can help you examine it.

Do not click the link.
"""

instamart_response = """
✅ **GENUINE CUSTOMER SUPPORT**

If you open the official Online Shopping application yourself
and find an Inquiry or Help option inside the app,
it is generally a safer way to contact customer support.

You can use this facility to ask about your order.

Remember:

1. Use the official application.
2. Never share your UPI PIN or OTP.
3. Never approve a payment request to receive a refund.
4. Do not follow links sent by unknown callers.
"""

uber_response = """
⚠️ **FAKE CUSTOMER SUPPORT CALL**

You were charged Rs. 400 for an Uber ride
while the actual fare was Rs. 250.

A caller is asking you to download an application
through a link to file your complaint.

**Chatbot Advice:**

Do not install any untrusted application.

File your complaint through the official application
using which you booked the ride.

Do not click the link shared by the caller.

Contact official customer support through the original
Uber application.
"""

qr_response = """
⚠️ **QR CODE FRAUD**

Someone is asking you to scan a QR code
to receive money.

This can be a scam.

You do not need to scan a QR code or enter
your UPI PIN to receive money.

Do not scan unknown QR codes.
"""

refund_response = """
⚠️ **FAKE REFUND / CASHBACK SCAM**

Someone is offering you cashback or a refund
and asking you to approve a payment.

Do not approve unknown payment requests.

Check your refund through the official application.

Never share your UPI PIN or OTP.
"""

screen_response = """
⚠️ **SCREEN SHARING APP SCAM**

Someone is asking you to install an application
such as AnyDesk to solve a payment problem.

Do not install unknown applications.

Never share your screen with strangers,
especially while using banking applications.
"""

money_response = """
🚨 **IF YOU HAVE LOST MONEY**

Follow these steps immediately:

1. Call the Cyber Crime Helpline: 1930.
2. Visit https://www.cybercrime.gov.in
3. Contact your bank immediately.
4. Save transaction details and screenshots.
5. Report the fraudulent transaction.

Do not share your OTP or PIN with anyone
who promises to recover your money.
"""

# ==========================================
# 7. EMAIL CHECKING FUNCTION
# ==========================================

def check_email(email):

    email = email.lower().strip()

    if "@" not in email or "." not in email.split("@")[-1]:
        return "Please enter a valid email address."

    domain = email.split("@")[-1]

    common_email_domains = [
        "gmail.com",
        "yahoo.com",
        "outlook.com",
        "hotmail.com"
    ]

    if domain in common_email_domains:

        return """
⚠️ **WARNING: EMAIL NEEDS VERIFICATION**

The sender is using a public email service.

This does not prove that the sender is fraudulent,
but it is not proof of an official banking identity either.

**Chatbot Advice:**

Do not click the link.

Contact your bank through its official application
or website to verify the message.
"""

    else:

        return """
⚠️ **EMAIL DOMAIN NEEDS VERIFICATION**

The email uses a custom domain.

However, this does NOT automatically mean
that the email is genuine.

Please verify the exact sender address with
your bank through its official application or website.

Do not click the link until it is verified.
"""

# ==========================================
# 8. CHATBOT REPLY FUNCTION
# ==========================================

def chatbot_reply(message):

    message = message.lower()

    # Email phishing
    if any(word in message for word in
           ["email", "mail", "kyc", "phishing"]):

        return email_response

    # Genuine customer support
    elif any(word in message for word in
             ["instamart", "online shopping", "order inquiry", "official support"]):

        return instamart_response

    # Fake customer support
    elif any(word in message for word in
             ["uber", "400 rupees", "250 rupees",
              "customer care", "install an app"]):

        return uber_response

    # UPI PIN scam
    elif any(word in message for word in
             ["upi pin", "receive money", "lottery winnings"]):

        return warning1

    # Collect Request scam
    elif any(word in message for word in
             ["collect request", "approve payment",
              "payment pop-up", "payment popup"]):

        return warning2

    # QR code scam
    elif any(word in message for word in
             ["qr code", "scan qr", "scan a qr"]):

        return qr_response

    # Refund scam
    elif any(word in message for word in
             ["refund", "cashback", "prize"]):

        return refund_response

    # Screen sharing scam
    elif any(word in message for word in
             ["anydesk", "screen sharing", "screen share"]):

        return screen_response

    # Lost money
    elif any(word in message for word in
             ["lost money", "money deducted", "fraud happened",
              "already cheated"]):

        return money_response

    # Greeting
    elif any(word in message for word in
             ["hello", "hi", "hey"]):

        return """
Hello! 😊

I can help you with:

1. Email phishing
2. Fake customer support calls
3. UPI PIN scams
4. Collect Request scams
5. QR code fraud
6. Fake refunds
7. Screen sharing scams
8. Lost money through UPI fraud

What would you like to know?
"""

    # Default response
    else:

        return """
I am not sure about this situation.

Please describe what happened.

You can ask me about email phishing,
fake customer support, QR codes,
UPI PIN scams or payment requests.
"""

# ==========================================
# 9. INITIALIZE CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": """
Hi there! 👋

I am your UPI Fraud Awareness Assistant.

I am here to help you identify online scams,
keep your money safe, and learn how to use
UPI securely.

How can I help you today?
"""
        }
    ]

if "waiting_for_email" not in st.session_state:

    st.session_state.waiting_for_email = False

# ==========================================
# 10. QUICK QUESTION BUTTONS
# ==========================================

st.subheader("💡 Choose a Situation")

st.write("Click on any situation to get advice from the chatbot.")

questions = [
    "I received an email asking me to update KYC.",
    "Someone asks me to enter my UPI PIN to receive money.",
    "I received a Collect Request.",
    "Is Instamart in-app support safe?",
    "An Uber caller asks me to install an app.",
    "Someone asks me to scan a QR code.",
    "I received a fake cashback offer.",
    "Someone asks me to install AnyDesk.",
    "I have lost money through UPI fraud."
]

for question in questions:

    if st.button(question, use_container_width=True):

        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        answer = chatbot_reply(question)

        if answer == email_response:

            st.session_state.waiting_for_email = True

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        st.rerun()

# ==========================================
# 11. CHAT HISTORY
# ==========================================

st.divider()

st.subheader("💬 Chat Conversation")

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

# ==========================================
# 12. USER INPUT
# ==========================================

user_input = st.chat_input("Type your question here...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Check if chatbot is waiting for email address
    if st.session_state.waiting_for_email:

        answer = check_email(user_input)

        st.session_state.waiting_for_email = False

    else:

        answer = chatbot_reply(user_input)

        if answer == email_response:

            st.session_state.waiting_for_email = True

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    st.rerun()

# ==========================================
# 13. ABOUT THIS PROJECT
# ==========================================

st.divider()

with st.expander("📚 About This Project"):

    st.write("""
    **Problem:**

    People lose money through fake UPI transactions,
    fraudulent links and QR codes because they
    may not know how to identify scams.

    **Chatbot Solution:**

    1. Guides users when they describe a suspicious situation.
    2. Explains different types of UPI fraud.
    3. Provides warnings and safety suggestions.
    4. Guides victims on reporting fraud.

    **Purpose:**

    To create awareness among students, parents
    and other people about safe UPI usage.

    **Technology Used:**

    - Python
    - Streamlit
    - Rule-based chatbot
    """)

# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "🔐 Stay Alert, Stay Safe! | Cyber Crime Helpline: 1930"
)
