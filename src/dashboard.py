import streamlit as st
import plotly.express as px


def show_dashboard(lane_weights, waiting_times, signal_cycle):

    st.title("🚦 Smart Traffic Management Dashboard")

    st.subheader("Lane Traffic Weights")
    st.write(lane_weights)

    st.subheader("Lane Waiting Times")
    st.write(waiting_times)

    # Traffic weight chart
    lanes = list(lane_weights.keys())
    weights = list(lane_weights.values())

    fig1 = px.bar(
        x=lanes,
        y=weights,
        labels={"x": "Lane", "y": "Traffic Weight"},
        title="Traffic Density per Lane"
    )
    st.plotly_chart(fig1)

    # Waiting time chart
    waits = list(waiting_times.values())

    fig2 = px.bar(
        x=lanes,
        y=waits,
        labels={"x": "Lane", "y": "Waiting Time"},
        title="Lane Waiting Time"
    )
    st.plotly_chart(fig2)

    st.subheader("🚦 Signal Cycle")
    for lane, time in signal_cycle:
        st.success(f"{lane} → GREEN for {time} seconds")


# 🔥 THIS PART MAKES IT RUN (VERY IMPORTANT)

if __name__ == "__main__":

    # Sample test data (so dashboard is not empty)
    lane_weights = {
        "Lane A": 8.7,
        "Lane B": 5.2,
        "Lane C": 3.1,
        "Lane D": 6.4
    }

    waiting_times = {
        "Lane A": 40,
        "Lane B": 25,
        "Lane C": 15,
        "Lane D": 30
    }

    signal_cycle = [
        ("Lane A", 40),
        ("Lane D", 30)
    ]

    show_dashboard(lane_weights, waiting_times, signal_cycle)