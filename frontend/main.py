import os

import httpx
import streamlit as st
from calculator_models import CalculationRequest, CalculationResponse
from pydantic import ValidationError

BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000").rstrip("/")
REQUEST_TIMEOUT = httpx.Timeout(10.0, connect=2.0)

st.title("Simple Calculator API")
st.caption(f"Backend: {BASE_URL}")

# Inputs
id_val = st.number_input("ID", value=0, step=1)
a_val = st.number_input("A", value=0.0)
b_val = st.number_input("B", value=0.0)

payload = CalculationRequest(id=int(id_val), a=float(a_val), b=float(b_val))


def call_api(path: str):
    try:
        with httpx.Client(timeout=REQUEST_TIMEOUT) as client:
            res = client.post(f"{BASE_URL}{path}", json=payload.model_dump())
            res.raise_for_status()
            return CalculationResponse.model_validate(res.json()).model_dump()
    except (httpx.HTTPError, ValidationError) as e:
        return {"error": str(e)}

col1, col2 = st.columns(2)

with col1:
    if st.button("Add"):
        st.json(call_api("/add"))

with col2:
    if st.button("Subtract"):
        st.json(call_api("/sub"))
