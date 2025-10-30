from django.db import models


class ConsignorConsignee(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    gst_no = models.CharField(max_length=30, unique=True)
    mobile = models.CharField(max_length=15, null=True, blank=True)
    alt_number1 = models.CharField(max_length=15, null=True, blank=True)
    alt_number2 = models.CharField(max_length=15, null=True, blank=True)
    place = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.name


class AgentDetails(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    mobile = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class BrokerDetails(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    mobile = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

