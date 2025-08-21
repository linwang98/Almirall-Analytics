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
st.sidebar.header("🎛️ Dashboard Controls")
st.sidebar.markdown("---")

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
    "Geographic Selection",
    ["Global", "Europe", "USA", "Other Regions"]
)

# Main title
st.title("Almirall Dermatology Business Analytics Dashboard")
st.markdown("### Commercial Data Science - Real-Time Performance Monitoring & Insights Analysis")
st.markdown("---")

# KPI metrics cards area - Dynamic based on selected period
st.subheader("Key Performance Indicators (KPIs)")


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
            'rd_delta': f"{rd_delta:+.1f}pp"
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
            'rd_delta': "N/A"
        }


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
        label=" Europe Dermatology",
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

# Main analysis area
col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader(f"Star Product Growth Trajectory - Focus on {selected_period}")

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
        annotation_text=f"{selected_period}",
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

        st.markdown(f"####  {selected_period} Product Performance Ranking")
        for i, (_, row) in enumerate(period_data.head(3).iterrows()):
            medal = ["", "", ""][i]
            st.write(f"{medal} **{row['Product']}**: €{row[period_column]:.1f}MM")

with col_right:
    st.subheader(f"Product Type Distribution - {selected_period}")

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
    st.markdown(f"#### {selected_period} Product Highlights")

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
        💡 {selected_period}: €{top_product[period_column]:.1f}MM{growth_text}<br>
        🎯 {top_product['Type']} - Leading product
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
        💡 {selected_period}: €{second_product[period_column]:.1f}MM{growth_text2}<br>
        🎯 {second_product['Type']} - Consistent growth
    </div>
    """, unsafe_allow_html=True)

# Geographic analysis - Dynamic based on selected period
st.markdown("---")
st.subheader(f"🌍 Geographic Performance Analysis - {selected_period}")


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
    current_data = geo_df[['Region', period_col]].copy()
    current_data.columns = ['Region', 'Current_Revenue']

    # Calculate growth rates if not the first period
    if period != 'H1 2023':
        # Get previous period
        period_mapping = {'H1_2024': 'H1_2023', 'H1_2025': 'H1_2024'}
        prev_period = period_mapping.get(period)

        if prev_period:
            prev_col = prev_period.replace(' ', '_')
            prev_data = geo_df[['Region', prev_col]].copy()
            prev_data.columns = ['Region', 'Previous_Revenue']

            # Merge and calculate growth
            merged_data = current_data.merge(prev_data, on='Region')
            merged_data['Growth_Rate'] = ((merged_data['Current_Revenue'] - merged_data['Previous_Revenue'])
                                          / merged_data['Previous_Revenue'] * 100)

            return merged_data[['Region', 'Current_Revenue', 'Growth_Rate']]

    # For H1 2023, no growth rate available
    current_data['Growth_Rate'] = 0
    return current_data


# Get dynamic geographic data
dynamic_geo_data = get_geographic_performance(selected_period, enhanced_geo_df)

col_geo1, col_geo2 = st.columns([1, 1])

with col_geo1:
    # Geographic revenue distribution for selected period
    fig_geo = px.bar(
        dynamic_geo_data,
        x='Region',
        y='Current_Revenue',
        color='Growth_Rate' if selected_period != 'H1 2023' else 'Current_Revenue',
        color_continuous_scale='RdYlGn' if selected_period != 'H1 2023' else 'Blues',
        title=f"{selected_period} Geographic Revenue Distribution",
        labels={'Current_Revenue': 'Revenue (€MM)', 'Growth_Rate': 'Growth Rate (%)'}
    )

    # Add value labels on bars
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
    # Market share distribution for all periods
    fig_share = px.pie(
        dynamic_geo_data,
        values='Current_Revenue',
        names='Region',
        title=f"{selected_period} Market Share Distribution",
        color_discrete_sequence=['#00B4A6', '#1E3A8A', '#10B981']
    )

    # Add percentage labels
    fig_share.update_traces(
        textposition='inside',
        textinfo='percent+label',
        textfont_size=12
    )

    fig_share.update_layout(height=400)
    st.plotly_chart(fig_share, use_container_width=True)

# Period-specific strategic insights
st.markdown(f"#### {selected_period} Strategic Focus")

if selected_period == 'H1 2023':
    st.info("""
    **H1 2023 Geographic Strategy:**
    - Europe represents the core market foundation
    - USA shows significant market opportunity
    - Rest of World maintains steady baseline
    """)
elif selected_period == 'H1 2024':
    europe_growth = dynamic_geo_data[dynamic_geo_data['Region'] == 'Europe']['Growth_Rate'].values[0]
    usa_growth = dynamic_geo_data[dynamic_geo_data['Region'] == 'USA']['Growth_Rate'].values[0]

    if europe_growth > 5:
        st.success(f"""
        **H1 2024 Performance Highlights:**
        - 🚀 Europe showing strong growth (+{europe_growth:.1f}%)
        - 📈 Successful European expansion strategy
        - 🔄 Need to address USA market challenges ({usa_growth:+.1f}%)
        """)
    else:
        st.warning(f"""
        **H1 2024 Mixed Results:**
        - Europe growth moderate (+{europe_growth:.1f}%)
        - USA market declining ({usa_growth:+.1f}%)
        - Focus needed on market penetration
        """)

elif selected_period == 'H1 2025':
    europe_growth = dynamic_geo_data[dynamic_geo_data['Region'] == 'Europe']['Growth_Rate'].values[0]
    usa_growth = dynamic_geo_data[dynamic_geo_data['Region'] == 'USA']['Growth_Rate'].values[0]

    st.success(f"""
    **H1 2025 Strategic Achievements:**
    -  Europe continues strong momentum (+{europe_growth:.1f}%)
    -  Market leadership consolidation in key regions
    -  USA market requires strategic review ({usa_growth:+.1f}%)
    -  Portfolio optimization showing results
    """)

# Predictive analytics module
st.markdown("---")
st.subheader(" Business Forecast Analysis - All Products")

col_pred1, col_pred2 = st.columns([2, 1])

with col_pred1:
    # Multi-product forecasting
    from sklearn.linear_model import LinearRegression
    import warnings

    warnings.filterwarnings('ignore')

    # Forecast selection
    forecast_product = st.selectbox(
        " Select Product for Detailed Forecast",
        ['All Products Combined'] + products_df['Product'].tolist(),
        index=0
    )

    if forecast_product == 'All Products Combined':
        # Combined forecast for all products
        fig_forecast = go.Figure()

        # Historical periods
        X = np.array([1, 2, 3]).reshape(-1, 1)  # H1 2023, H1 2024, H1 2025
        future_X = np.array([4, 5]).reshape(-1, 1)  # H2 2025, H1 2026

        total_predictions = {}
        colors = ['#00B4A6', '#1E3A8A', '#10B981', '#F59E0B', '#EF4444']

        for idx, product in enumerate(products_df['Product']):
            # Get historical data
            y = np.array([
                products_df[products_df['Product'] == product]['H1_2023'].values[0],
                products_df[products_df['Product'] == product]['H1_2024'].values[0],
                products_df[products_df['Product'] == product]['H1_2025'].values[0]
            ])

            # Train model
            model = LinearRegression()
            model.fit(X, y)

            # Predict future
            future_pred = model.predict(future_X)

            # Store predictions
            total_predictions[product] = {
                'H2_2025': max(0, future_pred[0]),  # Ensure non-negative
                'H1_2026': max(0, future_pred[1])
            }

            # Plot historical data
            fig_forecast.add_trace(go.Scatter(
                x=['H1 2023', 'H1 2024', 'H1 2025'],
                y=y,
                mode='lines+markers',
                name=f'{product} (Historical)',
                line=dict(color=colors[idx % len(colors)], width=2),
                marker=dict(size=6)
            ))

            # Plot forecast
            fig_forecast.add_trace(go.Scatter(
                x=['H1 2025', 'H2 2025', 'H1 2026'],
                y=[y[2], future_pred[0], future_pred[1]],
                mode='lines+markers',
                name=f'{product} (Forecast)',
                line=dict(color=colors[idx % len(colors)], width=2, dash='dash'),
                marker=dict(size=6, symbol='diamond')
            ))

        # Calculate total portfolio forecast (for insights only, not plotting)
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

    else:
        # Individual product forecast
        fig_forecast = go.Figure()

        X = np.array([1, 2, 3]).reshape(-1, 1)
        y = np.array([
            products_df[products_df['Product'] == forecast_product]['H1_2023'].values[0],
            products_df[products_df['Product'] == forecast_product]['H1_2024'].values[0],
            products_df[products_df['Product'] == forecast_product]['H1_2025'].values[0]
        ])

        model = LinearRegression()
        model.fit(X, y)

        future_X = np.array([4, 5]).reshape(-1, 1)
        future_pred = model.predict(future_X)

        # Historical data
        fig_forecast.add_trace(go.Scatter(
            x=['H1 2023', 'H1 2024', 'H1 2025'],
            y=y,
            mode='lines+markers',
            name='Historical Data',
            line=dict(color='#00B4A6', width=4),
            marker=dict(size=8)
        ))

        # Forecast data
        fig_forecast.add_trace(go.Scatter(
            x=['H1 2025', 'H2 2025', 'H1 2026'],
            y=[y[2], max(0, future_pred[0]), max(0, future_pred[1])],
            mode='lines+markers',
            name='Forecast',
            line=dict(color='#F59E0B', width=4, dash='dash'),
            marker=dict(size=8, symbol='diamond')
        ))

        fig_forecast.update_layout(
            title=f"{forecast_product} Sales Forecast (€ Million)",
            xaxis_title="Time Period",
            yaxis_title="Sales (€MM)",
            height=450
        )

    st.plotly_chart(fig_forecast, use_container_width=True)

with col_pred2:
    st.markdown("#### 📈 Forecast Insights")

    if forecast_product == 'All Products Combined':
        # Portfolio-level insights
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

        # Top growth contributors
        st.markdown("#### Top Growth Contributors")

        growth_contributors = []
        for product, pred in total_predictions.items():
            current_val = products_df[products_df['Product'] == product]['H1_2025'].values[0]
            growth_h1_2026 = pred['H1_2026'] - current_val
            growth_contributors.append((product, growth_h1_2026))

        growth_contributors.sort(key=lambda x: x[1], reverse=True)

        for i, (product, growth) in enumerate(growth_contributors[:3]):
            emoji = ["🥇", "🥈", "🥉"][i]
            st.write(f"{emoji} **{product}**: +€{growth:.1f}MM projected growth")

    else:
        # Individual product insights
        current_val = products_df[products_df['Product'] == forecast_product]['H1_2025'].values[0]
        pred_h2_2025 = max(0, future_pred[0])
        pred_h1_2026 = max(0, future_pred[1])

        st.info(f"""
        **{forecast_product} Forecast:**
        - H2 2025: €{pred_h2_2025:.1f}MM
        - H1 2026: €{pred_h1_2026:.1f}MM

        **Growth vs H1 2025:**
        - H2 2025: {((pred_h2_2025 - current_val) / current_val * 100):+.1f}%
        - H1 2026: {((pred_h1_2026 - current_val) / current_val * 100):+.1f}%
        """)

        # Product-specific insights
        product_type = products_df[products_df['Product'] == forecast_product]['Type'].values[0]
        indication = products_df[products_df['Product'] == forecast_product]['Indication'].values[0]

        st.markdown(f"#### Product Profile")
        st.write(f"**Type:** {product_type}")
        st.write(f"**Indication:** {indication}")

    st.markdown("#### 🎯 Strategic Recommendations")

    if forecast_product == 'All Products Combined':
        st.success("""
        **Portfolio Strategy:**
        1. Focus on top growth drivers
        2. Reallocate resources to high-potential products
        3. Monitor forecast accuracy monthly
        4. Accelerate pipeline development
        """)
    else:
        if forecast_product == 'Ebglyss':
            st.success("""
            **Ebglyss Strategy:**
            1. Expand to new markets
            2. Increase HCP education
            3. Monitor competition closely
            """)
        elif forecast_product == 'Ilumetri':
            st.success("""
            **Ilumetri Strategy:**
            1. Defend market share
            2. Explore new indications
            3. Optimize pricing strategy
            """)
        else:
            st.success("""
            **General Strategy:**
            1. Monitor performance trends
            2. Identify growth opportunities
            3. Optimize market approach
            """)

# Footer information
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #6B7280; padding: 1rem;'>
     Almirall Dermatology Business Dashboard | Data Source: H1 2023-2025 Financial Reports | 
     Tech Stack: Python + Streamlit + Plotly | 
     Commercial Data Scientist Project Showcase
</div>
""", unsafe_allow_html=True)