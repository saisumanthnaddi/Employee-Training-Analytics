"""
Dashboard Application Module
Creates interactive Dash web application for training analytics
"""
import dash
from dash import dcc, html, Input, Output, callback
import dash_bootstrap_components as dbc
from config import Config
from src.database.db_connector import DatabaseConnector
from src.analytics.training_analyzer import TrainingAnalyzer
from src.analytics.metrics_calculator import MetricsCalculator
from src.dashboards.visualizations import TrainingVisualizations


class DashboardApp:
    """Interactive dashboard application"""
    
    def __init__(self):
        """Initialize dashboard application"""
        self.db = DatabaseConnector()
        self.analyzer = TrainingAnalyzer(self.db)
        self.calculator = MetricsCalculator(self.db)
        self.viz = TrainingVisualizations()
        
        # Initialize Dash app with Bootstrap theme
        self.app = dash.Dash(
            __name__,
            external_stylesheets=[dbc.themes.BOOTSTRAP],
            suppress_callback_exceptions=True
        )
        
        self.app.title = "Employee Training Analytics"
        self.setup_layout()
        self.setup_callbacks()
    
    def create_kpi_card(self, title, value, icon="📊"):
        """Create a KPI card component"""
        return dbc.Card([
            dbc.CardBody([
                html.H4(icon, className="text-center mb-2"),
                html.H5(title, className="text-center text-muted"),
                html.H2(value, className="text-center text-primary")
            ])
        ], className="mb-3")
    
    def setup_layout(self):
        """Setup dashboard layout"""
        self.app.layout = dbc.Container([
            # Header
            dbc.Row([
                dbc.Col([
                    html.H1("🎓 Employee Training Analytics Dashboard", className="text-center my-4"),
                    html.P("Monitor training completion, compliance, and engagement metrics", 
                           className="text-center text-muted mb-4")
                ])
            ]),
            
            # Refresh button
            dbc.Row([
                dbc.Col([
                    dbc.Button("🔄 Refresh Data", id="refresh-button", color="primary", className="mb-3")
                ], width={"size": 2, "offset": 10})
            ]),
            
            # KPI Cards
            dbc.Row([
                dbc.Col(html.Div(id="kpi-cards"), width=12)
            ], className="mb-4"),
            
            # Tabs for different views
            dbc.Tabs([
                dbc.Tab(label="Overview", tab_id="overview"),
                dbc.Tab(label="Department Analysis", tab_id="departments"),
                dbc.Tab(label="Compliance", tab_id="compliance"),
                dbc.Tab(label="Course Performance", tab_id="courses"),
                dbc.Tab(label="Trends", tab_id="trends"),
            ], id="tabs", active_tab="overview"),
            
            # Tab content
            html.Div(id="tab-content", className="mt-4"),
            
            # Hidden div for storing data
            dcc.Store(id='data-store'),
            
            # Auto-refresh interval (5 minutes)
            dcc.Interval(id='interval-component', interval=300000, n_intervals=0)
            
        ], fluid=True)
    
    def setup_callbacks(self):
        """Setup dashboard callbacks"""
        
        @self.app.callback(
            Output('data-store', 'data'),
            Input('refresh-button', 'n_clicks'),
            Input('interval-component', 'n_intervals')
        )
        def update_data(n_clicks, n_intervals):
            """Fetch fresh data from database"""
            try:
                overall_metrics = self.calculator.calculate_overall_metrics()
                dept_metrics = self.calculator.calculate_department_metrics().to_dict('records')
                course_perf = self.analyzer.get_course_performance().to_dict('records')
                trends = self.analyzer.get_completion_trends().to_dict('records')
                compliance = self.calculator.calculate_compliance_by_department().to_dict('records')
                overdue = self.analyzer.get_overdue_trainings().to_dict('records')
                
                return {
                    'overall': overall_metrics,
                    'departments': dept_metrics,
                    'courses': course_perf,
                    'trends': trends,
                    'compliance': compliance,
                    'overdue': overdue
                }
            except Exception as e:
                print(f"Error fetching data: {e}")
                return {}
        
        @self.app.callback(
            Output('kpi-cards', 'children'),
            Input('data-store', 'data')
        )
        def update_kpi_cards(data):
            """Update KPI cards"""
            if not data or 'overall' not in data:
                return html.Div("Loading...", className="text-center")
            
            overall = data['overall']
            
            return dbc.Row([
                dbc.Col(self.create_kpi_card(
                    "Total Employees", 
                    f"{overall.get('total_employees', 0):,}",
                    "👥"
                ), width=3),
                dbc.Col(self.create_kpi_card(
                    "Completion Rate", 
                    f"{overall.get('completion_rate', 0)}%",
                    "✅"
                ), width=3),
                dbc.Col(self.create_kpi_card(
                    "Compliance Rate", 
                    f"{overall.get('compliance_rate', 0)}%",
                    "📋"
                ), width=3),
                dbc.Col(self.create_kpi_card(
                    "Total Completions", 
                    f"{overall.get('total_completions', 0):,}",
                    "🎯"
                ), width=3),
            ])
        
        @self.app.callback(
            Output('tab-content', 'children'),
            Input('tabs', 'active_tab'),
            Input('data-store', 'data')
        )
        def render_tab_content(active_tab, data):
            """Render content based on active tab"""
            if not data:
                return html.Div("Loading data...", className="text-center")
            
            if active_tab == "overview":
                return self.render_overview_tab(data)
            elif active_tab == "departments":
                return self.render_departments_tab(data)
            elif active_tab == "compliance":
                return self.render_compliance_tab(data)
            elif active_tab == "courses":
                return self.render_courses_tab(data)
            elif active_tab == "trends":
                return self.render_trends_tab(data)
            
            return html.Div("Select a tab")
    
    def render_overview_tab(self, data):
        """Render overview tab"""
        dept_fig = self.viz.create_department_completion_chart(data.get('departments', []))
        donut_fig = self.viz.create_completion_donut_chart(data.get('overall', {}))
        
        return dbc.Row([
            dbc.Col([
                dcc.Graph(figure=dept_fig)
            ], width=6),
            dbc.Col([
                dcc.Graph(figure=donut_fig)
            ], width=6),
        ])
    
    def render_departments_tab(self, data):
        """Render department analysis tab"""
        dept_fig = self.viz.create_department_comparison_chart(data.get('departments', []))
        
        return dbc.Row([
            dbc.Col([
                dcc.Graph(figure=dept_fig)
            ], width=12),
        ])
    
    def render_compliance_tab(self, data):
        """Render compliance tab"""
        compliance_fig = self.viz.create_compliance_chart(data.get('compliance', []))
        overdue_table = self.viz.create_overdue_table(data.get('overdue', []))
        
        return dbc.Row([
            dbc.Col([
                dcc.Graph(figure=compliance_fig)
            ], width=6),
            dbc.Col([
                html.H4("Overdue Trainings", className="mb-3"),
                overdue_table
            ], width=6),
        ])
    
    def render_courses_tab(self, data):
        """Render course performance tab"""
        course_fig = self.viz.create_course_performance_chart(data.get('courses', []))
        
        return dbc.Row([
            dbc.Col([
                dcc.Graph(figure=course_fig)
            ], width=12),
        ])
    
    def render_trends_tab(self, data):
        """Render trends tab"""
        trend_fig = self.viz.create_completion_trend_chart(data.get('trends', []))
        
        return dbc.Row([
            dbc.Col([
                dcc.Graph(figure=trend_fig)
            ], width=12),
        ])
    
    def run(self):
        """Run the dashboard application"""
        self.app.run_server(
            host=Config.DASH_HOST,
            port=Config.DASH_PORT,
            debug=Config.DASH_DEBUG
        )
