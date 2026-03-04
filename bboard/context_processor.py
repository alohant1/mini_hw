from django.contrib.auth.models import User
from django.db.models import Count

from bboard.models import Rubric


def rubrics(request):
    return {'rubrics': Rubric.objects.annotate(
             cnt=Count('bb')).filter(cnt__gt=0)}

def user_info(request):
    current_user_groups = request.user.groups.all()
    return {'all_users': User.objects.all(), 'current_groups': current_user_groups}
