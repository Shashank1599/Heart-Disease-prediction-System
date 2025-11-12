# Heart Disease Prediction System

A Django web application for predicting heart disease and diabetes risk using machine learning models.

## Features

- Patient registration and management
- Doctor management system
- Heart disease prediction using multiple ML models
- Diabetes prediction
- Admin dashboard for monitoring
- BMI calculator
- Appointment booking system

## Technology Stack

- **Backend**: Django 2.0.5
- **Database**: MySQL
- **Machine Learning**: Scikit-learn, Pandas, NumPy
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **Visualization**: Matplotlib, Seaborn

## Machine Learning Models

- Decision Tree
- Logistic Regression
- Naive Bayes
- Support Vector Classifier (SVC)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd heart_disease_prediction
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up the database:
```bash
python manage.py migrate
```

5. Create environment variables for sensitive settings:
```bash
# Create a .env file with:
SECRET_KEY=your-secret-key-here
DEBUG=False
DATABASE_PASSWORD=your-db-password
```

6. Run the development server:
```bash
python manage.py runserver
```

## Configuration

### Important Security Notes

- Change the default admin credentials from 'admin/admin'
- Set up proper environment variables for production
- Configure `ALLOWED_HOSTS` for production deployment
- Use a secure `SECRET_KEY`

## Usage

1. Access the application at `http://localhost:8000`
2. Register as a patient or login as admin
3. Use the prediction features for heart disease and diabetes
4. Admins can manage doctors and view patient data

## Project Structure

```
heart_disease_prediction/
├── doctors/           # Doctor management app
├── patients/          # Patient management app
├── predict_risk/      # ML prediction app
├── assests/           # Static files and templates
├── predictingdiabetes/ # Main project settings
└── manage.py
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is for educational purposes.

## Disclaimer

This application is for educational and demonstration purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment.