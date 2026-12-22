"""Streamlit entry point. Run with streamlit run main.py."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from pgv.prediction import MODEL, compare, load_model

st.set_page_config(page_title="PGV Explorer", page_icon="📈", layout="wide")


@st.cache_resource
def get_model(modified_ns):
    return load_model()


def curve(data, distance, log_axis):
    fig = go.Figure()
    for name, color in (("Equation", "#D16B32"), ("XGBoost", "#00796E")):
        fig.add_scatter(
            x=data.Distance, y=data[name], name=name, mode="lines",
            line=dict(color=color, width=2.8),
            hovertemplate="%{y:.3f} cm/s<extra>" + name + "</extra>",
        )
        selected = data.loc[data.Distance == distance, name].iloc[0]
        fig.add_scatter(
            x=[distance], y=[selected], mode="markers", showlegend=False,
            marker=dict(size=11, color=color, line=dict(color="white", width=2)),
            hoverinfo="skip",
        )
    fig.add_vline(x=distance, line_dash="dot", line_color="#85949F", layer="below")
    fig.update_layout(
        height=370, margin=dict(t=20, l=86, r=22, b=68), hovermode="x unified",
        legend=dict(orientation="h", y=1.02, x=1, xanchor="right", yanchor="bottom"),
        plot_bgcolor="#F7F9FB", paper_bgcolor="white", font_color="#233C50",
    )
    fig.update_xaxes(title="Shortest fault distance (km)", type="log", tickvals=[1, 2, 5, 10, 20, 50, 100, 200, 500], gridcolor="#DFE6EC")
    fig.update_yaxes(title="Peak ground velocity (cm/s)", gridcolor="#DFE6EC",
                     type="log" if log_axis else "linear", dtick=1 if log_axis else None)
    return fig


with st.sidebar:
    st.caption("SEISMIC GROUND MOTION")
    st.header("Earthquake scenario")
    with st.form("scenario"):
        mw = st.slider("Moment magnitude · Mw", 4.0, 9.0, 6.0, 0.1)
        distance = st.number_input("Fault distance (km)", 1, 500, 50)
        depth = st.slider("Source depth (km)", 1, 150, 10)
        correction = st.number_input("Station correction · Ci", -1.0, 1.0, 0.0, 0.05)
        st.caption("Ci shifts the equation only. Leave it at zero for an uncorrected comparison.")
        st.form_submit_button("Update scenario", type="primary", width="stretch")
    st.caption("Research demonstration. Slider limits do not indicate the training range.")

model = get_model(MODEL.stat().st_mtime_ns)
data = compare(model, mw, np.unique(np.r_[np.geomspace(1, 500, 400), distance]), depth, correction)
point = data.loc[data.Distance == distance].iloc[0]
st.title("PGV Explorer")
st.write(f"Peak ground velocity at **{distance} km** from the fault · Mw **{mw:.1f}** · depth **{depth} km**")
a, b, c = st.columns(3)
a.metric("XGBoost · cm/s", f"{point.XGBoost:.3f}", border=True)
b.metric("Empirical equation · cm/s", f"{point.Equation:.3f}", border=True)
c.metric("XGBoost / equation", f"{point.XGBoost / point.Equation:.2f}×", border=True)

plot, table, methods = st.tabs(["Attenuation curve", "Data & export", "Methods"])
with plot:
    log_axis = st.toggle("Logarithmic velocity axis", value=True)
    st.plotly_chart(curve(data, distance, log_axis), theme=None, width="stretch")
    st.caption("Dots mark the selected distance. Tree predictions change in steps. Neither line represents observations.")
with table:
    st.download_button("Download curve as CSV", data.to_csv(index=False), "pgv-curve.csv", "text/csv")
    st.dataframe(data, hide_index=True, width="stretch")
with methods:
    st.subheader("Empirical equation")
    st.latex(r"\log_{10} PGV = -1.541+0.648 M_w -0.00153 r -\log_{10}(r+0.0033\cdot10^{0.5 M_w})+0.00299 H+C_i")
    st.write("r is shortest fault distance and H is source depth, both in km. Ci is an additive station term on the log scale.")
    st.subheader("XGBoost")
    st.write("The bundled regressor uses Mw, distance and depth. The app exponentiates the prediction with base 10.")
    st.write("Units follow the research notebooks. The original training CSV is unavailable for independent verification. The ratio measures disagreement, not accuracy.")
    st.markdown("[Research notebooks](https://github.com/chiba1sonny/Pgv-attenuation) · [Model source](https://github.com/chiba1sonny/PGV-Prediction-Streamlit-demo)")
