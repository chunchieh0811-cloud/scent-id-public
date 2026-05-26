def build_request(input_data):
    return {
        'raw': input_data,
        'type': 'SID_REQUEST',
        'version': 'L3.1',
        'normalized': True
    }
