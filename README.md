# Car Maintenance App

A Django web application for tracking vehicle maintenance, service schedules, and repairs.

## Features

- **Vehicle Management**: Add and manage multiple vehicles
- **Maintenance Tracking**: Log all maintenance records with details
- **Service History**: Keep complete service records for each vehicle
- **Cost Analysis**: Track maintenance costs and budget
- **Reminders**: Schedule upcoming maintenance tasks
- **Admin Interface**: Full Django admin panel for data management
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Security**: Built-in CSRF and XSS protection

## Project Structure

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone or download the project**

2. **Create virtual environment**
```bash
   python -m venv env
```

3. **Activate virtual environment**
   - Windows: `env\Scripts\activate`
   - Mac/Linux: `source env/bin/activate`

4. **Install dependencies**
```bash
   pip install -r requirements.txt
```

5. **Create database**
```bash
   python manage.py makemigrations
   python manage.py migrate
```

6. **Create admin account**
```bash
   python manage.py createsuperuser
```

7. **Run development server**
```bash
   python manage.py runserver
```

8. **Access the app**
   - Home: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Usage

### Adding a Vehicle
1. Click "Add New Vehicle" button
2. Fill in vehicle details
3. Click "Add Vehicle"

### Logging Maintenance
1. Click "Log Maintenance"
2. Select vehicle
3. Choose maintenance type
4. Enter details and cost
5. Click "Log Maintenance"

### Viewing Records
1. Click "Vehicles" to see all cars
2. Click on a car to view its details
3. Click "Maintenance" to see all maintenance records

## Admin Panel

Access the Django admin panel at `/admin/` with your superuser credentials. From there you can:
- Manage vehicles
- View and edit maintenance records
- Delete records
- View statistics

## Technologies Used

- **Backend**: Django 4.2
- **Database**: SQLite (default)
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome 6

## Features Included

### Dashboard
- Summary statistics
- Upcoming maintenance alerts
- Quick action buttons
- Cost tracking

### Vehicle Management
- Add/edit/delete vehicles
- Multi-vehicle support
- Vehicle search
- Detailed vehicle information

### Maintenance Tracking
- Log maintenance records
- Track costs
- Schedule next service
- Filter and search records

### Service History
- Complete service logs
- Service provider information
- Cost analysis
- Maintenance statistics

## Database Models

### Car
- make, model, year
- license_plate (unique)
- owner_name
- current_mileage
- fuel_type
- color, vin
- description
- is_active

### Maintenance
- car (Foreign Key)
- maintenance_type
- date_performed
- cost
- mileage
- service_provider
- next_due_date
- next_due_mileage
- completed
- notes

## API Endpoints

### URL Routes

## Security Features

- CSRF Protection
- XSS Prevention
- SQL Injection Protection
- Input Validation
- Password Hashing
- Secure Session Management

## Performance Optimization

- Database indexing
- Pagination for large datasets
- Caching configuration
- Static file handling
- Query optimization

## Troubleshooting

### Issue: "ModuleNotFoundError: django"
**Solution**: Make sure you've activated the virtual environment and installed requirements
```bash
pip install -r requirements.txt
```

### Issue: "No such table" error
**Solution**: Run migrations
```bash
python manage.py migrate
```

### Issue: Port 8000 already in use
**Solution**: Use different port
```bash
python manage.py runserver 8001
```

### Issue: Static files not showing
**Solution**: Collect static files
```bash
python manage.py collectstatic
```

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please refer to:
- Django Documentation: https://docs.djangoproject.com/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Python Documentation: https://docs.python.org/3/

## Version History

### v1.0 (Current)
- Initial release
- Vehicle management
- Maintenance tracking
- Service history
- Admin interface
- Responsive design

## Future Enhancements

- Email notifications for due maintenance
- Mobile app
- Advanced reporting
- Fuel tracking
- Mechanic directory
- Cost analytics dashboard