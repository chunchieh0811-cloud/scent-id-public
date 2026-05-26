def authorize(request):

    actor = request.get('actor')

    if actor is None:
        return 'DENY'

    if actor.get('locked') == True:
        return 'DENY'

    return 'ALLOW'
