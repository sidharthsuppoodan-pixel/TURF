from booking.models import User, Turf, Slot
from django.utils import timezone
from datetime import timedelta

# Create Users
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    admin.role = 'admin'
    admin.save()
    print("Created Admin: admin/admin123")

if not User.objects.filter(username='manager').exists():
    manager = User.objects.create_user('manager', 'manager@example.com', 'manager123')
    manager.role = 'manager'
    manager.save()
    print("Created Manager: manager/manager123")

if not User.objects.filter(username='customer').exists():
    customer = User.objects.create_user('customer', 'customer@example.com', 'customer123')
    customer.role = 'customer'
    customer.save()
    print("Created Customer: customer/customer123")

# Create a Turf
manager = User.objects.get(username='manager')
if not Turf.objects.filter(name='Green Arena').exists():
    turf = Turf.objects.create(name='Green Arena', location='Downtown', manager=manager)
    print("Created Turf: Green Arena")

    # Create some slots
    now = timezone.now().replace(minute=0, second=0, microsecond=0)
    for i in range(1, 6):
        start = now + timedelta(hours=i)
        end = start + timedelta(hours=1)
        Slot.objects.create(turf=turf, start_time=start, end_time=end)
    print("Created 5 sample slots for Green Arena")
