from flask import Flask, render_template, redirect, request, url_for

# Initialize the Flask application
app = Flask(__name__)

# --- ROUTES FOR WEBSITE PAGES ---

# Home Page
@app.route('/')
def index():
    """Renders the main index page (index.html)."""
    return render_template('index.html')

# Services Page
@app.route('/services')
def services():
    """Renders the services page (services.html)."""
    return render_template('services.html')

# Process Page
@app.route('/process')
def process():
    """Renders the repair process page (process.html)."""
    return render_template('process.html')

# Why Us Page
@app.route('/why_us')
def why_us():
    """Renders the 'Why Choose Us' page (why_us.html)."""
    return render_template('why_us.html')

# Contact Page (GET request to show the form)
@app.route('/contact', methods=['GET'])
def contact():
    """Renders the contact form page (contact.html)."""
    return render_template('contact.html')

# --- ROUTE FOR FORM SUBMISSION ---

# Handler for the form submission from contact.html
@app.route('/submit_request', methods=['POST'])
def submit_contact():
    """
    Handles the POST request from the contact form.
    
    This function simulates processing the form data (e.g., sending an email, 
    saving to a database) and then redirects to a success page.
    """
    
    # 1. Capture Form Data
    # Get all submitted data from the form
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    device = request.form.get('device_type')
    issue = request.form.get('issue_description')
    
    # 2. Process Data (Placeholder for real action)
    # In a real application, you would:
    # - Validate the data
    # - Save it to a database (e.g., Firestore)
    # - Send an email notification to the business owner
    
    print(f"--- New Contact Request Received ---")
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Phone: {phone}")
    print(f"Device: {device}")
    print(f"Issue: {issue}")
    print("------------------------------------")
    
    # 3. Redirect to Success Page
    # Redirects to the request_success route to show the confirmation page.
    return redirect(url_for('request_success'))

# Success Page Route
@app.route('/request-success')
def request_success():
    """Renders the request received confirmation page (submit_request.html)."""
    return render_template('submit_request.html')

# Alternative/Unused Submission Success Page (for completeness)
@app.route('/submission-request')
def submission_request():
    """Renders the alternative success page (submission_request.html)."""
    return render_template('submission_request.html')


# Standard Flask run configuration
if __name__ == '__main__':
    # Setting debug=True for development. Remove in production.
    app.run(debug=True)