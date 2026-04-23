"""
Quantium Data Visualisation Task - Dash Application
A simple interactive data visualization dashboard using Dash and Pandas
"""

import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.graph_objects as go

# Initialize the Dash app
app = dash.Dash(__name__)

# Sample data - replace with your actual data
sample_data = {
    'Date': pd.date_range(start='2023-01-01', periods=30),
    'Sales': [100, 105, 110, 108, 115, 120, 118, 125, 130, 128,
              135, 140, 138, 145, 150, 148, 155, 160, 158, 165,
              170, 168, 175, 180, 178, 185, 190, 188, 195, 200],
    'Category': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B', 'A', 'B'] * 3
}

df = pd.DataFrame(sample_data)

# Define the app layout
app.layout = html.Div([
    html.Div([
        html.H1("Quantium Data Visualization Dashboard", style={'textAlign': 'center', 'marginBottom': 50}),
        
        html.Div([
            html.Div([
                html.Label("Select Category:", style={'fontWeight': 'bold'}),
                dcc.Dropdown(
                    id='category-dropdown',
                    options=[
                        {'label': 'All', 'value': 'all'},
                        {'label': 'Category A', 'value': 'A'},
                        {'label': 'Category B', 'value': 'B'}
                    ],
                    value='all',
                    style={'width': '100%'}
                )
            ], style={'width': '30%', 'display': 'inline-block', 'marginRight': '5%'}),
            
            html.Div([
                html.Label("Date Range:", style={'fontWeight': 'bold'}),
                dcc.DatePickerRange(
                    id='date-range',
                    start_date=df['Date'].min(),
                    end_date=df['Date'].max(),
                    display_format='YYYY-MM-DD'
                )
            ], style={'width': '65%', 'display': 'inline-block'})
        ], style={'marginBottom': 30}),
        
        dcc.Graph(id='sales-graph'),
        
        html.Hr(),
        
        html.Div([
            html.H3("Summary Statistics"),
            html.Div(id='summary-stats')
        ], style={'marginTop': 30})
    ], style={'maxWidth': '1200px', 'margin': '0 auto', 'padding': '20px'})
])

# Callback to update graph based on selection
@app.callback(
    Output('sales-graph', 'figure'),
    Input('category-dropdown', 'value'),
    Input('date-range', 'start_date'),
    Input('date-range', 'end_date')
)
def update_graph(selected_category, start_date, end_date):
    """Update the sales graph based on filters"""
    
    # Filter data
    filtered_df = df[(df['Date'] >= start_date) & (df['Date'] <= end_date)]
    
    if selected_category != 'all':
        filtered_df = filtered_df[filtered_df['Category'] == selected_category]
    
    # Create figure
    fig = go.Figure()
    
    if selected_category == 'all':
        for category in df['Category'].unique():
            category_data = filtered_df[filtered_df['Category'] == category]
            fig.add_trace(go.Scatter(
                x=category_data['Date'],
                y=category_data['Sales'],
                mode='lines+markers',
                name=f'Category {category}',
                line=dict(width=2)
            ))
    else:
        fig.add_trace(go.Scatter(
            x=filtered_df['Date'],
            y=filtered_df['Sales'],
            mode='lines+markers',
            name='Sales',
            line=dict(width=2, color='#1f77b4')
        ))
    
    fig.update_layout(
        title='Sales Over Time',
        xaxis_title='Date',
        yaxis_title='Sales',
        hovermode='x unified',
        template='plotly_white'
    )
    
    return fig

# Callback to update summary statistics
@app.callback(
    Output('summary-stats', 'children'),
    Input('category-dropdown', 'value'),
    Input('date-range', 'start_date'),
    Input('date-range', 'end_date')
)
def update_stats(selected_category, start_date, end_date):
    """Update summary statistics based on filters"""
    
    # Filter data
    filtered_df = df[(df['Date'] >= start_date) & (df['Date'] <= end_date)]
    
    if selected_category != 'all':
        filtered_df = filtered_df[filtered_df['Category'] == selected_category]
    
    # Calculate statistics
    total_sales = filtered_df['Sales'].sum()
    avg_sales = filtered_df['Sales'].mean()
    max_sales = filtered_df['Sales'].max()
    min_sales = filtered_df['Sales'].min()
    
    return html.Div([
        html.Div([
            html.Div([
                html.H4("Total Sales"),
                html.H3(f"${total_sales:,.2f}")
            ], style={'textAlign': 'center', 'padding': '20px', 'flex': 1}),
            
            html.Div([
                html.H4("Average Sales"),
                html.H3(f"${avg_sales:,.2f}")
            ], style={'textAlign': 'center', 'padding': '20px', 'flex': 1}),
            
            html.Div([
                html.H4("Max Sales"),
                html.H3(f"${max_sales:,.2f}")
            ], style={'textAlign': 'center', 'padding': '20px', 'flex': 1}),
            
            html.Div([
                html.H4("Min Sales"),
                html.H3(f"${min_sales:,.2f}")
            ], style={'textAlign': 'center', 'padding': '20px', 'flex': 1})
        ], style={'display': 'flex', 'justifyContent': 'space-around'})
    ])

if __name__ == '__main__':
    app.run(debug=True)