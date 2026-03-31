from django.db import models


class LoanQuerySet(models.QuerySet):
	def active(self):
		return self.filter(status='active')

	def for_member(self, member):
		return self.filter(member=member)


class LoanManager(models.Manager.from_queryset(LoanQuerySet)):
	pass