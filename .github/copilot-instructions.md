# Copilot Instructions for Love API

## Project Overview
A **Flask-based REST API application** with humorous "love confession" endpoints. Simple Python web service demonstrating basic Flask application structure and HTTP endpoints.

## Project Structure
```
love-api/
└── love-api/
    └── pythonProject/
        ├── app.py          # Main Flask application with /confess endpoint
        ├── app2.py         # Alternative/experimental version
        ├── confess.py      # Related confession logic (if present)
        └── My Biggest wish.py  # Additional script
```

## Core Application

### Main Entry Point: `app.py`
- **Framework**: Flask
- **Port**: 3000 (configured as `app.run(port=3000, debug=True)`)
- **Debug Mode**: Enabled for development

### API Endpoints

#### Home Endpoint
```python
@app.route("/")
def home():
    return jsonify({"message": "Welcome to Love API", "try": "/confess"})
```
- **Route**: GET `/`
- **Response**: JSON welcome message

#### Confess Endpoint
```python
@app.route("/confess")
def confess():
    choice = random.choice(responses)
    status = choice.get("status", 200)
    return jsonify(choice), status
```
- **Route**: GET `/confess`
- **Behavior**: Returns random response from `responses` list with HTTP status
- **Responses**: Mix of 200 (OK), 404 (Not Found), 403 (Forbidden), 503 (Service Unavailable)

### Response Structure
Each response in the `responses` list contains:
```python
{
    "status": 404,              # HTTP status code
    "error": "Endpoint doesn't exist",  # Error type (optional)
    "message": "She never saw you that way :("  # User message
}
```

## Development Workflow

### Running the Application
```bash
python app.py
# Server starts on http://localhost:3000
```

### Testing Endpoints
```bash
# Test home endpoint
curl http://localhost:3000/

# Test confess endpoint (random response each time)
curl http://localhost:3000/confess
```

### Adding New Endpoints
1. Define route using `@app.route("/path")`
2. Create function returning JSON via `jsonify()`
3. Optionally return status code as tuple: `return jsonify(data), status_code`

Example:
```python
@app.route("/new-endpoint")
def new_endpoint():
    return jsonify({"message": "New endpoint response"}), 200
```

## Project-Specific Conventions

### Response Format
- All responses use Flask's `jsonify()` for proper JSON serialization
- Status codes can be explicit (returned as second tuple element) or implicit (defaults to 200)
- Messages are humor-based ("She said yes! 🎉", "She's busy with exams. Try later.")

### Error Simulation
The `/confess` endpoint intentionally returns various HTTP statuses to simulate different scenarios:
- **200**: Success case
- **404**: Not found (romantic rejection)
- **403**: Forbidden access (romantic barriers)
- **503**: Service unavailable (timing issues)

## Dependencies
- **Flask**: Web framework for routing and request/response handling
- **Python 3**: Runtime environment

### Installation
```bash
pip install flask
```

## Important Notes
- Debug mode is enabled (`debug=True`) - suitable for development only
- Disable debug mode in production
- Random responses make this endpoint non-deterministic (useful for testing robustness)
- Flask automatically reloads on code changes in debug mode
- `jsonify()` ensures proper Content-Type headers and JSON formatting

## File Variants
- `app.py` - Primary implementation
- `app2.py` - Likely alternative implementation or experimental version
- Other `.py` files - May contain related logic or extended features

## External Resources
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Flask Routing Guide](https://flask.palletsprojects.com/routing/)
- [Python JSON Module](https://docs.python.org/3/library/json.html)
