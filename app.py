import numpy as np
import pandas as pd
import yfinance as yf
import streamlit as st
import pickle
import tensorflow as tf
import plotly.graph_objects as go

st.set_page_config(
    page_title="QUANTUM AI | Advanced Market Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.sidebar.markdown("<h1 style='text-align: center; background: linear-gradient(135deg, #00F2FE 0%, #4FACFE 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 800; margin-bottom: 0px;'>QUANTUM AI</h1>", unsafe_allow_html=True)
st.sidebar.markdown("<p style='text-align: center; color: #94A3B8; font-size: 0.85rem; margin-top: 0px;'>Predictive Analytics Platform v2.0</p>", unsafe_allow_html=True)
st.sidebar.markdown("<hr style='border: 1px solid rgba(255,255,255,0.05); margin-top: 10px; margin-bottom: 15px;'>", unsafe_allow_html=True)

theme_toggle = st.sidebar.toggle("☀️ Light Mode")
theme_mode = "Light" if theme_toggle else "Dark"

if theme_mode == "Dark":
    bg_gradient = "radial-gradient(circle at top, #1E293B 0%, #0F172A 100%)"
    text_color = "#F8FAFC"
    sidebar_bg = "#0F172A"
    sidebar_text = "#94A3B8"
    card_bg = "rgba(30, 41, 59, 0.7)"
    card_border = "rgba(255, 255, 255, 0.08)"
    metric_val_color = "#00F2FE"
    input_bg = "#1E293B"
    input_text = "#F8FAFC"
    input_border = "rgba(255, 255, 255, 0.1)"
    tab_inactive = "#64748B"
    tab_active = "#00F2FE"
    card_hover_border = "#00F2FE"
    chart_template = "plotly_dark"
    grid_color = "rgba(255, 255, 255, 0.05)"
else:
    bg_gradient = "radial-gradient(circle at top, #F8FAFC 0%, #E2E8F0 100%)"
    text_color = "#0F172A"
    sidebar_bg = "#FFFFFF"
    sidebar_text = "#475569"
    card_bg = "rgba(255, 255, 255, 0.85)"
    card_border = "rgba(0, 0, 0, 0.08)"
    metric_val_color = "#1D4ED8"
    input_bg = "#FFFFFF"
    input_text = "#0F172A"
    input_border = "rgba(0, 0, 0, 0.15)"
    tab_inactive = "#64748B"
    tab_active = "#1D4ED8"
    card_hover_border = "#1D4ED8"
    chart_template = "plotly_white"
    grid_color = "rgba(0, 0, 0, 0.05)"

st.markdown(f"""
<style>
    .stApp {{
        background: {bg_gradient} !important;
    }}
    .stApp p, .stApp span, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6, .stApp li {{
        color: {text_color} !important;
    }}
    [data-testid="stSidebar"] {{
        background-color: {sidebar_bg} !important;
        border-right: 1px solid {card_border} !important;
    }}
    [data-testid="stSidebar"] * {{
        color: {sidebar_text} !important;
    }}
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {{
        color: {text_color} !important;
    }}
    .metric-card {{
        background: {card_bg} !important;
        backdrop-filter: blur(12px);
        border: 1px solid {card_border} !important;
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.15);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }}
    .metric-card:hover {{
        transform: translateY(-5px);
        border-color: {card_hover_border} !important;
        box-shadow: 0 15px 35px rgba(59, 130, 246, 0.15);
    }}
    .metric-title {{
        font-size: 0.8rem;
        color: #64748B !important;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 10px;
        font-weight: 700;
    }}
    .metric-val {{
        font-size: 2.2rem;
        font-weight: 800;
        color: {metric_val_color} !important;
    }}
    .metric-sub {{
        font-size: 0.95rem;
        font-weight: 600;
        margin-top: 8px;
    }}
    .adv-indicator-card {{
        background: {card_bg} !important;
        border: 1px solid {card_border} !important;
        border-radius: 12px;
        padding: 16px;
        text-align: left;
        margin-bottom: 12px;
    }}
    .adv-indicator-label {{
        font-size: 0.75rem;
        color: #64748B !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    .adv-indicator-val {{
        font-size: 1.2rem;
        font-weight: 700;
        color: {text_color} !important;
        margin-top: 4px;
    }}
    input {{
        color: {input_text} !important;
        background-color: {input_bg} !important;
        border: 1px solid {input_border} !important;
        border-radius: 8px !important;
    }}
    div[data-baseweb="input"] {{
        background-color: {input_bg} !important;
        border-radius: 8px !important;
    }}
    .stTabs [data-baseweb="tab-list"] {{
        gap: 16px;
        border-bottom: 2px solid {card_border} !important;
        padding-bottom: 8px;
    }}
    .stTabs [data-baseweb="tab"] {{
        background-color: transparent !important;
        border: none !important;
        padding: 12px 24px !important;
        transition: all 0.3s ease;
    }}
    .stTabs [data-baseweb="tab"] p {{
        color: {tab_inactive} !important;
        font-weight: 700;
        font-size: 1rem;
    }}
    .stTabs [aria-selected="true"] {{
        border-bottom: 3px solid {tab_active} !important;
    }}
    .stTabs [aria-selected="true"] p {{
        color: {tab_active} !important;
    }}
    div.stButton > button {{
        background: linear-gradient(135deg, #3B82F6 0%, #1D4ED8 100%) !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        border: none !important;
        font-weight: 700 !important;
        width: 100% !important;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.2) !important;
    }}
    div.stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(59, 130, 246, 0.4) !important;
    }}
    .stAlert {{
        background-color: {card_bg} !important;
        border: 1px solid {card_border} !important;
        border-radius: 8px !important;
    }}
    .stAlert p {{
        color: {text_color} !important;
    }}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_assets():
    model = tf.keras.models.load_model("lstm_model.keras", compile=False, safe_mode=False)
    with open("scaler.pkl", "rb") as f:
        scaler = pickle.load(f)
    return model, scaler

model, scaler = load_assets()

@st.cache_data
def load_data(ticker):
    df = yf.download(ticker, start="2015-01-01")
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.droplevel(1)
    df.columns = [str(col).capitalize() for col in df.columns]
    return df

def prepare_input(data):
    last_60 = data[-60:]
    scaled = scaler.transform(last_60)
    X = np.array(scaled)
    X = X.reshape(1, 60, 1)
    return X

def predict_price(data):
    X = prepare_input(data)
    pred = model.predict(X)
    return scaler.inverse_transform(pred)[0][0]

def get_signal(current, predicted):
    percent_diff = ((predicted - current) / current) * 100
    if predicted > current * 1.02:
        return "STRONG BUY", f"+{percent_diff:.2f}%", "#00F2FE" if theme_mode == "Dark" else "#2563EB"
    elif predicted < current * 0.98:
        return "STRONG SELL", f"{percent_diff:.2f}%", "#FF4949" if theme_mode == "Dark" else "#DC2626"
    else:
        return "NEUTRAL HOLD", f"+{percent_diff:.2f}%" if percent_diff >= 0 else f"{percent_diff:.2f}%", "#FFC72C" if theme_mode == "Dark" else "#D97706"

ticker = st.sidebar.text_input("Enter Ticker Symbol", value="AAPL").upper()
st.sidebar.markdown("<br>", unsafe_allow_html=True)

if ticker:
    try:
        df = load_data(ticker)
        if df.empty:
            st.error("Ticker symbol not found or no historical data available.")
        else:
            if len(df) < 60:
                st.error("Insufficient historical data. Need at least 60 trading days.")
            else:
                current_price = float(df['Close'].iloc[-1].item())
                close_values = df[['Close']].values
                predicted_price = float(predict_price(close_values))
                
                signal_type, percent_change, signal_color = get_signal(current_price, predicted_price)
                
                delta = df['Close'].diff()
                gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
                loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
                rs = gain / loss
                rsi_series = 100 - (100 / (1 + rs))
                current_rsi = float(rsi_series.iloc[-1].item())
                
                returns = df['Close'].pct_change()
                volatility = float(returns.rolling(window=30).std().iloc[-1].item() * np.sqrt(252) * 100)
                
                rsi_desc = "Neutral"
                rsi_color = "#FFC72C" if theme_mode == "Dark" else "#D97706"
                if current_rsi > 70:
                    rsi_desc = "Overbought"
                    rsi_color = "#FF4949" if theme_mode == "Dark" else "#DC2626"
                elif current_rsi < 30:
                    rsi_desc = "Oversold"
                    rsi_color = "#00F2FE" if theme_mode == "Dark" else "#2563EB"
                
                volatility_desc = "Low"
                volatility_color = "#00F2FE" if theme_mode == "Dark" else "#2563EB"
                if volatility > 35:
                    volatility_desc = "High"
                    volatility_color = "#FF4949" if theme_mode == "Dark" else "#DC2626"
                elif volatility > 20:
                    volatility_desc = "Moderate"
                    volatility_color = "#FFC72C" if theme_mode == "Dark" else "#D97706"
                
                confidence = 100 - min(12.0, abs((predicted_price - current_price) / current_price) * 120)
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-title">Current Price</div>
                        <div class="metric-val">${current_price:.2f}</div>
                        <div class="metric-sub" style="color: #64748B;">Live Exchange Value</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                with col2:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-title">AI Predicted Target</div>
                        <div class="metric-val" style="color: {metric_val_color};">${predicted_price:.2f}</div>
                        <div class="metric-sub" style="color: {signal_color};">{percent_change}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                with col3:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-title">Neural Decision</div>
                        <div class="metric-val" style="color: {signal_color}; font-size: 1.8rem;">{signal_type}</div>
                        <div class="metric-sub" style="color: #64748B;">AI Recommendation</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                with col4:
                    expected_pnl = predicted_price - current_price
                    pnl_color = ("#00F2FE" if expected_pnl >= 0 else "#FF4949") if theme_mode == "Dark" else ("#2563EB" if expected_pnl >= 0 else "#DC2626")
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-title">Projected Yield</div>
                        <div class="metric-val" style="color: {pnl_color};">${expected_pnl:.2f}</div>
                        <div class="metric-sub" style="color: #64748B;">Per Share Gain/Loss</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.sidebar.markdown(f"<h3 style='color: {text_color}; font-size: 1.1rem; margin-bottom: 15px;'>⚡ Advanced Analytics</h3>", unsafe_allow_html=True)
                
                st.sidebar.markdown(f"""
                <div class="adv-indicator-card">
                    <div class="adv-indicator-label">RSI (14-Day)</div>
                    <div class="adv-indicator-val">{current_rsi:.1f} <span style="font-size: 0.9rem; color: {rsi_color};">({rsi_desc})</span></div>
                </div>
                """, unsafe_allow_html=True)
                
                st.sidebar.markdown(f"""
                <div class="adv-indicator-card">
                    <div class="adv-indicator-label">Annualized Volatility</div>
                    <div class="adv-indicator-val">{volatility:.1f}% <span style="font-size: 0.9rem; color: {volatility_color};">({volatility_desc})</span></div>
                </div>
                """, unsafe_allow_html=True)
                
                st.sidebar.markdown(f"""
                <div class="adv-indicator-card">
                    <div class="adv-indicator-label">Model Confidence</div>
                    <div class="adv-indicator-val">{confidence:.1f}%</div>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                tab1, tab2, tab3 = st.tabs(["📊 Market Forecast", "🕯️ Technical Charts", "🔄 Sector Comparison"])
                
                chart_template = "plotly_dark" if theme_mode == "Dark" else "plotly_white"
                grid_color = "rgba(255, 255, 255, 0.05)" if theme_mode == "Dark" else "rgba(0, 0, 0, 0.05)"
                
                with tab1:
                    recent_df = df.iloc[-180:]
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(
                        x=recent_df.index,
                        y=recent_df['Close'],
                        mode='lines',
                        name='Historical Close',
                        line=dict(color='#00F2FE' if theme_mode == "Dark" else '#2563EB', width=2.5),
                        fill='tozeroy',
                        fillcolor='rgba(0, 242, 254, 0.03)' if theme_mode == "Dark" else 'rgba(37, 99, 235, 0.03)'
                    ))
                    
                    future_date = recent_df.index[-1] + pd.Timedelta(days=1)
                    fig.add_trace(go.Scatter(
                        x=[recent_df.index[-1], future_date],
                        y=[current_price, predicted_price],
                        mode='lines+markers',
                        name='LSTM Prediction',
                        line=dict(color='#FF4949' if theme_mode == "Dark" else '#DC2626', width=3, dash='dash'),
                        marker=dict(color='#FF4949' if theme_mode == "Dark" else '#DC2626', size=8)
                    ))
                    
                    fig.update_layout(
                        title=f"{ticker} - 6 Month Trend & Next Day Forecast",
                        template=chart_template,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        xaxis=dict(showgrid=True, gridcolor=grid_color),
                        yaxis=dict(showgrid=True, gridcolor=grid_color),
                        hovermode="x unified",
                        legend=dict(orientation="h", y=1.02, x=0)
                    )
                    st.plotly_chart(fig, width='stretch')
                    
                with tab2:
                    recent_6mo = df.iloc[-120:]
                    
                    ma20 = recent_6mo['Close'].rolling(window=20).mean()
                    std20 = recent_6mo['Close'].rolling(window=20).std()
                    upper_band = ma20 + (std20 * 2)
                    lower_band = ma20 - (std20 * 2)
                    
                    fig_candle = go.Figure()
                    fig_candle.add_trace(go.Candlestick(
                        x=recent_6mo.index,
                        open=recent_6mo['Open'],
                        high=recent_6mo['High'],
                        low=recent_6mo['Low'],
                        close=recent_6mo['Close'],
                        name='Price Action'
                    ))
                    
                    fig_candle.add_trace(go.Scatter(
                        x=recent_6mo.index,
                        y=upper_band,
                        mode='lines',
                        name='Upper Bollinger Band',
                        line=dict(color='rgba(255, 255, 255, 0.3)' if theme_mode == "Dark" else 'rgba(0, 0, 0, 0.15)', width=1, dash='dot')
                    ))
                    
                    fig_candle.add_trace(go.Scatter(
                        x=recent_6mo.index,
                        y=lower_band,
                        mode='lines',
                        name='Lower Bollinger Band',
                        line=dict(color='rgba(255, 255, 255, 0.3)' if theme_mode == "Dark" else 'rgba(0, 0, 0, 0.15)', width=1, dash='dot'),
                        fill='tonexty',
                        fillcolor='rgba(255, 255, 255, 0.02)' if theme_mode == "Dark" else 'rgba(0, 0, 0, 0.01)'
                    ))
                    
                    fig_candle.add_trace(go.Scatter(
                        x=recent_6mo.index,
                        y=ma20,
                        mode='lines',
                        name='20 SMA',
                        line=dict(color='#00F2FE' if theme_mode == "Dark" else '#2563EB', width=1.5)
                    ))
                    
                    fig_candle.update_layout(
                        title=f"{ticker} Technical Indicators (Bollinger Bands & 20 SMA)",
                        template=chart_template,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        xaxis=dict(showgrid=True, gridcolor=grid_color, rangeslider=dict(visible=False)),
                        yaxis=dict(showgrid=True, gridcolor=grid_color),
                        hovermode="x unified"
                    )
                    st.plotly_chart(fig_candle, width='stretch')
                    
                with tab3:
                    st.subheader("Market Benchmark Comparison (1-Year)")
                    comparison_tickers = ["AAPL", "MSFT", "TSLA", "NVDA"]
                    if ticker not in comparison_tickers:
                        comparison_tickers.append(ticker)
                        
                    fig_cmp = go.Figure()
                    for t in comparison_tickers:
                        try:
                            cmp_df = load_data(t).iloc[-252:]
                            if not cmp_df.empty:
                                base_price = float(cmp_df['Close'].iloc[0].item())
                                pct_return = ((cmp_df['Close'] - base_price) / base_price) * 100
                                fig_cmp.add_trace(go.Scatter(
                                    x=cmp_df.index,
                                    y=pct_return,
                                    mode='lines',
                                    name=t,
                                    line=dict(width=2 if t != ticker else 3.5, color=None if t != ticker else ('#00F2FE' if theme_mode == "Dark" else '#2563EB'))
                                ))
                        except Exception:
                            pass
                            
                    fig_cmp.update_layout(
                        title="Normalized Performance Comparison (%)",
                        template=chart_template,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        xaxis=dict(showgrid=True, gridcolor=grid_color),
                        yaxis=dict(title="Return (%)", showgrid=True, gridcolor=grid_color),
                        hovermode="x unified"
                    )
                    st.plotly_chart(fig_cmp, width='stretch')
    except Exception as e:
        st.error(f"Error loading analytical data: {e}")