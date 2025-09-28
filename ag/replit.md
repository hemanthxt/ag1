# Agricultural Assistant

## Overview

This is a comprehensive Streamlit-based agricultural web application that provides farmers with real-time weather monitoring, crop-specific recommendations, and commodity price predictions. The application serves as a complete farming solution by integrating weather data, agricultural intelligence, and market information to help farmers make informed decisions about their crops and farming operations.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit web framework providing a responsive dashboard interface
- **Layout**: Wide layout configuration with expandable sidebar for user inputs and navigation
- **Authentication**: Session-based authentication system with login/logout functionality
- **Visualization**: Plotly integration for interactive charts and graphs displaying weather trends and price data
- **User Interface**: Clean, agricultural-themed design with gradient backgrounds and card-based layouts
- **Navigation**: Multi-page architecture with dedicated sections for weather, prices, and recommendations

### Backend Architecture
- **Modular Service Pattern**: Separation of concerns with dedicated service classes
  - `WeatherService`: Handles all weather data operations and API interactions
  - `CropRecommendations`: Manages agricultural intelligence and crop-specific guidance
  - `PriceService`: Handles commodity price fetching and market predictions
  - `login_page.py`: Manages user authentication and session handling
- **Caching Strategy**: Streamlit's built-in caching with 5-minute TTL to optimize API performance
- **Error Handling**: Comprehensive error handling with user-friendly messaging
- **State Management**: Session-based state management for user authentication and preferences

### Data Processing Architecture
- **Weather Intelligence**: Real-time current conditions with multi-day forecasting capabilities
- **Agricultural Database**: Comprehensive crop requirements database containing temperature ranges, humidity needs, water requirements, and growth stage sensitivity
- **Price Analytics**: Commodity price tracking with prediction capabilities for market timing
- **Safety Calculations**: Heat index and UV risk assessments for farmer safety during outdoor work

### Service Integration Design
- **API Abstraction**: Clean abstraction layer for external service interactions
- **Data Transformation**: Consistent data formatting and unit conversion utilities
- **Recommendation Engine**: Logic-based system matching weather conditions to crop requirements
- **Utility Functions**: Reusable helper functions for data formatting and calculations

## External Dependencies

### Weather Data Services
- **Open-Meteo API**: Primary weather data provider offering current conditions and forecasts
  - Current weather endpoint for real-time conditions
  - Daily forecast endpoint for multi-day predictions
  - Geocoding service for location-based weather queries
  - No API key required with built-in rate limiting

### Market Data Services
- **API-Ninjas Commodity Price API**: Agricultural commodity price data
  - Comprehensive crop-to-commodity mapping system
  - Support for grains, cereals, fruits, and vegetables
  - Price prediction and trend analysis capabilities

### Python Framework Dependencies
- **Streamlit**: Core web application framework for rapid dashboard development
- **Pandas**: Data manipulation and analysis for structured data handling
- **Plotly**: Interactive data visualization library (graph_objects and express modules)
- **Requests**: HTTP client library for external API communications
- **NumPy**: Numerical computing support for data calculations and predictions

### Development and Deployment
- **Base64**: Image encoding for CSS background integration
- **Pathlib**: File system path handling for asset management
- **DateTime**: Time-based calculations and data formatting
- **Typing**: Type hints for improved code maintainability and documentation