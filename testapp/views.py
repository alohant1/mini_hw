from django.db import transaction
from django.db.transaction import atomic
from django.shortcuts import render


# @transaction.atomic
# def my_view(request):
#     if formset.is_valid():
#         with atomic():
#             # savepoint -> savepoint_commit
#             pass
