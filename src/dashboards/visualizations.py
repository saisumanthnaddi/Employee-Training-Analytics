"""
Visualizations Module
Creates charts and visualizations for the dashboard
"""
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from dash import html, dash_table
import dash_bootstrap_components as dbc


class TrainingVisualizations:
    """Creates visualizations for training data"""
    
    def __init__(self):
        """Initialize visualizations"""
        self.color_palette = px.colors.qualitative.Set2
    
    def create_department_completion_chart(self, dept_data):
        """Create bar chart for department completion rates"""
        if not dept_data:
            return go.Figure()
        
        df = pd.DataFrame(dept_data)
        
        fig = go.Figure(data=[
            go.Bar(
                x=df['department_name'],
                y=df['completion_rate'],
                text=df['completion_rate'].apply(lambda x: f"{x:.1f}%"),
                textposition='outside',
                marker_color=self.color_palette[0]
            )
        ])
        
        fig.update_layout(
            title="Completion Rate by Department",
            xaxis_title="Department",
            yaxis_title="Completion Rate (%)",
            yaxis_range=[0, 110],
            height=400
        )
        
        return fig
    
    def create_completion_donut_chart(self, overall_data):
        """Create donut chart for overall completion status"""
        if not overall_data:
            return go.Figure()
        
        completed = overall_data.get('total_completions', 0)
        pending = overall_data.get('total_assignments', 0) - completed
        
        fig = go.Figure(data=[
            go.Pie(
                labels=['Completed', 'Pending'],
                values=[completed, pending],
                hole=0.5,
                marker_colors=['#28a745', '#ffc107']
            )
        ])
        
        fig.update_layout(
            title="Overall Training Status",
            height=400,
            annotations=[{
                'text': f"{overall_data.get('completion_rate', 0):.1f}%",
                'x': 0.5,
                'y': 0.5,
                'font_size': 30,
                'showarrow': False
            }]
        )
        
        return fig
    
    def create_department_comparison_chart(self, dept_data):
        """Create grouped bar chart for department metrics"""
        if not dept_data:
            return go.Figure()
        
        df = pd.DataFrame(dept_data)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Total Assignments',
            x=df['department_name'],
            y=df['total_assignments'],
            marker_color=self.color_palette[0]
        ))
        
        fig.add_trace(go.Bar(
            name='Completions',
            x=df['department_name'],
            y=df['total_completions'],
            marker_color=self.color_palette[1]
        ))
        
        fig.update_layout(
            title="Department Training Metrics Comparison",
            xaxis_title="Department",
            yaxis_title="Count",
            barmode='group',
            height=500,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        return fig
    
    def create_compliance_chart(self, compliance_data):
        """Create compliance chart by department"""
        if not compliance_data:
            return go.Figure()
        
        df = pd.DataFrame(compliance_data)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Compliance Rate',
            x=df['department_name'],
            y=df['compliance_rate_percent'],
            marker_color='#28a745',
            text=df['compliance_rate_percent'].apply(lambda x: f"{x:.1f}%"),
            textposition='outside'
        ))
        
        # Add reference line at 100%
        fig.add_hline(y=100, line_dash="dash", line_color="green", 
                      annotation_text="Target: 100%")
        
        fig.update_layout(
            title="Mandatory Training Compliance by Department",
            xaxis_title="Department",
            yaxis_title="Compliance Rate (%)",
            yaxis_range=[0, 110],
            height=400
        )
        
        return fig
    
    def create_course_performance_chart(self, course_data):
        """Create bubble chart for course performance"""
        if not course_data:
            return go.Figure()
        
        df = pd.DataFrame(course_data)
        
        # Ensure numeric columns
        df['completion_rate_percent'] = pd.to_numeric(df['completion_rate_percent'], errors='coerce')
        df['avg_score'] = pd.to_numeric(df['avg_score'], errors='coerce')
        df['total_assignments'] = pd.to_numeric(df['total_assignments'], errors='coerce')
        
        fig = go.Figure(data=[
            go.Scatter(
                x=df['completion_rate_percent'],
                y=df['avg_score'],
                mode='markers',
                marker=dict(
                    size=df['total_assignments']/10,
                    color=df['completion_rate_percent'],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Completion<br>Rate %")
                ),
                text=df['course_name'],
                hovertemplate='<b>%{text}</b><br>' +
                              'Completion Rate: %{x:.1f}%<br>' +
                              'Avg Score: %{y:.1f}<br>' +
                              '<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title="Course Performance: Completion Rate vs Average Score",
            xaxis_title="Completion Rate (%)",
            yaxis_title="Average Score",
            height=500
        )
        
        return fig
    
    def create_completion_trend_chart(self, trend_data):
        """Create line chart for completion trends"""
        if not trend_data:
            return go.Figure()
        
        df = pd.DataFrame(trend_data)
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df['month'],
            y=df['completions'],
            mode='lines+markers',
            name='Total Completions',
            line=dict(color=self.color_palette[0], width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=df['month'],
            y=df['unique_employees'],
            mode='lines+markers',
            name='Active Employees',
            line=dict(color=self.color_palette[1], width=3),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            title="Training Completion Trends (Last 12 Months)",
            xaxis_title="Month",
            yaxis_title="Count",
            height=400,
            hovermode='x unified',
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        return fig
    
    def create_overdue_table(self, overdue_data):
        """Create table for overdue trainings"""
        if not overdue_data:
            return html.Div("No overdue trainings", className="text-success")
        
        df = pd.DataFrame(overdue_data)
        
        # Limit to top 10 most overdue
        df = df.head(10)
        
        return dash_table.DataTable(
            data=df.to_dict('records'),
            columns=[
                {'name': 'Employee', 'id': 'employee_name'},
                {'name': 'Department', 'id': 'department_name'},
                {'name': 'Course', 'id': 'course_name'},
                {'name': 'Days Overdue', 'id': 'days_overdue'},
                {'name': 'Priority', 'id': 'priority'}
            ],
            style_table={'overflowX': 'auto'},
            style_cell={
                'textAlign': 'left',
                'padding': '10px',
                'fontSize': '14px'
            },
            style_header={
                'backgroundColor': '#f8f9fa',
                'fontWeight': 'bold'
            },
            style_data_conditional=[
                {
                    'if': {'filter_query': '{priority} = "Critical"'},
                    'backgroundColor': '#f8d7da',
                    'color': '#721c24'
                },
                {
                    'if': {'filter_query': '{priority} = "High"'},
                    'backgroundColor': '#fff3cd',
                    'color': '#856404'
                }
            ],
            page_size=10
        )
