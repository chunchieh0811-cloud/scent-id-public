def safeguard(request):

    # 1 REPLAY
    if request.get('replay'):
        return 'REPLAY_FAIL'

    # 2 DRIFT
    if request.get('drift'):
        return 'DRIFT_FAIL'

    # 3 LOCK
    if request.get('lock'):
        return 'LOCK_FAIL'

    return 'PASS'
