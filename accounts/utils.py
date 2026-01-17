from django.shortcuts import redirect
from django.http import HttpResponseForbidden

def staff_required(view_func):
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('/admin/login/')

        if not hasattr(request.user, 'profile'):
            return HttpResponseForbidden("No profile found.")

        if request.user.profile.role != 'staff':
            return HttpResponseForbidden("Staff only.")

        return view_func(request, *args, **kwargs)
    return _wrapped

def member_required(view_func):
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('/admin/login/')

        if not hasattr(request.user, 'profile'):
            return HttpResponseForbidden("No profile found.")

        if request.user.profile.role not in ('caregiver', 'individual'):
            return HttpResponseForbidden("Only caregivers or individuals can register.")

        return view_func(request, *args, **kwargs)
    return _wrapped
