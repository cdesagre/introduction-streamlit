# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 17:10:56 2026

@author: CDES1
"""

# --------------------------------------------------------------------------- #
# Imports 
# --------------------------------------------------------------------------- #

import numpy as np
import plotly.graph_objects as go
import streamlit as st 

from scipy.stats import norm
from datetime import datetime, timedelta 

# --------------------------------------------------------------------------- #
# Logic 
# --------------------------------------------------------------------------- # 


def black_scholes(S, K, T, r, sigma, option_type="call"):

    S = np.asarray(S, dtype=float)

    if T <= 0:
        if option_type == "call":
            return np.maximum(S - K, 0)
        elif option_type == "put":
            return np.maximum(K - S, 0)
        raise ValueError("Invalid option type")

    if np.any(S <= 0) or K <= 0 or sigma <= 0:
        raise ValueError("S, K and sigma must be positive")

    d1 = (
        np.log(S / K) +
        (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        return S * norm.cdf(d1) - K * np.exp(-r*T) * norm.cdf(d2)

    elif option_type == "put":
        return K * np.exp(-r*T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    raise ValueError("Invalid option type")


def payoff(K, T, r, sigma, option_type="call"):

    S = np.linspace(K * 0.5, K * 1.5, 200)

    if option_type == "call":
        intrinsic = np.maximum(S - K, 0)
    elif option_type == "put":
        intrinsic = np.maximum(K - S, 0)
    else:
        raise ValueError("Invalid option type")

    prices = black_scholes(S, K, T, r, sigma, option_type)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=S,
        y=prices,
        mode="lines",
        name="Option theoretical price"
    ))

    fig.add_trace(go.Scatter(
        x=S,
        y=intrinsic,
        mode="lines",
        name="Intrinsic value at maturity",
        line=dict(dash="dash")
    ))

    fig.update_layout(
        title=f"{option_type.capitalize()} option",
        xaxis_title="Underlying price",
        yaxis_title="Option value",
        template="plotly_white",
        hovermode="x unified"
    )

    return fig



# --------------------------------------------------------------------------- #
# User interface  
# --------------------------------------------------------------------------- # 

st.set_page_config(
    page_title="Options Pricing",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title('European Option')

col1, col2 = st.columns([2, 6])

with col1:
    
    spot_price = st.number_input(
        label='Spot price',
        value=100.0,
        min_value=0.0,
        step=0.01
        )
    
    strike_price = st.number_input(
        label='Strike price',
        value=100.0,
        min_value=0.0,
        step=0.01
        )
    
    pricing_date = st.date_input(
        label='Pricing date',
        value=datetime.today()
        )
    
    maturity_date = st.date_input(
        label='Maturity',
        value=datetime.today() + timedelta(days=365)
        )
    
    risk_free_rate = st.number_input(
        label='Risk-free rate (%)',
        value=5.0,
        min_value=0.0,
        step=0.1
        )
    
    sigma = st.number_input(
        label='Volatility (%)',
        value=20.0,
        min_value=0.0,
        step=0.1
        )
    

with col2:
    
    T = (maturity_date - pricing_date).days / 365.0
    risk_free_rate = risk_free_rate / 100.0
    sigma = sigma / 100.0 
    
    call = black_scholes(
        spot_price,
        strike_price, 
        T, 
        risk_free_rate, 
        sigma, 
        "call")
    
    put = black_scholes(spot_price,
    strike_price, 
    T, 
    risk_free_rate, 
    sigma, "put")

    col21, col22 = st.columns([1,1])
    
    with col21:
        
        st.text(f'Call price: {call:.2f}')
        fig = payoff(strike_price, T, risk_free_rate, sigma, option_type="call")
        st.plotly_chart(fig, width='content')
        
    with col22:
        
        st.text(f'Put price: {put:.2f}')
        fig = payoff(strike_price, T, risk_free_rate, sigma, option_type="put")
        st.plotly_chart(fig, width='content')
        
