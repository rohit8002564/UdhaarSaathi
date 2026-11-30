
import re
import os
import streamlit as st
from dotenv import load_dotenv
from sarvamai import SarvamAI

from database import (
    save_transaction,
    create_table,
    get_total_outstanding,
    get_today_credit,
    get_today_repayments,
    get_customer_outstanding,
    get_customer_ledger,
    get_customer_history,
    get_all_customers,
    get_customer_summary
)

load_dotenv()

# 1. Configure the application
st.set_page_config(
    page_title="UdhaarSaathi",
    page_icon="🤝",
    layout="wide"
)

# 2. Initialize database
create_table()

# 3. Get dashboard calculations
total_outstanding = get_total_outstanding()
today_credit = get_today_credit()
today_repayments = get_today_repayments()

# 4. Application heading
st.title("🤝 UdhaarSaathi")
st.subheader("Your Voice. Your Hisab. Your Trust.")

st.write(
    "Welcome to your voice-first Udhaar Management Assistant."
)


# Voice transaction parser
def parse_voice_transaction(transcript):

    # Convert Hindi digits into English digits
    digit_map = str.maketrans(
        "०१२३४५६७८९",
        "0123456789"
    )

    text = transcript.translate(digit_map).lower().strip()

    # Identify repayment or new udhaar
    repayment_words = [
        "वापस", "लौटाए", "लौटाया", "चुकाया",
        "जमा", "wapas", "jama", "repaid",
        "returned", "paid"
    ]

    credit_words = [
        "उधार", "udhaar", "liya", "लिया",
        "borrowed", "took"
    ]

    if any(word in text for word in repayment_words):
        transaction_type = "repayment"

    elif any(word in text for word in credit_words):
        transaction_type = "credit"

    else:
        return None

    # Extract customer name and amount
    patterns = [
        r"^\s*(.+?)\s+(?:ने|ne)\s+₹?\s*([\d,]+(?:\.\d+)?)",
        r"^\s*(.+?)\s+(?:borrowed|took|paid|repaid|returned)\s+₹?\s*([\d,]+(?:\.\d+)?)"
    ]

    for pattern in patterns:

        match = re.search(pattern, text)

        if match:

            customer_name = match.group(1).strip(" ,।.!")

            amount = float(
                match.group(2).replace(",", "")
            )

            if customer_name and amount > 0:

                return {
                    "customer_name": customer_name,
                    "amount": amount,
                    "transaction_type": transaction_type
                }

    return None


# 5. Voice Assistant
st.subheader("🎤 Voice Assistant")

if "pending_voice_transaction" not in st.session_state:
    st.session_state.pending_voice_transaction = None

# Version number creates a fresh recording widget
if "voice_input_version" not in st.session_state:
    st.session_state.voice_input_version = 0

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:

    st.warning(
        "Sarvam API key not set. Voice feature is unavailable."
    )

else:

    client = SarvamAI(
        api_subscription_key=api_key
    )

    audio = st.audio_input(
        "Speak your transaction",
        key=f"voice_input_{st.session_state.voice_input_version}"
    )

    if audio:

        st.audio(audio)

        if st.button(
            "Convert Speech to Text",
            key="convert_voice"
        ):

            try:

                with st.spinner("Understanding your voice..."):

                    transcription = client.speech_to_text.transcribe(
                        file=(
                            "recording.wav",
                            audio.getvalue(),
                            "audio/wav"
                        ),
                        model="saaras:v4",
                        mode="codemix",
                        language_code="unknown"
                    )

                spoken_text = transcription.transcript

                st.success(
                    "Speech converted successfully!"
                )

                st.write("**Your spoken words:**")
                st.write(spoken_text)

                st.write("**Detected language:**")
                st.write(transcription.language_code)

                result = parse_voice_transaction(
                    spoken_text
                )

                if result:

                    st.session_state.pending_voice_transaction = result

                else:

                    st.session_state.pending_voice_transaction = None

                    st.warning(
                        "Could not understand the customer, amount "
                        "or transaction type. Please speak again."
                    )

            except Exception as e:

                st.error(
                    f"Speech recognition failed: {e}"
                )

    # Show transaction confirmation
    pending = st.session_state.pending_voice_transaction

    if pending:

        st.divider()
        st.subheader("📝 Confirm Your Transaction")

        st.write(
            f"**Customer:** {pending['customer_name']}"
        )

        st.write(
            f"**Amount:** ₹{pending['amount']:,.2f}"
        )

        transaction_label = (
            "Udhaar (Credit)"
            if pending["transaction_type"] == "credit"
            else "Repayment"
        )

        st.write(
            f"**Transaction:** {transaction_label}"
        )

        st.info(
            f"{pending['customer_name']} ke naam par "
            f"₹{pending['amount']:,.2f} "
            f"{'udhaar' if pending['transaction_type'] == 'credit' else 'repayment'} "
            "save karna hai?"
        )

        # Confirm and save
        if st.button(
            "✅ Confirm and Save",
            key="confirm_voice"
        ):

            save_transaction(
                pending["customer_name"],
                pending["amount"],
                pending["transaction_type"]
            )

            st.session_state.pending_voice_transaction = None

            # Create a fresh voice recording widget
            st.session_state.voice_input_version += 1

            st.success(
                "Transaction successfully saved!"
            )

            st.rerun()

        # Cancel transaction
        if st.button(
            "❌ Cancel",
            key="cancel_voice"
        ):

            st.session_state.pending_voice_transaction = None

            # Create a fresh voice recording widget
            st.session_state.voice_input_version += 1

            st.warning(
                "Transaction cancelled."
            )

            st.rerun()


# 6. Business Overview
st.header("Business Overview")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Total Outstanding",
        f"₹{total_outstanding:,.2f}"
    )

with col2:

    st.metric(
        "Today's New Udhaar",
        f"₹{today_credit:,.2f}"
    )

with col3:

    st.metric(
        "Today's Repayments",
        f"₹{today_repayments:,.2f}"
    )


# 7. Customer Transactions
st.header("Customer Transactions")

customer_name = st.text_input(
    "Customer Name",
    placeholder="Enter customer name"
)

amount = st.number_input(
    "Amount (₹)",
    min_value=0,
    step=100
)

# Save Udhaar transaction
if st.button("Add Udhaar"):

    if customer_name.strip() and amount > 0:

        save_transaction(
            customer_name.strip(),
            amount,
            "credit"
        )

        st.success(
            f"₹{amount:,.2f} udhaar saved for {customer_name.strip()}!"
        )

        st.rerun()

    else:

        st.warning(
            "Please enter a customer name and valid amount."
        )


# 8. Record Customer Repayment
st.header("💰 Record Customer Repayment")

repayment_customer = st.text_input(
    "Customer Name for Repayment",
    placeholder="Enter customer name"
)

repayment_amount = st.number_input(
    "Repayment Amount (₹)",
    min_value=0,
    step=100,
    key="repayment_amount"
)

if repayment_customer.strip():

    customer_balance = get_customer_outstanding(
        repayment_customer.strip()
    )

    st.info(
        f"Outstanding balance: ₹{customer_balance:,.2f}"
    )


if st.button("Record Repayment"):

    if not repayment_customer.strip() or repayment_amount <= 0:

        st.warning(
            "Please enter a customer name and valid amount."
        )

    else:

        customer_balance = get_customer_outstanding(
            repayment_customer.strip()
        )

        if customer_balance <= 0:

            st.error(
                "This customer has no outstanding balance."
            )

        elif repayment_amount > customer_balance:

            st.error(
                f"Repayment cannot exceed the outstanding balance "
                f"of ₹{customer_balance:,.2f}."
            )

        else:

            save_transaction(
                repayment_customer.strip(),
                repayment_amount,
                "repayment"
            )

            st.success(
                f"₹{repayment_amount:,.2f} repayment recorded "
                f"for {repayment_customer.strip()}!"
            )

            st.rerun()


# 9. Customer-wise Ledger
st.header("📒 Customer-wise Ledger")

ledger_records = get_customer_ledger()

if ledger_records:

    ledger_data = []

    for customer, total_udhaar, total_repaid in ledger_records:

        balance = total_udhaar - total_repaid

        ledger_data.append({

            "Customer Name": customer,

            "Total Udhaar (₹)": total_udhaar,

            "Total Repaid (₹)": total_repaid,

            "Outstanding (₹)": balance

        })

    st.dataframe(
        ledger_data,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No customer transactions available yet."
    )


# 10. Individual Customer History
st.header("🔍 Individual Customer History")

customer_list = get_all_customers()

if customer_list:

    history_customer = st.selectbox(
        "Select Customer to View History",
        customer_list,
        key="history_customer"
    )

    if history_customer:

        history_records = get_customer_history(
            history_customer.strip()
        )

        if history_records:

            # Customer Account Summary
            total_udhaar, total_repaid, balance = get_customer_summary(
                history_customer
            )

            st.subheader(
                f"Account Summary: {history_customer}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Total Udhaar",
                    f"₹{total_udhaar:,.2f}"
                )

            with col2:

                st.metric(
                    "Total Repaid",
                    f"₹{total_repaid:,.2f}"
                )

            with col3:

                st.metric(
                    "Outstanding Balance",
                    f"₹{balance:,.2f}"
                )

            # Transaction History
            st.subheader(
                f"Transaction History: {history_customer}"
            )

            history_data = []

            for transaction_type, amount, created_at in history_records:

                history_data.append({

                    "Transaction Type": transaction_type.title(),

                    "Amount (₹)": amount,

                    "Date & Time": created_at

                })

            st.dataframe(
                history_data,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning(
                "No transaction history found for this customer."
            )

else:

    st.info(
        "No customers available yet."
    )
