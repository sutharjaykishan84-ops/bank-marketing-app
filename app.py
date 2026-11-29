import streamlit as st

YOUR_NAME = "Your Name"  # <-- change this to your own name

st.set_page_config(page_title="Bank Marketing Decision Tree", page_icon="🌳")

st.title("Bank Marketing: Decision Tree Classifier")
st.write(
    "Predict whether a customer will subscribe to a term deposit based on "
    "their demographic and behavioral data. Dataset: UCI Bank Marketing (ID 222)."
)
st.caption(f"Created by {YOUR_NAME}")


def tree(age, housing, loan, contact, month, pout):
    path = []
    if pout == "success":
        path.append("Previous outcome = success")
        p = 0.65
    elif month in ("mar", "sep", "oct", "dec"):
        path.append(f"Last contact month is {month} (high-response month)")
        if age <= 25 or age >= 60:
            path.append(f"Age is {age} (student or senior range)")
            p = 0.55
        elif contact == "cellular" and housing == "no":
            path.append("Cellular contact and no housing loan")
            p = 0.35
        else:
            path.append("Other profile")
            p = 0.2
    else:
        path.append(f"Last contact month is {month} (regular month)")
        if age >= 60:
            path.append("Age 60 or above")
            p = 0.3
        elif housing == "no" and loan == "no" and contact == "cellular":
            path.append("No loans and cellular contact")
            p = 0.15
        else:
            path.append("Has loan or telephone contact")
            p = 0.07
    return p, path


with st.container(border=True):
    st.subheader("Try the predictor")
    st.write("Enter the customer details and see the decision path of the tree.")

    c1, c2 = st.columns(2)
    age = c1.number_input("Age", 18, 95, 35)
    job = c2.selectbox("Job", ["admin", "blue-collar", "management", "retired",
                               "student", "technician", "services", "unemployed"])
    housing = c1.selectbox("Housing loan", ["yes", "no"])
    loan = c2.selectbox("Personal loan", ["no", "yes"])
    contact = c1.selectbox("Contact type", ["cellular", "telephone"])
    month = c2.selectbox("Last contact month", ["jan", "feb", "mar", "apr", "may", "jun",
                                                "jul", "aug", "sep", "oct", "nov", "dec"])
    pout = st.selectbox("Previous campaign outcome", ["nonexistent", "failure", "success"])

    if st.button("Predict"):
        p, path = tree(age, housing, loan, contact, month, pout)
        if p >= 0.5:
            st.success("Likely to subscribe (Yes)")
        else:
            st.error("Unlikely to subscribe (No)")
        st.progress(p, text=f"Estimated probability: {round(p * 100)}%")
        st.markdown("**Decision path**")
        for i, step in enumerate(path, 1):
            st.write(f"{i}. {step}")

    st.info(
        "This demo uses a small, illustrative rule-based tree. "
        "These are not the results of a trained model."
    )
