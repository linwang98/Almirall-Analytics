import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Almirall Dermatology Business Analytics Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styles - Almirall brand colors
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(90deg, #00B4A6 0%, #1E3A8A 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .product-card {
        border-left: 4px solid #00B4A6;
        padding: 1rem;
        margin: 0.5rem 0;
        background-color: #f8f9fa;
    }
    .rd-insight-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .rd-metric-card {
        background: linear-gradient(45deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)


# Data loading function
@st.cache_data
def load_almirall_data():
    """Load Almirall financial and product data"""

    # Actual data based on documents
    financial_data = pd.DataFrame({
        'Period': ['H1 2023', 'H1 2024', 'H1 2025'],
        'Total_Revenue': [466.1, 497.2, 560.5],
        'Europe_Dermatology': [194.3, 233.0, 289.5],
        'EBITDA': [101.3, 104.5, 121.8],
        'RD_Investment': [52.5, 56.8, 71.8]
    })

    # Product portfolio data
    products_data = pd.DataFrame({
        'Product': ['Ebglyss', 'Ilumetri', 'Wynzora', 'Klisyri', 'Seysara'],
        'H1_2023': [0, 80.4, 7.7, 9.4, 9.3],
        'H1_2024': [11.0, 100.5, 12.9, 8.2, 9.8],
        'H1_2025': [44.9, 113.3, 17.1, 13.7, 10.2],
        'Indication': ['Atopic Dermatitis', 'Psoriasis', 'Psoriasis', 'Actinic Keratosis', 'Acne'],
        'Type': ['Biologic', 'Biologic', 'Topical', 'Topical', 'Oral']
    })

    # Geographic data
    geographic_data = pd.DataFrame({
        'Region': ['Europe', 'USA', 'Rest of World'],
        'H1_2025_Revenue': [407.9, 30.0, 28.2],
        'H1_2024_Revenue': [374.0, 34.3, 28.3],
        'Growth_Rate': [9.1, -12.5, -0.4]
    })

    return financial_data, products_data, geographic_data


# Data loading
financial_df, products_df, geographic_df = load_almirall_data()

# Sidebar control panel
st.sidebar.header("Dashboard Controls")
st.sidebar.markdown("---")

# Analysis type selection
analysis_type = st.sidebar.selectbox(
    "Analysis Type",
    ["Financial Overview", "Product Portfolio", "Geographic Analysis", "R&D Investment Analysis", "Forecast Analysis"]
)

# Period selection
selected_period = st.sidebar.selectbox(
    "Select Analysis Period",
    ["H1 2025", "H1 2024", "H1 2023"],
    index=0
)

# Product filter
product_filter = st.sidebar.multiselect(
    "Product Selection",
    products_df['Product'].tolist(),
    default=products_df['Product'].tolist()
)

# Business unit filter
business_unit = st.sidebar.selectbox(
    "Business Unit",
    ["All", "Dermatology", "General Medicine", "Biologics"]
)

# Geographic filter
region_filter = st.sidebar.selectbox(
    "🌍 Geographic Selection",
    ["Global", "Europe", "USA", "Other Regions"]
)

# Main title
st.title("🏥 Almirall Dermatology Business Analytics Dashboard")
st.markdown("### Commercial Data Science - Performance & Insights Analysis")
st.markdown("---")


# Get data for selected period and calculate deltas
def get_kpi_data(period):
    current_data = financial_df[financial_df['Period'] == period].iloc[0]

    # Get previous period for comparison
    period_index = financial_df[financial_df['Period'] == period].index[0]
    if period_index > 0:
        previous_data = financial_df.iloc[period_index - 1]

        # Calculate deltas
        revenue_delta = ((current_data['Total_Revenue'] - previous_data['Total_Revenue']) / previous_data[
            'Total_Revenue']) * 100
        derma_delta = ((current_data['Europe_Dermatology'] - previous_data['Europe_Dermatology']) / previous_data[
            'Europe_Dermatology']) * 100
        ebitda_delta = ((current_data['EBITDA'] - previous_data['EBITDA']) / previous_data['EBITDA']) * 100
        rd_current = (current_data['RD_Investment'] / current_data['Total_Revenue']) * 100
        rd_previous = (previous_data['RD_Investment'] / previous_data['Total_Revenue']) * 100
        rd_delta = rd_current - rd_previous

        return {
            'revenue': current_data['Total_Revenue'],
            'revenue_delta': f"{revenue_delta:+.1f}% YoY",
            'derma': current_data['Europe_Dermatology'],
            'derma_delta': f"{derma_delta:+.1f}% YoY",
            'ebitda': current_data['EBITDA'],
            'ebitda_delta': f"{ebitda_delta:+.1f}% YoY",
            'rd_ratio': rd_current,
            'rd_delta': f"{rd_delta:+.1f}pp",
            'rd_investment': current_data['RD_Investment']
        }
    else:
        # For earliest period, no comparison available
        rd_ratio = (current_data['RD_Investment'] / current_data['Total_Revenue']) * 100
        return {
            'revenue': current_data['Total_Revenue'],
            'revenue_delta': "N/A",
            'derma': current_data['Europe_Dermatology'],
            'derma_delta': "N/A",
            'ebitda': current_data['EBITDA'],
            'ebitda_delta': "N/A",
            'rd_ratio': rd_ratio,
            'rd_delta': "N/A",
            'rd_investment': current_data['RD_Investment']
        }


# KPI metrics cards area - Dynamic based on selected period
st.subheader("📊 Key Performance Indicators (KPIs)")

kpi_data = get_kpi_data(selected_period)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Net Sales",
        value=f"€{kpi_data['revenue']:.1f}MM",
        delta=kpi_data['revenue_delta'],
        help=f"{selected_period} vs previous period comparison"
    )

with col2:
    st.metric(
        label="Europe Dermatology",
        value=f"€{kpi_data['derma']:.1f}MM",
        delta=kpi_data['derma_delta'],
        help="European dermatology product sales"
    )

with col3:
    st.metric(
        label="EBITDA Profit",
        value=f"€{kpi_data['ebitda']:.1f}MM",
        delta=kpi_data['ebitda_delta'],
        help="Earnings Before Interest, Taxes, Depreciation and Amortization"
    )

with col4:
    st.metric(
        label="R&D Investment Ratio",
        value=f"{kpi_data['rd_ratio']:.1f}%",
        delta=kpi_data['rd_delta'],
        help="R&D expenditure as percentage of net sales"
    )

st.markdown("---")

# Content based on analysis type
if analysis_type == "R&D Investment Analysis":
    st.subheader("🔬 Research & Development Investment Analysis")

    # R&D KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        period_idx = financial_df[financial_df['Period'] == selected_period].index[0]
        current_rd = financial_df.iloc[period_idx]['RD_Investment']

        # Calculate R&D growth if not first period
        if period_idx > 0:
            prev_rd = financial_df.iloc[period_idx - 1]['RD_Investment']
            rd_growth = ((current_rd - prev_rd) / prev_rd) * 100
            rd_delta_text = f"{rd_growth:+.1f}% YoY"
        else:
            rd_delta_text = "N/A"

        st.metric(
            label="💰 R&D Investment",
            value=f"€{current_rd:.1f}MM",
            delta=rd_delta_text,
            help=f"Total R&D spending in {selected_period}"
        )

    with col2:
        rd_intensity = (current_rd / kpi_data['revenue']) * 100
        st.metric(
            label="📊 R&D Intensity",
            value=f"{rd_intensity:.1f}%",
            delta=kpi_data['rd_delta'],
            help="R&D as percentage of revenue"
        )

    with col3:
        # R&D per product calculation
        total_products = len(products_df)
        rd_per_product = current_rd / total_products
        st.metric(
            label="🧪 R&D per Product",
            value=f"€{rd_per_product:.1f}MM",
            help="Average R&D investment per product in portfolio"
        )

    with col4:
        # R&D efficiency (Revenue per R&D Euro)
        rd_efficiency = kpi_data['revenue'] / current_rd
        st.metric(
            label="⚡ R&D Efficiency",
            value=f"{rd_efficiency:.1f}x",
            help="Revenue generated per Euro of R&D investment"
        )

    # R&D Investment Trend Analysis
    st.subheader("📈 R&D Investment Trends & Analysis")

    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        # R&D Investment Evolution
        fig_rd_trend = go.Figure()

        fig_rd_trend.add_trace(go.Scatter(
            x=financial_df['Period'],
            y=financial_df['RD_Investment'],
            mode='lines+markers',
            name='R&D Investment',
            line=dict(color='#00B4A6', width=4),
            marker=dict(size=12, color='#00B4A6',
                        line=dict(width=2, color='white')),
            text=[f'€{x:.1f}MM' for x in financial_df['RD_Investment']],
            textposition='top center',
            hovertemplate='<b>Period:</b> %{x}<br><b>R&D Investment:</b> €%{y:.1f}MM<extra></extra>'
        ))

        # Highlight selected period
        selected_idx = financial_df[financial_df['Period'] == selected_period].index[0]
        fig_rd_trend.add_trace(go.Scatter(
            x=[selected_period],
            y=[financial_df.iloc[selected_idx]['RD_Investment']],
            mode='markers',
            name='Selected Period',
            marker=dict(size=20, color='#F59E0B',
                        line=dict(width=3, color='white')),
            showlegend=False
        ))

        fig_rd_trend.update_layout(
            title="💰 R&D Investment Evolution",
            xaxis_title="Period",
            yaxis_title="R&D Investment (EUR MM)",
            height=400,
            showlegend=False
        )

        st.plotly_chart(fig_rd_trend, use_container_width=True)

    with col_chart2:
        # R&D Intensity Trend
        rd_intensity_data = []
        for _, row in financial_df.iterrows():
            intensity = (row['RD_Investment'] / row['Total_Revenue']) * 100
            rd_intensity_data.append(intensity)

        fig_intensity = go.Figure()

        fig_intensity.add_trace(go.Scatter(
            x=financial_df['Period'],
            y=rd_intensity_data,
            mode='lines+markers',
            name='R&D Intensity',
            line=dict(color='#1E3A8A', width=4),
            marker=dict(size=12, color='#1E3A8A',
                        line=dict(width=2, color='white')),
            text=[f'{x:.1f}%' for x in rd_intensity_data],
            textposition='top center',
            hovertemplate='<b>Period:</b> %{x}<br><b>R&D Intensity:</b> %{y:.1f}%<extra></extra>'
        ))

        # Highlight selected period
        fig_intensity.add_trace(go.Scatter(
            x=[selected_period],
            y=[rd_intensity_data[selected_idx]],
            mode='markers',
            name='Selected Period',
            marker=dict(size=20, color='#F59E0B',
                        line=dict(width=3, color='white')),
            showlegend=False
        ))

        fig_intensity.update_layout(
            title="📊 R&D Intensity Trend (%)",
            xaxis_title="Period",
            yaxis_title="R&D Intensity (%)",
            height=400,
            showlegend=False
        )

        st.plotly_chart(fig_intensity, use_container_width=True)

    # R&D vs Revenue Correlation Analysis
    st.subheader("🎯 R&D Investment vs Revenue Performance")

    col_corr1, col_corr2 = st.columns([2, 1])

    with col_corr1:
        # Bubble chart showing R&D vs Revenue relationship
        fig_bubble = go.Figure()

        for i, row in financial_df.iterrows():
            period = row['Period']
            bubble_size = 30 + i * 15  # Increasing size over time

            # Different color for selected period
            if period == selected_period:
                color = '#F59E0B'
                opacity = 1.0
                border_width = 4
            else:
                color = '#00B4A6'
                opacity = 0.7
                border_width = 2

            fig_bubble.add_trace(go.Scatter(
                x=[row['Total_Revenue']],
                y=[row['RD_Investment']],
                mode='markers+text',
                name=period,
                marker=dict(
                    size=bubble_size,
                    color=color,
                    opacity=opacity,
                    line=dict(width=border_width, color='white')
                ),
                text=[period],
                textposition='middle center',
                textfont=dict(color='white', size=10, family='Arial Black'),
                hovertemplate=f'<b>{period}</b><br>Revenue: €%{{x:.1f}}MM<br>R&D: €%{{y:.1f}}MM<br>R&D Intensity: {(row["RD_Investment"] / row["Total_Revenue"] * 100):.1f}%<extra></extra>',
                showlegend=False
            ))

        # Add trend line
        fig_bubble.add_trace(go.Scatter(
            x=financial_df['Total_Revenue'],
            y=financial_df['RD_Investment'],
            mode='lines',
            name='Trend',
            line=dict(color='rgba(0, 180, 166, 0.5)', width=3, dash='dash'),
            showlegend=False,
            hoverinfo='skip'
        ))

        fig_bubble.update_layout(
            title="🎯 R&D Investment vs Total Revenue Evolution",
            xaxis_title="Total Revenue (EUR MM)",
            yaxis_title="R&D Investment (EUR MM)",
            height=450,
            showlegend=False
        )

        st.plotly_chart(fig_bubble, use_container_width=True)

    with col_corr2:
        # R&D Performance Metrics
        st.markdown("#### 📈 R&D Performance Insights")

        # Calculate correlation
        correlation = np.corrcoef(financial_df['Total_Revenue'], financial_df['RD_Investment'])[0, 1]

        st.markdown(f"""
        <div class="rd-insight-card">
            <h4>🔍 Key R&D Metrics</h4>
            <p><strong>Revenue-R&D Correlation:</strong> {correlation:.3f}</p>
            <p><strong>Selected Period:</strong> {selected_period}</p>
            <p><strong>Current R&D Intensity:</strong> {(current_rd / kpi_data['revenue'] * 100):.1f}%</p>
            <p><strong>3-Year R&D Growth:</strong> {((financial_df['RD_Investment'].iloc[-1] - financial_df['RD_Investment'].iloc[0]) / financial_df['RD_Investment'].iloc[0] * 100):+.1f}%</p>
        </div>
        """, unsafe_allow_html=True)

        # R&D Strategy Recommendations
        st.markdown("#### 🎯 Strategic Insights")

        if correlation > 0.8:
            st.success(
                "✅ **Strong R&D-Revenue Alignment**\nR&D investments are strongly correlated with revenue growth")
        elif correlation > 0.5:
            st.info("📊 **Moderate R&D Efficiency**\nR&D shows positive impact on revenue")
        else:
            st.warning("⚠️ **R&D Optimization Needed**\nConsider reviewing R&D allocation strategy")

    # R&D Investment Breakdown Analysis
    st.subheader("🧬 R&D Investment Focus Areas")

    col_focus1, col_focus2 = st.columns(2)

    with col_focus1:
        # R&D allocation by product type (estimated)
        biologics_products = products_df[products_df['Type'] == 'Biologic']['Product'].count()
        total_products = len(products_df)

        # Estimated R&D allocation
        biologics_rd_share = 0.6  # Assume 60% goes to biologics
        traditional_rd_share = 0.4  # 40% to traditional drugs

        current_rd_value = kpi_data['rd_investment']
        biologics_rd = current_rd_value * biologics_rd_share
        traditional_rd = current_rd_value * traditional_rd_share

        fig_rd_allocation = px.pie(
            values=[biologics_rd, traditional_rd],
            names=['Biologics R&D', 'Traditional R&D'],
            title=f"{selected_period} R&D Allocation (Estimated)",
            color_discrete_sequence=['#00B4A6', '#1E3A8A']
        )

        fig_rd_allocation.update_traces(
            textposition='inside',
            textinfo='percent+label',
            textfont_size=12
        )

        st.plotly_chart(fig_rd_allocation, use_container_width=True)

    with col_focus2:
        # R&D efficiency by product category
        st.markdown("#### 💡 R&D Efficiency Analysis")

        # Calculate revenue per R&D euro for biologics vs traditional
        biologics_revenue = products_df[products_df['Type'] == 'Biologic'][selected_period.replace(' ', '_')].sum()
        traditional_revenue = products_df[products_df['Type'].isin(['Topical', 'Oral'])][
            selected_period.replace(' ', '_')].sum()

        if biologics_rd > 0:
            biologics_efficiency = biologics_revenue / biologics_rd
        else:
            biologics_efficiency = 0

        if traditional_rd > 0:
            traditional_efficiency = traditional_revenue / traditional_rd
        else:
            traditional_efficiency = 0

        st.markdown(f"""
        <div class="rd-metric-card">
            <h4>🧬 Biologics R&D ROI</h4>
            <p><strong>Investment:</strong> €{biologics_rd:.1f}MM</p>
            <p><strong>Revenue:</strong> €{biologics_revenue:.1f}MM</p>
            <p><strong>Efficiency:</strong> {biologics_efficiency:.1f}x</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="rd-metric-card">
            <h4>💊 Traditional R&D ROI</h4>
            <p><strong>Investment:</strong> €{traditional_rd:.1f}MM</p>
            <p><strong>Revenue:</strong> €{traditional_revenue:.1f}MM</p>
            <p><strong>Efficiency:</strong> {traditional_efficiency:.1f}x</p>
        </div>
        """, unsafe_allow_html=True)

    # R&D Growth Rate Analysis
    st.subheader("🚀 R&D Investment Growth Analysis")

    # Calculate period-over-period growth rates
    rd_growth_rates = []
    growth_periods = []

    for i in range(1, len(financial_df)):
        current = financial_df.iloc[i]['RD_Investment']
        previous = financial_df.iloc[i - 1]['RD_Investment']

        if previous > 0:
            growth_rate = ((current - previous) / previous) * 100
            rd_growth_rates.append(growth_rate)
            growth_periods.append(f"{financial_df.iloc[i]['Period']} vs {financial_df.iloc[i - 1]['Period']}")

    if rd_growth_rates:
        fig_growth = go.Figure()

        colors = ['#00B4A6' if rate >= 0 else '#EF4444' for rate in rd_growth_rates]

        fig_growth.add_trace(go.Bar(
            x=growth_periods,
            y=rd_growth_rates,
            marker_color=colors,
            text=[f'{rate:+.1f}%' for rate in rd_growth_rates],
            textposition='auto',
            hovertemplate='<b>%{x}</b><br>R&D Growth: %{y:+.1f}%<extra></extra>'
        ))

        fig_growth.update_layout(
            title="📊 R&D Investment Growth Rate by Period",
            xaxis_title="Period Comparison",
            yaxis_title="Growth Rate (%)",
            height=400,
            showlegend=False
        )

        # Add zero line
        fig_growth.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)

        st.plotly_chart(fig_growth, use_container_width=True)

    # R&D Strategic Recommendations
    st.markdown("#### 🎯 R&D Strategic Recommendations")

    col_rec1, col_rec2 = st.columns(2)

    with col_rec1:
        st.markdown("""
        **🔬 Innovation Focus Areas:**
        - **Biologics Expansion**: Continue heavy investment in biologic therapies
        - **Atopic Dermatitis**: Accelerate Ebglyss development and market expansion
        - **Digital Health**: Integrate digital solutions with therapeutic offerings
        - **Precision Medicine**: Develop personalized treatment approaches
        """)

    with col_rec2:
        st.markdown("""
        **📊 Investment Optimization:**
        - **Portfolio Balance**: Maintain 60-40 split between biologics and traditional
        - **ROI Monitoring**: Track revenue per R&D euro quarterly
        - **Partnership Strategy**: Consider co-development opportunities
        - **Regulatory Excellence**: Invest in fast-track approval capabilities
        """)

elif analysis_type == "Financial Overview":
    # Main analysis area
    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.subheader(f"⭐ Star Product Growth Trajectory - Focus on {selected_period}")

        # Product growth trend chart with period highlighting
        fig_products = go.Figure()

        periods = ['H1 2023', 'H1 2024', 'H1 2025']
        colors = ['#00B4A6', '#1E3A8A', '#10B981', '#F59E0B', '#EF4444']

        for idx, product in enumerate(['Ebglyss', 'Ilumetri', 'Wynzora', 'Klisyri']):
            values = [
                products_df[products_df['Product'] == product]['H1_2023'].values[0],
                products_df[products_df['Product'] == product]['H1_2024'].values[0],
                products_df[products_df['Product'] == product]['H1_2025'].values[0]
            ]

            # Highlight selected period
            marker_sizes = [6, 6, 6]  # Default sizes
            marker_colors = [colors[idx]] * 3  # Default colors

            period_idx = periods.index(selected_period)
            marker_sizes[period_idx] = 12  # Larger marker for selected period

            fig_products.add_trace(go.Scatter(
                x=periods,
                y=values,
                mode='lines+markers',
                name=product,
                line=dict(width=3, color=colors[idx]),
                marker=dict(size=marker_sizes, color=marker_colors, line=dict(width=2, color='white'))
            ))

        # Highlight selected period with background color instead of vline
        period_idx = periods.index(selected_period)

        # Add a subtle background highlight for the selected period
        fig_products.add_vrect(
            x0=period_idx - 0.4, x1=period_idx + 0.4,
            fillcolor="lightblue", opacity=0.2,
            layer="below", line_width=0,
            annotation_text=f"📍 {selected_period}",
            annotation_position="top"
        )

        fig_products.update_layout(
            title=f"Product Sales Trends (€ Million) - Highlighting {selected_period}",
            xaxis_title="Time Period",
            yaxis_title="Sales (€MM)",
            height=400,
            hovermode='x unified'
        )

        st.plotly_chart(fig_products, use_container_width=True)

        # Show period-specific insights
        period_column = selected_period.replace(' ', '_')
        if hasattr(products_df, period_column) or period_column in ['H1_2023', 'H1_2024', 'H1_2025']:
            period_data = products_df[['Product', period_column]].sort_values(period_column, ascending=False)

            st.markdown(f"#### 🏆 {selected_period} Product Performance Ranking")
            for i, (_, row) in enumerate(period_data.head(3).iterrows()):
                medal = ["🥇", "🥈", "🥉"][i]
                st.write(f"{medal} **{row['Product']}**: €{row[period_column]:.1f}MM")

    with col_right:
        st.subheader(f"📊 Product Type Distribution - {selected_period}")

        # Get data for selected period
        period_column = selected_period.replace(' ', '_')

        # Biologics vs Traditional drugs for selected period
        biologic_revenue = products_df[products_df['Type'] == 'Biologic'][period_column].sum()
        traditional_revenue = products_df[products_df['Type'].isin(['Topical', 'Oral'])][period_column].sum()

        fig_pie = px.pie(
            values=[biologic_revenue, traditional_revenue],
            names=['Biologics', 'Traditional Drugs'],
            color_discrete_sequence=['#00B4A6', '#1E3A8A'],
            title=f"{selected_period} Product Portfolio Structure"
        )

        # Add total revenue annotation
        total_portfolio = biologic_revenue + traditional_revenue
        fig_pie.add_annotation(
            text=f"Total: €{total_portfolio:.1f}MM",
            x=0.5, y=0.5,
            font_size=12,
            showarrow=False
        )

        st.plotly_chart(fig_pie, use_container_width=True)

        # Dynamic product highlights based on selected period
        st.markdown(f"#### 🌟 {selected_period} Product Highlights")

        # Get top performer for the period
        period_data = products_df[['Product', 'Type', period_column]].sort_values(period_column, ascending=False)
        top_product = period_data.iloc[0]
        second_product = period_data.iloc[1]

        # Calculate growth if not the first period
        growth_text = ""
        if selected_period != 'H1 2023':
            prev_periods = {'H1 2024': 'H1_2023', 'H1 2025': 'H1_2024'}
            if selected_period in prev_periods:
                prev_col = prev_periods[selected_period]
                current_val = top_product[period_column]
                prev_val = products_df[products_df['Product'] == top_product['Product']][prev_col].values[0]
                if prev_val > 0:
                    growth_rate = ((current_val - prev_val) / prev_val) * 100
                    growth_text = f" (+{growth_rate:.0f}% YoY)" if growth_rate >= 0 else f" ({growth_rate:.0f}% YoY)"

        st.markdown(f"""
        <div class="product-card">
            <strong>{top_product['Product']}® - Top Performer</strong><br>
            💰 {selected_period}: €{top_product[period_column]:.1f}MM{growth_text}<br>
            🧬 {top_product['Type']} - Leading product
        </div>
        """, unsafe_allow_html=True)

        # Second product highlights
        growth_text2 = ""
        if selected_period != 'H1 2023':
            if selected_period in prev_periods:
                prev_col = prev_periods[selected_period]
                current_val2 = second_product[period_column]
                prev_val2 = products_df[products_df['Product'] == second_product['Product']][prev_col].values[0]
                if prev_val2 > 0:
                    growth_rate2 = ((current_val2 - prev_val2) / prev_val2) * 100
                    growth_text2 = f" (+{growth_rate2:.0f}% YoY)" if growth_rate2 >= 0 else f" ({growth_rate2:.0f}% YoY)"

        st.markdown(f"""
        <div class="product-card">
            <strong>{second_product['Product']}® - Strong Performance</strong><br>
            💰 {selected_period}: €{second_product[period_column]:.1f}MM{growth_text2}<br>
            🧬 {second_product['Type']} - Consistent growth
        </div>
        """, unsafe_allow_html=True)

elif analysis_type == "Product Portfolio":
    st.subheader("💊 Product Portfolio Deep Dive")

    # Product performance matrix
    col1, col2 = st.columns(2)

    with col1:
        # Product performance by type
        period_column = selected_period.replace(' ', '_')

        fig_product_bar = px.bar(
            products_df,
            x='Product',
            y=period_column,
            color='Type',
            title=f"Product Sales by Type - {selected_period}",
            color_discrete_map={'Biologic': '#00B4A6', 'Topical': '#1E3A8A', 'Oral': '#10B981'}
        )

        fig_product_bar.update_layout(height=400)
        st.plotly_chart(fig_product_bar, use_container_width=True)

    with col2:
        # Product growth analysis
        if selected_period != 'H1 2023':
            prev_periods = {'H1 2024': 'H1_2023', 'H1 2025': 'H1_2024'}
            if selected_period in prev_periods:
                prev_col = prev_periods[selected_period]

                growth_data = []
                for _, product in products_df.iterrows():
                    current_val = product[period_column]
                    prev_val = product[prev_col]
                    if prev_val > 0:
                        growth_rate = ((current_val - prev_val) / prev_val) * 100
                    else:
                        growth_rate = 0 if current_val == 0 else 100

                    growth_data.append({
                        'Product': product['Product'],
                        'Growth_Rate': growth_rate,
                        'Type': product['Type']
                    })

                growth_df = pd.DataFrame(growth_data)

                fig_growth = px.bar(
                    growth_df,
                    x='Product',
                    y='Growth_Rate',
                    color='Type',
                    title=f"Product Growth Rate - {selected_period}",
                    color_discrete_map={'Biologic': '#00B4A6', 'Topical': '#1E3A8A', 'Oral': '#10B981'}
                )

                fig_growth.update_layout(height=400)
                st.plotly_chart(fig_growth, use_container_width=True)

elif analysis_type == "Geographic Analysis":
    st.subheader("🌍 Geographic Performance Analysis")


    # Enhanced geographic data with all periods
    @st.cache_data
    def load_enhanced_geographic_data():
        """Load enhanced geographic data for all periods"""
        enhanced_geographic_data = pd.DataFrame({
            'Region': ['Europe', 'USA', 'Rest of World'],
            'H1_2023': [340.2, 45.6, 35.8],
            'H1_2024': [374.0, 34.3, 28.3],
            'H1_2025': [407.9, 30.0, 28.2]
        })
        return enhanced_geographic_data


    enhanced_geo_df = load_enhanced_geographic_data()


    # Calculate dynamic data based on selected period
    def get_geographic_performance(period, geo_df):
        period_col = period.replace(' ', '_')

        if period_col not in geo_df.columns:
            st.error(f"Period {period} not found in geographic data")
            return pd.DataFrame()

        current_data = geo_df[['Region', period_col]].copy()
        current_data.columns = ['Region', 'Current_Revenue']

        # Calculate growth rates if not the first period
        if period != 'H1 2023':
            period_mapping = {'H1_2024': 'H1_2023', 'H1_2025': 'H1_2024'}
            prev_period = period_mapping.get(period)

            if prev_period:
                prev_col = prev_period.replace(' ', '_')

                if prev_col in geo_df.columns:
                    prev_data = geo_df[['Region', prev_col]].copy()
                    prev_data.columns = ['Region', 'Previous_Revenue']

                    merged_data = current_data.merge(prev_data, on='Region')

                    merged_data['Growth_Rate'] = merged_data.apply(
                        lambda row: ((row['Current_Revenue'] - row['Previous_Revenue']) / row['Previous_Revenue'] * 100)
                        if row['Previous_Revenue'] != 0 else 0, axis=1
                    )

                    return merged_data[['Region', 'Current_Revenue', 'Growth_Rate']]

        current_data['Growth_Rate'] = 0
        return current_data


    dynamic_geo_data = get_geographic_performance(selected_period, enhanced_geo_df)

    col_geo1, col_geo2 = st.columns([1, 1])

    with col_geo1:
        fig_geo = px.bar(
            dynamic_geo_data,
            x='Region',
            y='Current_Revenue',
            color='Growth_Rate' if selected_period != 'H1 2023' else 'Current_Revenue',
            color_continuous_scale='RdYlGn' if selected_period != 'H1 2023' else 'Blues',
            title=f"{selected_period} Geographic Revenue Distribution",
            labels={'Current_Revenue': 'Revenue (€MM)', 'Growth_Rate': 'Growth Rate (%)'}
        )

        for i, row in dynamic_geo_data.iterrows():
            fig_geo.add_annotation(
                x=row['Region'],
                y=row['Current_Revenue'],
                text=f"€{row['Current_Revenue']:.1f}MM",
                showarrow=False,
                yshift=10,
                font=dict(size=12, color="black")
            )

        fig_geo.update_layout(height=400)
        st.plotly_chart(fig_geo, use_container_width=True)

    with col_geo2:
        fig_share = px.pie(
            dynamic_geo_data,
            values='Current_Revenue',
            names='Region',
            title=f"{selected_period} Market Share Distribution",
            color_discrete_sequence=['#00B4A6', '#1E3A8A', '#10B981']
        )

        fig_share.update_traces(
            textposition='inside',
            textinfo='percent+label',
            textfont_size=12
        )

        fig_share.update_layout(height=400)
        st.plotly_chart(fig_share, use_container_width=True)

    # Strategic Focus Module for H1 2025
    if selected_period == 'H1 2025':
        st.subheader("🎯 H1 2025 Strategic Focus")

        col_strategy1, col_strategy2, col_strategy3 = st.columns(3)

        with col_strategy1:
            europe_growth = dynamic_geo_data[dynamic_geo_data['Region'] == 'Europe']['Growth_Rate'].iloc[0] if len(
                dynamic_geo_data) > 0 else 0

            st.markdown(f"""
            <div class="product-card" style="border-left-color: #10B981;">
                <h4>🇪🇺 Europe - Momentum Leader</h4>
                <p><strong>Revenue:</strong> €407.9MM</p>
                <p><strong>Growth:</strong> +{europe_growth:.1f}% YoY</p>
                <p>✅ <strong>Strategic Focus:</strong></p>
                <ul style="margin: 0.5rem 0;">
                    <li>Market leadership consolidation</li>
                    <li>Biologics expansion accelerating</li>
                    <li>Strong regulatory environment</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col_strategy2:
            usa_growth = dynamic_geo_data[dynamic_geo_data['Region'] == 'USA']['Growth_Rate'].iloc[0] if len(
                dynamic_geo_data) > 0 else 0

            st.markdown(f"""
            <div class="product-card" style="border-left-color: #F59E0B;">
                <h4>🇺🇸 USA - Strategic Review</h4>
                <p><strong>Revenue:</strong> €30.0MM</p>
                <p><strong>Growth:</strong> {usa_growth:+.1f}% YoY</p>
                <p>⚠️ <strong>Action Required:</strong></p>
                <ul style="margin: 0.5rem 0;">
                    <li>Market access strategy review</li>
                    <li>Partnership opportunities</li>
                    <li>Portfolio optimization needed</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col_strategy3:
            row_growth = dynamic_geo_data[dynamic_geo_data['Region'] == 'Rest of World']['Growth_Rate'].iloc[0] if len(
                dynamic_geo_data) > 0 else 0

            st.markdown(f"""
            <div class="product-card" style="border-left-color: #1E3A8A;">
                <h4>🌏 Rest of World - Optimization</h4>
                <p><strong>Revenue:</strong> €28.2MM</p>
                <p><strong>Growth:</strong> {row_growth:+.1f}% YoY</p>
                <p>📊 <strong>Portfolio Results:</strong></p>
                <ul style="margin: 0.5rem 0;">
                    <li>Selective market focus</li>
                    <li>Resource reallocation</li>
                    <li>Efficiency improvements</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        # Strategic Priorities Summary
        st.markdown("#### 📋 Strategic Priorities Summary")

        col_priorities1, col_priorities2 = st.columns(2)

        with col_priorities1:
            st.markdown("""
            **🎯 Key Strategic Initiatives:**
            - **Europe**: Accelerate biologics market penetration, strengthen Ebglyss launch
            - **USA**: Comprehensive market access review, explore strategic partnerships
            - **Global**: Focus on high-margin markets, optimize resource allocation
            - **Portfolio**: Continue dermatology specialization, divest non-core assets
            """)

        with col_priorities2:
            st.markdown("""
            **📈 Performance Indicators:**
            - **Market Share**: European leadership in dermatology biologics
            - **Growth Quality**: Revenue growth outpacing cost increases
            - **Efficiency**: Improved EBITDA margins across all regions
            - **Pipeline**: Strong R&D ROI delivering market-ready innovations
            """)

    # Additional insights for other periods
    elif selected_period in ['H1 2024', 'H1 2023']:
        st.subheader(f"🔍 {selected_period} Geographic Insights")

        if selected_period == 'H1 2024':
            st.info("""
            **H1 2024 Geographic Highlights:**
            - Europe showing strong growth trajectory with dermatology focus
            - USA market challenges emerging, requiring strategic attention
            - Rest of World maintaining stable performance
            """)
        else:  # H1 2023
            st.info("""
            **H1 2023 Geographic Baseline:**
            - Established European market leadership position
            - USA representing significant growth opportunity
            - Diversified global presence across key markets
            """)

elif analysis_type == "Forecast Analysis":
    st.subheader("🔮 Business Forecast Analysis")

    col_pred1, col_pred2 = st.columns([2, 1])

    with col_pred1:
        from sklearn.linear_model import LinearRegression
        import warnings

        warnings.filterwarnings('ignore')

        forecast_product = st.selectbox(
            "Select Product for Detailed Forecast",
            ['All Products Combined'] + products_df['Product'].tolist(),
            index=0
        )

        if forecast_product == 'All Products Combined':
            fig_forecast = go.Figure()

            X = np.array([1, 2, 3]).reshape(-1, 1)
            future_X = np.array([4, 5]).reshape(-1, 1)

            total_predictions = {}
            colors = ['#00B4A6', '#1E3A8A', '#10B981', '#F59E0B', '#EF4444']

            for idx, product in enumerate(products_df['Product']):
                y = np.array([
                    products_df[products_df['Product'] == product]['H1_2023'].values[0],
                    products_df[products_df['Product'] == product]['H1_2024'].values[0],
                    products_df[products_df['Product'] == product]['H1_2025'].values[0]
                ])

                model = LinearRegression()
                model.fit(X, y)

                future_pred = model.predict(future_X)

                total_predictions[product] = {
                    'H2_2025': max(0, future_pred[0]),
                    'H1_2026': max(0, future_pred[1])
                }

                fig_forecast.add_trace(go.Scatter(
                    x=['H1 2023', 'H1 2024', 'H1 2025'],
                    y=y,
                    mode='lines+markers',
                    name=f'{product} (Historical)',
                    line=dict(color=colors[idx % len(colors)], width=2),
                    marker=dict(size=6)
                ))

                fig_forecast.add_trace(go.Scatter(
                    x=['H1 2025', 'H2 2025', 'H1 2026'],
                    y=[y[2], future_pred[0], future_pred[1]],
                    mode='lines+markers',
                    name=f'{product} (Forecast)',
                    line=dict(color=colors[idx % len(colors)], width=2, dash='dash'),
                    marker=dict(size=6, symbol='diamond')
                ))

            total_h2_2025 = sum([pred['H2_2025'] for pred in total_predictions.values()])
            total_h1_2026 = sum([pred['H1_2026'] for pred in total_predictions.values()])
            current_total = products_df['H1_2025'].sum()

            fig_forecast.update_layout(
                title="All Products Sales Forecast (€ Million)",
                xaxis_title="Time Period",
                yaxis_title="Sales (€MM)",
                height=450,
                hovermode='x unified',
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )

        st.plotly_chart(fig_forecast, use_container_width=True)

    with col_pred2:
        st.markdown("#### 🔮 Forecast Insights")

        if forecast_product == 'All Products Combined':
            current_total = products_df['H1_2025'].sum()

            st.info(f"""
            **Portfolio Forecast:**
            - Current (H1 2025): €{current_total:.1f}MM
            - H2 2025 Prediction: €{total_h2_2025:.1f}MM
            - H1 2026 Prediction: €{total_h1_2026:.1f}MM

            **Growth Expectations:**
            - H2 2025: {((total_h2_2025 - current_total) / current_total * 100):+.1f}%
            - H1 2026: {((total_h1_2026 - current_total) / current_total * 100):+.1f}%
            """)

# Footer information
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #6B7280; padding: 1rem;'>
    📊 Almirall Dermatology Business Dashboard | Data Source: H1 2023-2025 Financial Reports | 
    🔧 Tech Stack: Python + Streamlit + Plotly | 
    👨‍💻 Commercial Data Scientist Project Showcase
</div>
""", unsafe_allow_html=True)