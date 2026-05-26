def reducer(v,a,s,request):

    if v == 'VALID' and a == 'ALLOW' and s == 'PASS':
        return {'decision':'FORWARD_TO_L1'}

    return {'decision':'REJECT'}
