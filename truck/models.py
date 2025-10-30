from django.db import models


class TruckOwner(models.Model):
    user = models.OneToOneField('user.User', on_delete=models.CASCADE, related_name='truck_owner_profile', null=True, blank=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=15, blank=True, null=True)
    aadhar_no = models.CharField(max_length=20, blank=True, null=True)
    pan_no = models.CharField(max_length=20, blank=True, null=True)
    gst_no = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    bank_account_no = models.CharField(max_length=20, blank=True, null=True)
    ifsc = models.CharField(max_length=20, blank=True, null=True)
    bank_name = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.name


class TruckDriver(models.Model):
    user = models.OneToOneField('user.User', on_delete=models.CASCADE, related_name='truck_driver_profile', null=True, blank=True)
    driver_photo = models.ImageField(upload_to='driver_image/', null=True, blank=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=15, blank=True, null=True)
    license_number = models.CharField(max_length=50, unique=True, blank=True, null=True)
    aadhar_no = models.CharField(max_length=20, blank=True, null=True)
    dl_image = models.FileField(upload_to='licence/', null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    licence_expiry_date = models.DateField(null=True, blank=True)



    def __str__(self):
        return f"{self.name} ({self.license_number})"


class Truck(models.Model):
    truck_number = models.CharField(max_length=20, unique=True)
    loading_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    truck_type = models.CharField(max_length=50, null=True, blank=True)
    rc_image = models.FileField(upload_to='truck_rc/', null=True, blank=True)
    insurance_expiry_date = models.DateField(null=True, blank=True)
    puc_expiry_date = models.DateField(null=True, blank=True)
    fitness_expiry_date = models.DateField(null=True, blank=True)
    tax_expiry_date = models.DateField(null=True, blank=True)
    permit_expiry_date = models.DateField(null=True, blank=True)
    next_service_due_date = models.DateField(null=True, blank=True)
    owner = models.ForeignKey(TruckOwner, on_delete=models.CASCADE, related_name='trucks', blank=True, null=True)
    driver = models.ForeignKey(TruckDriver, on_delete=models.SET_NULL, null=True, blank=True, related_name='trucks')

    def __str__(self):
        return self.truck_number
