def user_profile(request):
    # Makes `profile` available in all templates
    if request.user.is_authenticated and hasattr(request.user, 'profile'):
        return {"profile": request.user.profile}
    return {"profile": None}
